"""Ocena poprawności odpowiedzi: automatyczne sprawdzenie liczb i arkusz do ręcznej oceny.

Metryki retrievalu (recall@k, MRR) mówią, czy właściwy fragment trafił do kontekstu, ale nie,
czy odpowiedź jest poprawna. W tym projekcie odpowiedź to zwykle konkretne liczby (kwota mandatu,
punkty karne, limit prędkości, odległość), więc pierwszym przybliżeniem poprawności jest
sprawdzenie, czy wszystkie liczby z oczekiwanej odpowiedzi pojawiają się w odpowiedzi systemu
(`facts_match`).

Ostateczną ocenę – poprawna / błędna / poprawna odmowa – wystawia człowiek w arkuszu CSV
(`write_grading_sheet`), a `summarize_grades` liczy z niego wyniki per kategoria
(komenda `rag grade`).
"""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any

GRADES = ("poprawna", "błędna", "poprawna_odmowa")
_GRADE_ALIASES = {"bledna": "błędna", "poprawna odmowa": "poprawna_odmowa"}

SHEET_COLUMNS = [
    "id",
    "kategoria",
    "pytanie",
    "oczekiwana_odpowiedz",
    "odpowiedz_systemu",
    "cytowane_zrodla",
    "liczby_ok",
    "ocena_wstepna",
    "ocena",
    "uwagi",
]

GRADE_HEADERS = [
    "kategoria",
    "pytań",
    "poprawne",
    "błędne",
    "poprawne odmowy",
    "bez oceny",
    "trafność",
    "ocenione ręcznie",
]

# Liczba: "1500", "1 500" (separator tysięcy), "2,5" (przecinek dziesiętny).
_NUM = r"\d{1,3}(?:[ \u00a0.]\d{3})+(?!\d)|\d+(?:,\d+)?"
# Jednostki, przy których liczba jest „faktem” do sprawdzenia (km/h przed m, żeby nie uciąć).
_UNIT = r"zł\w*|km/h|pkt|punkt\w*|cm|metr\w*|m\b|ton\w*|t\b|lat[a]?\b|minut\w*"
# Grupa liczb z jedną jednostką: "1500 zł", "od 11 do 15 km/h", "30–50 m".
_SEP = r"\s*(?:–|-|do|i|lub|albo)\s*"
_FACT = re.compile(rf"((?:{_NUM})(?:{_SEP}(?:{_NUM}))*)\s*({_UNIT})", re.IGNORECASE)

_UNIT_LABELS = (
    ("zł", "zł"),
    ("km/h", "km/h"),
    ("pkt", "pkt"),
    ("punkt", "pkt"),
    ("cm", "cm"),
    ("metr", "m"),
    ("ton", "t"),
    ("lat", "lat"),
    ("minut", "min"),
)


def _norm_number(text: str) -> str:
    """Zapis liczby do porównań: '1 500' → '1500', '2,5' → '2.5'."""
    if re.fullmatch(r"\d{1,3}(?:[ \u00a0.]\d{3})+", text):
        text = re.sub(r"[ \u00a0.]", "", text)
    value = float(text.replace(",", "."))
    return str(int(value)) if value.is_integer() else str(value)


def _norm_unit(unit: str) -> str:
    """Sprowadza odmiany jednostek do jednej etykiety ('punktów' → 'pkt', 'metra' → 'm')."""
    unit = unit.lower()
    for prefix, label in _UNIT_LABELS:
        if unit.startswith(prefix):
            return label
    return unit  # "m" albo "t"


def extract_facts(text: str) -> set[tuple[str, str]]:
    """Liczby z jednostkami, np. {('1500', 'zł'), ('15', 'pkt')}; liczby bez jednostki pomijamy.

    Numery artykułów, kody znaków („B-20”) czy kody naruszeń („C 06”) nie mają jednostki,
    więc nie są traktowane jako fakty do sprawdzenia.
    """
    facts: set[tuple[str, str]] = set()
    for match in _FACT.finditer(text):
        unit = _norm_unit(match.group(2))
        for number in re.findall(_NUM, match.group(1)):
            facts.add((_norm_number(number), unit))
    return facts


def facts_match(expected: str, answer: str) -> bool | None:
    """Czy wszystkie liczby z jednostkami z oczekiwanej odpowiedzi występują w odpowiedzi systemu.

    None = oczekiwana odpowiedź nie zawiera takich liczb, więc trzeba ją ocenić ręcznie.
    To przybliżenie: dodatkowe liczby w odpowiedzi systemu nie są karane, a liczby zapisane
    słownie („pięć punktów”) nie są rozpoznawane.
    """
    wanted = extract_facts(expected)
    if not wanted:
        return None
    return wanted <= extract_facts(answer)


def suggest_grade(row: dict[str, Any]) -> str:
    """Wstępna ocena wiersza wyników `rag eval --generate` (pusta = do oceny ręcznej)."""
    if not row.get("in_scope"):
        return "błędna" if row.get("answered") else "poprawna_odmowa"
    if not row.get("answered"):
        return "błędna"  # odmowa przy pytaniu, na które dokumenty odpowiadają
    if row.get("facts_ok") is True:
        return "poprawna"
    # Brak części liczb nie przesądza o błędzie: oczekiwana odpowiedź bywa bogatsza (np. podaje
    # przedział „51–60 km/h”, którego system nie musi powtarzać), więc te wiersze ocenia człowiek.
    return ""


def write_grading_sheet(rows: list[dict[str, Any]], path: Path) -> Path:
    """Zapisuje arkusz CSV do ręcznej oceny (UTF-8 z BOM i separator „;” – otwiera go Excel)."""
    answered = [r for r in rows if "answer" in r]
    if not answered:
        raise ValueError("Brak odpowiedzi systemu w wynikach – uruchom ewaluację z --generate.")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=SHEET_COLUMNS, delimiter=";")
        writer.writeheader()
        for r in answered:
            writer.writerow(
                {
                    "id": r["id"],
                    "kategoria": ", ".join(r.get("tags", [])),
                    "pytanie": r["question"],
                    "oczekiwana_odpowiedz": r.get("expected", ""),
                    "odpowiedz_systemu": r["answer"],
                    "cytowane_zrodla": ", ".join(r.get("cited_sources", [])),
                    "liczby_ok": {True: "tak", False: "nie"}.get(r.get("facts_ok"), ""),
                    "ocena_wstepna": suggest_grade(r),
                    "ocena": "",
                    "uwagi": "",
                }
            )
    return path


def _normalize_grade(value: str | None, row_id: str) -> str:
    """Ocena z arkusza w postaci kanonicznej; pusty napis = brak oceny."""
    grade = (value or "").strip().lower()
    grade = _GRADE_ALIASES.get(grade, grade)
    if grade and grade not in GRADES:
        raise ValueError(
            f"Nieznana ocena {value!r} w wierszu {row_id}. Dozwolone: {', '.join(GRADES)}."
        )
    return grade


def _empty_counts() -> dict[str, Any]:
    return {"n": 0, **{g: 0 for g in GRADES}, "brak": 0, "recznie": 0}


def summarize_grades(path: Path) -> dict[str, Any]:
    """Liczy oceny z arkusza CSV: ogółem (`total`) i per kategoria (`by_tag`).

    Pierwszeństwo ma kolumna `ocena` (człowiek); gdy jest pusta, liczy się `ocena_wstepna`
    (automat). `recznie` mówi, ile ocen pochodzi od człowieka, a `trafnosc` to udział ocen
    „poprawna” i „poprawna_odmowa” wśród pytań, które mają jakąkolwiek ocenę.
    """
    with path.open(encoding="utf-8-sig", newline="") as f:
        sheet = list(csv.DictReader(f, delimiter=";"))
    total: dict[str, Any] = _empty_counts()
    by_tag: dict[str, dict[str, Any]] = {}
    for row in sheet:
        manual = _normalize_grade(row.get("ocena"), row["id"])
        grade = manual or _normalize_grade(row.get("ocena_wstepna"), row["id"])
        tags = [t.strip() for t in (row.get("kategoria") or "").split(",") if t.strip()]
        for counts in [total, *(by_tag.setdefault(t, _empty_counts()) for t in tags)]:
            counts["n"] += 1
            counts[grade or "brak"] += 1
            counts["recznie"] += bool(manual)
    for counts in [total, *by_tag.values()]:
        graded = counts["n"] - counts["brak"]
        correct = counts["poprawna"] + counts["poprawna_odmowa"]
        counts["trafnosc"] = round(correct / graded, 3) if graded else None
    return {"total": total, "by_tag": dict(sorted(by_tag.items()))}


def grade_rows(summary: dict[str, Any]) -> list[list[str]]:
    """Wiersze tabeli ocen (kolumny jak `GRADE_HEADERS`): kategorie, a na końcu „razem”."""
    rows = []
    for name, c in [*summary["by_tag"].items(), ("razem", summary["total"])]:
        accuracy = "–" if c["trafnosc"] is None else f"{c['trafnosc']:.0%}"
        rows.append(
            [
                name,
                str(c["n"]),
                str(c["poprawna"]),
                str(c["błędna"]),
                str(c["poprawna_odmowa"]),
                str(c["brak"]),
                accuracy,
                str(c["recznie"]),
            ]
        )
    return rows


def grades_to_markdown(summary: dict[str, Any], title: str) -> str:
    """Tabela ocen w Markdownie (do sekcji „Wynik bazowy” w README)."""
    lines = [f"# {title}", "", "| " + " | ".join(GRADE_HEADERS) + " |"]
    lines.append("|" + "---|" * len(GRADE_HEADERS))
    lines += ["| " + " | ".join(row) + " |" for row in grade_rows(summary)]
    return "\n".join(lines) + "\n"
