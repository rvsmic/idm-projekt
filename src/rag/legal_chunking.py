"""Chunking `legal`: podział aktu prawnego wg jego struktury + nagłówek kontekstowy w chunku.

Problem z E1 (`recursive` na stronach PDF):
- artykuł urwany na granicy strony trafia do dwóch chunków, a drugi nie wie, czego dotyczy;
- wiersz tabeli „o 11–15 km/h 100” jest daleko od nagłówka „B. Prędkość i hamowanie”;
- chunk z taryfikatora nie mówi, czy to tabela grzywien, czy punktów, ani czy dotyczy pojazdu
  mechanicznego (1500 zł), czy innego niż mechaniczny (50–500 zł) – model mylił te działy.

Rozwiązanie (tzw. contextual chunk headers):
1. Sklejamy strony dokumentu w jeden ciąg linii; każda linia pamięta numer strony.
   Usuwamy „meble” strony (nagłówki typu „©Kancelaria Sejmu s. 38/322”).
2. Śledzimy hierarchię nagłówków: DZIAŁ › Rozdział › Oddział, Załącznik nr N, a w tabelach
   taryfikatora działy „III. …” i części „B. …”.
3. Dzielimy tekst na jednostki: artykuł (`Art. 26.`), paragraf (`§ 3.`), wiersz taryfikatora
   punktów (`B 01`). Taryfikator mandatów nie ma czytelnych znaczników wierszy – tam jednostką
   jest linia.
4. Sąsiednie jednostki pod tym samym nagłówkiem sklejamy do `size` znaków; jednostkę dłuższą
   niż `size` tniemy po liniach (z overlapem).
5. Każdy chunk zaczyna się nagłówkiem, np.
   `[Taryfikator mandatów › III. Przepisy dotyczące ruchu pojazdów › B. Prędkość i hamowanie]`.
   Nagłówek trafia i do embeddingu, i do kontekstu modelu.

`source_ids` to WSZYSTKIE strony, przez które przechodzi chunk (`plik.pdf#p38`, `plik.pdf#p39`) –
format jak w E1, więc złoty zbiór i metryki zostają bez zmian.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from rag.chunking import Block, Chunk

TITLES_FILE = "titles.json"

# Linie-„meble” strony: nagłówki i daty wstawiane przez wydawcę na każdej stronie.
_PAGE_FURNITURE = [
    re.compile(r"^©Kancelaria Sejmu s\. \d+/\d+$"),
    re.compile(r"^\d{4}-\d{2}-\d{2}$"),
    re.compile(r"^Dziennik Ustaw\s+–\s*\d+\s*–\s+Poz\. \d+$"),
]
# Początek ustępu/punktu/litery („3. ”, „2) ”, „c) ”) – tu najlepiej ciąć długi artykuł.
_ITEM_START = re.compile(r"^(\d+[a-z]?[.)]|[a-z]\)) ")
# Jednostka, w której nie zostało nic poza numeracją i „(uchylony)” – pomijamy (sam szum).
_REPEALED = re.compile(r"^(?:(?:Art\.|§)\s*\d+[a-z]*\.|\d+[a-z]?\.|\(uchylon[ya]\)|\s)*$")

_UPPER = "A-ZĄĆĘŁŃÓŚŹŻ"


@dataclass(frozen=True)
class HeadingRule:
    """Reguła rozpoznawania nagłówka: poziom w hierarchii i czy tytuł jest w następnej linii."""

    level: int
    pattern: re.Pattern[str]
    title_in_next_line: bool = False


HEADING_RULES = [
    HeadingRule(0, re.compile(r"^DZIAŁ [IVXL]+[a-z]*$"), title_in_next_line=True),
    HeadingRule(1, re.compile(r"^Rozdział \d+[a-z]*$"), title_in_next_line=True),
    HeadingRule(1, re.compile(r"^Załącznik nr \d+$")),
    HeadingRule(2, re.compile(r"^Oddział \d+[a-z]*$"), title_in_next_line=True),
    # Tabele taryfikatorów: dział „III. Przepisy dotyczące ruchu pojazdów”, część „B. Prędkość…”.
    HeadingRule(1, re.compile(rf"^[IVX]+\. [{_UPPER}]")),
    HeadingRule(2, re.compile(rf"^[A-Z]\. [{_UPPER}]")),
]
MAX_LEVEL = 2

# Początek jednostki: artykuł ustawy, paragraf rozporządzenia, wiersz taryfikatora punktów.
UNIT_START = re.compile(r"^(Art\. \d+[a-z]*\.|§ \d+[a-z]*\.|[A-J] \d{2}\b)")


@dataclass
class Line:
    """Linia tekstu dokumentu z numerem strony (None dla plików bez stron)."""

    text: str
    page: int | None


@dataclass
class Unit:
    """Jednostka podziału (artykuł, paragraf, wiersz) z aktywną ścieżką nagłówków."""

    headings: tuple[str, ...]
    label: str = ""
    lines: list[Line] = field(default_factory=list)

    @property
    def text(self) -> str:
        return "\n".join(line.text for line in self.lines)


# --------------------------------------------------------------------------- tytuły dokumentów


def load_titles(directory: Path) -> dict[str, str]:
    """Czytelne tytuły dokumentów z `titles.json` w katalogu z danymi (plik → tytuł).

    Tytuł trafia do nagłówka każdego chunka – dzięki niemu i embedding, i model wiedzą,
    czy fragment pochodzi z ustawy, taryfikatora mandatów czy taryfikatora punktów.
    """
    path = directory / TITLES_FILE
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def default_title(source: str) -> str:
    """Tytuł zastępczy z nazwy pliku: `taryfikator_punktow.pdf` → `taryfikator punktow`."""
    return Path(source).stem.replace("_", " ")


# --------------------------------------------------------------------------- linie dokumentu


def document_lines(blocks: list[Block]) -> list[Line]:
    """Linie całego dokumentu (wszystkie strony po kolei) bez „mebli” strony i pustych linii."""
    return [
        Line(text.strip(), block.metadata.get("page"))
        for block in blocks
        for text in block.text.split("\n")
        if text.strip() and not any(p.match(text.strip()) for p in _PAGE_FURNITURE)
    ]


def match_heading(text: str, current: list[str]) -> HeadingRule | None:
    """Reguła nagłówka pasująca do linii (albo None). `current` = aktywne nagłówki wg poziomu.

    Niejednoznaczność „I.”: to rzymskie „I” (nowy dział) albo litera „I” po części „H.”.
    Rozstrzygamy po kontekście: jeśli aktywna część to „H. …”, „I. …” jest kolejną literą.
    """
    rules = [rule for rule in HEADING_RULES if rule.pattern.match(text)]
    if not rules:
        return None
    if len(rules) > 1:  # pasuje i jako dział rzymski, i jako część literowa
        letter = text[0]
        previous = current[2][:1] if current[2] else ""
        is_next_letter = bool(previous) and ord(letter) == ord(previous) + 1
        return rules[-1] if is_next_letter else rules[0]
    return rules[0]


def split_units(lines: list[Line]) -> list[Unit]:
    """Dzieli linie na jednostki (artykuły/paragrafy/wiersze) z aktywną ścieżką nagłówków."""
    current: list[str] = [""] * (MAX_LEVEL + 1)
    units: list[Unit] = [Unit(headings=())]
    i = 0
    while i < len(lines):
        text = lines[i].text
        rule = match_heading(text, current)
        if rule:
            heading = text
            next_text = lines[i + 1].text if i + 1 < len(lines) else ""
            takes_title = (
                rule.title_in_next_line
                and next_text
                and not UNIT_START.match(next_text)
                and not match_heading(next_text, current)
            )
            if takes_title:
                heading = f"{text} {next_text}"
                i += 1
            if current[rule.level] != heading:  # powtórzony nagłówek strony – ignorujemy
                current[rule.level] = heading
                for lower in range(rule.level + 1, MAX_LEVEL + 1):
                    current[lower] = ""
                units.append(Unit(headings=tuple(h for h in current if h)))
            i += 1
            continue
        start = UNIT_START.match(text)
        if start:
            label = start.group(1).rstrip(".")
            units.append(Unit(headings=tuple(h for h in current if h), label=label))
        units[-1].lines.append(lines[i])
        i += 1
    return [u for u in units if u.lines and not _REPEALED.match(u.text)]


# --------------------------------------------------------------------------- chunki


def _cut_index(lines: list[Line]) -> int:
    """Gdzie przeciąć za długi kawałek: przed OSTATNIM początkiem ustępu/punktu w jego drugiej
    połowie (żeby nie rozdzielać „c) na drodze ekspresowej … – 100” od „km/h”); inaczej na końcu.
    """
    for i in range(len(lines) - 1, len(lines) // 2, -1):
        if _ITEM_START.match(lines[i].text):
            return i
    return len(lines)


def _split_long(lines: list[Line], size: int, overlap: int) -> list[list[Line]]:
    """Tnie listę linii na kawałki ≤ `size` znaków (po granicach ustępów/punktów, jeśli się da).

    Kolejny kawałek zaczyna się overlapem: końcowymi liniami poprzedniego (≤ `overlap` znaków).
    """
    pieces: list[list[Line]] = []
    current: list[Line] = []
    for line in lines:
        if current and sum(len(x.text) + 1 for x in current) + len(line.text) > size:
            cut = _cut_index(current)
            piece, rest = current[:cut], current[cut:]
            pieces.append(piece)
            current = _overlap_tail(piece, overlap) + rest
        current.append(line)
    if current:
        pieces.append(current)
    return pieces


def _overlap_tail(piece: list[Line], overlap: int) -> list[Line]:
    """Końcowe linie kawałka o łącznej długości ≤ `overlap` (overlap z całych linii)."""
    tail: list[Line] = []
    for line in reversed(piece):
        if sum(len(x.text) + 1 for x in tail) + len(line.text) + 1 > overlap:
            break
        tail.insert(0, line)
    return tail


def _merge_units(units: list[Unit], size: int) -> list[list[Unit]]:
    """Skleja sąsiednie jednostki o tej samej ścieżce nagłówków, dopóki mieszczą się w `size`."""
    groups: list[list[Unit]] = []
    for unit in units:
        last = groups[-1] if groups else None
        fits = (
            last is not None
            and last[0].headings == unit.headings
            and sum(len(u.text) + 1 for u in last) + len(unit.text) <= size
        )
        if fits and last is not None:
            last.append(unit)
        else:
            groups.append([unit])
    return groups


def _labels(units: list[Unit]) -> str:
    """Etykieta grupy jednostek: „Art. 26” albo „Art. 25 – Art. 26”."""
    labels = [u.label for u in units if u.label]
    if not labels:
        return ""
    return labels[0] if len(labels) == 1 else f"{labels[0]} – {labels[-1]}"


def header(title: str, headings: tuple[str, ...], label: str) -> str:
    """Nagłówek kontekstowy chunka, np. `[Prawo o ruchu drogowym › Oddział 7 … › Art. 26]`."""
    return "[" + " › ".join([title, *headings, *([label] if label else [])]) + "]"


def legal_chunks(blocks: list[Block], title: str, size: int, overlap: int) -> list[Chunk]:
    """Chunki jednego dokumentu wg jego struktury (patrz docstring modułu)."""
    if not blocks:
        return []
    source = blocks[0].metadata["source"]
    pieces: list[tuple[tuple[str, ...], str, list[Line]]] = []
    for group in _merge_units(split_units(document_lines(blocks)), size):
        lines = [line for unit in group for line in unit.lines]
        for part in _split_long(lines, size, overlap):
            pieces.append((group[0].headings, _labels(group), part))

    chunks: list[Chunk] = []
    for index, (headings, label, lines) in enumerate(pieces):
        pages = sorted({line.page for line in lines if line.page is not None})
        source_ids = [f"{source}#p{p}" for p in pages] if pages else [source]
        meta: dict[str, Any] = {
            "source": source,
            "page": pages[0] if pages else None,
            "section": " › ".join([*headings[-1:], *([label] if label else [])]),
            "source_ids": source_ids,
            "chunking": "legal",
            "chunk_index": index,
        }
        body = "\n".join(line.text for line in lines)
        chunks.append(Chunk(text=f"{header(title, headings, label)}\n{body}", metadata=meta))
    return chunks
