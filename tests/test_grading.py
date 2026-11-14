"""Testy oceny poprawności odpowiedzi – bez sieci, Ollamy i Qdranta."""

import csv

from rag.grading import extract_facts, facts_match, summarize_grades, write_grading_sheet


def test_extract_facts():
    text = "Mandat 1 500 zł (3000 zł w recydywie) oraz 15 punktów karnych."
    assert extract_facts(text) == {("1500", "zł"), ("3000", "zł"), ("15", "pkt")}
    assert extract_facts("przekroczenie od 11 do 15 km/h") == {("11", "km/h"), ("15", "km/h")}
    assert extract_facts("DMC do 2,5 t, chodnik 1,5 metra") == {("2.5", "t"), ("1.5", "m")}
    assert extract_facts("Znak B-20, kod C 06, art. 97") == set()


def test_facts_match():
    expected = "Grozi mandat 1500 zł oraz 15 punktów karnych."
    assert facts_match(expected, "To 1 500 zł i 15 pkt [1].") is True
    assert facts_match(expected, "To 1500 zł i 12 pkt [1].") is False
    assert facts_match("Brak tej informacji w dokumentach.", "Nie wiem.") is None


def _row(row_id, tags, in_scope, answered, facts_ok):
    return {
        "id": row_id,
        "question": "q",
        "tags": tags,
        "expected": "e",
        "answer": "a",
        "cited_sources": [],
        "in_scope": in_scope,
        "answered": answered,
        "facts_ok": facts_ok,
    }


def test_grading_sheet_roundtrip(tmp_path):
    rows = [
        _row("s1", ["easy"], True, True, True),  # wstępnie: poprawna
        _row("s2", ["multi"], True, True, False),  # brak części liczb → ocena ręczna
        _row("s3", ["out_of_scope"], False, False, None),  # wstępnie: poprawna_odmowa
        _row("s4", ["easy"], True, True, None),  # bez wstępnej oceny
    ]
    path = write_grading_sheet(rows, tmp_path / "ocena.csv")
    with path.open(encoding="utf-8-sig", newline="") as f:
        sheet = list(csv.DictReader(f, delimiter=";"))
    assert [r["ocena_wstepna"] for r in sheet] == ["poprawna", "", "poprawna_odmowa", ""]

    sheet[1]["ocena"] = "poprawna"  # człowiek poprawia ocenę automatu
    sheet[3]["ocena"] = "bledna"  # wariant bez polskich znaków też jest akceptowany
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(sheet[0]), delimiter=";")
        writer.writeheader()
        writer.writerows(sheet)

    summary = summarize_grades(path)
    total = summary["total"]
    assert (total["poprawna"], total["błędna"], total["poprawna_odmowa"]) == (2, 1, 1)
    assert total["recznie"] == 2
    assert total["trafnosc"] == 0.75
    assert summary["by_tag"]["easy"]["n"] == 2
