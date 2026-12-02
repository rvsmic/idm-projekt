"""Generacja odpowiedzi na podstawie znalezionych chunków (część „G” w RAG).

Model dostaje ponumerowane fragmenty kontekstu [1], [2], ... i:
- wstawia znaczniki [n] w tekście odpowiedzi przy każdym twierdzeniu,
- zwraca listę numerów cytowanych fragmentów (`citations`).
Mapowanie numer → źródło (plik, strona, cytat) robimy w kodzie, więc model nie może
„wymyślić” nazwy pliku, numeru strony ani treści cytatu.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, Field, field_validator

from rag.config import Settings
from rag.llm import llm_client
from rag.retrieve import Hit, retrieve
from rag.structured import complete_structured

SYSTEM_PROMPT = """Jesteś asystentem odpowiadającym na pytania WYŁĄCZNIE na podstawie podanego kontekstu.
Zasady:
- Odpowiadaj po polsku, zwięźle i konkretnie.
- Przy KAŻDYM twierdzeniu wstaw w tekście numer fragmentu w nawiasach kwadratowych, np. „... 8192 tokeny [2].”
- W polu citations podaj listę liczb – numery wszystkich użytych fragmentów, np. [2, 3].
- Jeśli kontekst nie zawiera odpowiedzi, napisz wprost, że w dokumentach nie ma tej informacji,
  i zostaw pustą listę citations. Nie zgaduj.
"""

# E2: prompt dostosowany do aktów prawnych (`PROMPT_STYLE=legal`). Celuje w błędy z pomiaru E1:
# mylenie wierszy/kolumn tabel, pomijanie stawki w recydywie, odmowy mimo odpowiedzi w kontekście
# i „sklejanie” kar z różnych wykroczeń.
SYSTEM_PROMPT_LEGAL = """Jesteś asystentem prawa o ruchu drogowym. Odpowiadasz WYŁĄCZNIE na podstawie
podanych fragmentów polskich aktów prawnych. Każdy fragment ma w nagłówku źródło.
Rodzaje źródeł:
- Prawo o ruchu drogowym (ustawa) – zasady ruchu, zakazy, obowiązki, limity, odstępy;
- rozporządzenie o znakach i sygnałach drogowych – znaczenie znaków;
- taryfikator mandatów – wysokość grzywny (w zł) za wykroczenie; zapis „1500 / 3000” oznacza
  kwotę podstawową / kwotę w warunkach recydywy (ponowne popełnienie wykroczenia);
- taryfikator punktów karnych – liczba punktów za naruszenie.
Zasady:
- Odpowiadaj po polsku, zwięźle i konkretnie.
- Najpierw znajdź fragment, który opisuje DOKŁADNIE sytuację z pytania (ten sam rodzaj pojazdu,
  drogi i czynu). W tabelach i wyliczeniach czytaj właściwy wiersz lub punkt – nie mieszaj
  wartości z sąsiednich pozycji ani z innych wykroczeń.
- Kwoty, punkty, prędkości i odległości przepisuj dokładnie tak, jak w fragmencie.
- Gdy pytanie dotyczy kary, podaj wszystko, co jest w kontekście: zakaz/obowiązek, grzywnę
  (także kwotę w recydywie, jeśli jest) i punkty karne.
- Jeśli kontekst zawiera tylko część odpowiedzi, podaj tę część i napisz, czego brakuje.
- Przy KAŻDYM twierdzeniu wstaw numer fragmentu w nawiasach kwadratowych, np. „... 1500 zł [2].”
- W polu citations podaj listę liczb – numery wszystkich użytych fragmentów, np. [2, 3].
- Jeśli żaden fragment nie dotyczy pytania, napisz wprost, że w dokumentach nie ma tej
  informacji, i zostaw pustą listę citations. Nie zgaduj i nie korzystaj z wiedzy spoza kontekstu.
"""

SYSTEM_PROMPTS = {"basic": SYSTEM_PROMPT, "legal": SYSTEM_PROMPT_LEGAL}

_MARKER = re.compile(r"\[(\d+)\]")


class Answer(BaseModel):
    """Schemat odpowiedzi (z niego generujemy JSON Schema dla structured output).

    Celowo tylko dwa pola – im prostszy schemat, tym rzadziej mały model się myli.
    Odmowa odpowiedzi = pusta lista `citations` (nie potrzebujemy osobnej flagi).
    """

    answer: str = Field(description="Odpowiedź ze znacznikami źródeł w tekście, np. [1].")
    citations: list[int] = Field(
        default_factory=list, description="Numery fragmentów kontekstu użytych w odpowiedzi."
    )

    @field_validator("citations", mode="before")
    @classmethod
    def repair_citations(cls, value: Any) -> Any:
        """Krok naprawy PRZED walidacją: małe modele często zwracają "[2], [3]" zamiast [2, 3].

        Akceptujemy string ("[2], [3]", "2, 3"), listę (["[2]", 3]) i pojedynczą liczbę:
        zamieniamy wszystko na tekst i wyciągamy z niego liczby całkowite (słowa są ignorowane).
        """
        if value is None:
            return []
        if isinstance(value, list):
            value = " ".join(map(str, value))
        return [int(n) for n in re.findall(r"\d+", str(value))]


def inline_markers(text: str) -> list[int]:
    """Numery ze znaczników [n] w tekście odpowiedzi (w kolejności, bez powtórzeń)."""
    return list(dict.fromkeys(int(n) for n in _MARKER.findall(text)))


def _words(text: str) -> set[str]:
    return {w.lower() for w in re.findall(r"\w{4,}", text)}


def best_quote(text: str, answer: str, max_len: int = 200) -> str:
    """Zdanie z chunka, które ma najwięcej wspólnych słów z odpowiedzią (cytat dociągany w kodzie).

    Pomijamy nagłówki Markdowna i sklejamy linie, bo PDF/MD łamią zdania w środku.
    """
    lines = [ln for ln in text.splitlines() if not ln.lstrip().startswith("#")]
    flat = re.sub(r"\s+", " ", " ".join(lines)).strip()
    sentences = [s for s in re.split(r"(?<=[.!?;])\s+", flat) if s]
    if not sentences:
        return ""
    answer_words = _words(answer)
    best = max(sentences, key=lambda s: len(answer_words & _words(s)))
    return best if len(best) <= max_len else best[: max_len - 1] + "…"


@dataclass
class RagResult:
    """Wynik pełnego zapytania RAG."""

    question: str
    answer: Answer
    hits: list[Hit]
    mode: str
    retrieve_s: float
    generate_s: float

    @property
    def cited_numbers(self) -> list[int]:
        """Poprawne numery cytowanych fragmentów: znaczniki z tekstu ∪ lista `citations`."""
        numbers = inline_markers(self.answer.answer) + self.answer.citations
        return sorted({n for n in numbers if 1 <= n <= len(self.hits)})

    @property
    def has_inline_citations(self) -> bool:
        """Czy tekst odpowiedzi zawiera co najmniej jeden poprawny znacznik [n]."""
        return any(1 <= n <= len(self.hits) for n in inline_markers(self.answer.answer))

    @property
    def answered_from_context(self) -> bool:
        """Odpowiedź oparta na kontekście = cytuje co najmniej jeden fragment."""
        return bool(self.cited_numbers)

    def cited_hits(self) -> list[Hit]:
        """Chunki cytowane przez model."""
        return [self.hits[n - 1] for n in self.cited_numbers]

    def retrieved_only(self) -> list[tuple[int, Hit]]:
        """Chunki pobrane w retrievalu, ale niecytowane (numer, chunk)."""
        cited = set(self.cited_numbers)
        return [(i, h) for i, h in enumerate(self.hits, start=1) if i not in cited]


def format_context(hits: list[Hit]) -> str:
    """Kontekst dla modelu: ponumerowane fragmenty z etykietą źródła."""
    return "\n\n".join(f"[{i}] ({hit.label()})\n{hit.text}" for i, hit in enumerate(hits, start=1))


def build_messages(
    question: str, hits: list[Hit], prompt_style: str = "basic"
) -> list[dict[str, str]]:
    """Wiadomości dla chat completions: instrukcja systemowa + kontekst + pytanie."""
    user = f"Kontekst:\n{format_context(hits)}\n\nPytanie: {question}"
    system = SYSTEM_PROMPTS[prompt_style]
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def answer_question(
    question: str, settings: Settings, k: int | None = None, collection: str | None = None
) -> RagResult:
    """Retrieval top-k + generacja odpowiedzi ze structured output."""
    t0 = time.perf_counter()
    hits = retrieve(question, settings, k=k, collection=collection)
    t1 = time.perf_counter()
    answer, mode = complete_structured(
        llm_client(settings),
        settings,
        build_messages(question, hits, settings.prompt_style),
        Answer,
    )
    t2 = time.perf_counter()
    return RagResult(question, answer, hits, mode, round(t1 - t0, 2), round(t2 - t1, 2))
