"""Query rewriting: dekompozycja pytania na kilka zapytań do retrievalu (multi-query).

Dlaczego: pytanie „Jaki mandat i ile punktów grozi za wyprzedzanie na przejściu?” wymaga
fragmentów z TRZECH dokumentów (ustawa, taryfikator mandatów, taryfikator punktów). Jeden
embedding całego pytania trafia zwykle tylko w jeden-dwa z nich. Rozbijamy więc pytanie na
krótkie zapytania – każde o jedną informację, językiem przepisów – i robimy retrieval dla
każdego osobno. Wyniki łączy `retrieve.rrf_fuse` (Reciprocal Rank Fusion).

Włączanie: `QUERY_STRATEGY=decompose` w `.env` (domyślnie `none` = jedno zapytanie, jak w E1).
"""

from __future__ import annotations

import logging
from functools import lru_cache

from pydantic import BaseModel, Field, field_validator

from rag.config import Settings
from rag.llm import llm_client
from rag.structured import StructuredOutputError, complete_structured

log = logging.getLogger(__name__)

MAX_SUBQUERIES = 3

DECOMPOSE_PROMPT = """Przygotowujesz zapytania do wyszukiwarki w bazie polskich aktów prawnych.
Baza zawiera:
- ustawę Prawo o ruchu drogowym (zasady ruchu, obowiązki, zakazy, limity prędkości, odstępy),
- rozporządzenie o znakach i sygnałach drogowych (znaczenie znaków),
- taryfikator mandatów (wysokość grzywny za konkretne wykroczenie),
- taryfikator punktów karnych (liczba punktów za konkretne naruszenie).

Zamień pytanie użytkownika na 1–3 krótkie zapytania. Zasady:
- jedno zapytanie = jedna informacja do znalezienia;
- pisz językiem przepisów, nie potocznym (np. „jazda na zderzaku” → „niezachowanie
  minimalnego odstępu między pojazdami”);
- jeśli pytanie dotyczy kary, zrób osobne zapytania: o przepis (zakaz/obowiązek),
  o wysokość grzywny w taryfikatorze mandatów i o liczbę punktów karnych;
- jeśli pytanie jest proste, wystarczy jedno zapytanie;
- NIE odpowiadaj na pytanie.

Przykład:
Pytanie: Ile zapłacę i ile punktów dostanę za wyprzedzanie na pasach?
Zapytania: ["zakaz wyprzedzania pojazdu na przejściu dla pieszych",
"grzywna za wyprzedzanie pojazdu na przejściu dla pieszych",
"punkty karne za wyprzedzanie pojazdu na przejściu dla pieszych"]
"""


class SubQueries(BaseModel):
    """Schemat odpowiedzi modelu: lista zapytań do retrievalu."""

    queries: list[str] = Field(description="1–3 krótkie zapytania do wyszukiwarki.")

    @field_validator("queries", mode="before")
    @classmethod
    def clean(cls, value: object) -> object:
        """Mały model bywa niechlujny: pojedynczy string zamiast listy, puste pozycje, duplikaty."""
        if isinstance(value, str):
            value = [value]
        if not isinstance(value, list):
            return value
        cleaned = [str(q).strip() for q in value if str(q).strip()]
        return list(dict.fromkeys(cleaned))[:MAX_SUBQUERIES]


def build_messages(question: str) -> list[dict[str, str]]:
    """Wiadomości dla LLM: instrukcja dekompozycji + pytanie użytkownika."""
    return [
        {"role": "system", "content": DECOMPOSE_PROMPT},
        {"role": "user", "content": f"Pytanie: {question}"},
    ]


@lru_cache(maxsize=1024)
def decompose_query(question: str, settings: Settings) -> tuple[str, ...]:
    """Zwraca zapytania pomocnicze dla pytania (bez samego pytania; pusta krotka przy błędzie).

    Wynik jest cache'owany w obrębie procesu: `rag eval --generate` robi retrieval dwa razy
    dla tego samego pytania (metryki + odpowiedź) – oba razy muszą użyć tych samych zapytań.
    """
    try:
        result, _ = complete_structured(
            llm_client(settings), settings, build_messages(question), SubQueries
        )
    except StructuredOutputError as err:
        log.warning("Dekompozycja zapytania nieudana (%s) – używam samego pytania.", err)
        return ()
    log.info("Zapytania pomocnicze: %s", result.queries)
    return tuple(q for q in result.queries if q != question)
