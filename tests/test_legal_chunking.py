"""Chunking `legal` (struktura aktu prawnego + nagłówki kontekstowe) – na krótkich atrapach PDF."""

from rag.chunking import Block
from rag.generate import SYSTEM_PROMPT_LEGAL, build_messages
from rag.legal_chunking import (
    Line,
    _split_long,
    default_title,
    document_lines,
    legal_chunks,
    match_heading,
    split_units,
)


def _pages(*texts: str, source: str = "ustawa.pdf") -> list[Block]:
    return [Block(text, {"source": source, "page": i}) for i, text in enumerate(texts, start=1)]


USTAWA = _pages(
    "©Kancelaria Sejmu s. 1/2\n2026-10-12\nDZIAŁ II\nRuch drogowy\nOddział 7\n"
    "Przecinanie się kierunków ruchu\nArt. 25. 1. Kierujący pojazdem ustępuje z prawej.\n"
    "Art. 26. 1. Kierujący pojazdem, zbliżając się do przejścia dla pieszych,",
    "©Kancelaria Sejmu s. 2/2\n2026-10-12\nustępuje pierwszeństwa pieszemu.\n"
    "Art. 27. (uchylony)\nOddział 8\nWłączanie się do ruchu\nArt. 28. 1. Kierujący pojazdem…",
)


def test_page_furniture_is_removed():
    texts = [line.text for line in document_lines(USTAWA)]
    assert not any(t.startswith("©Kancelaria") or t == "2026-10-12" for t in texts)


def test_units_follow_articles_and_headings():
    units = split_units(document_lines(USTAWA))
    assert [u.label for u in units] == ["Art. 25", "Art. 26", "Art. 28"]  # art. 27 uchylony
    art26 = units[1]
    assert art26.headings == ("DZIAŁ II Ruch drogowy", "Oddział 7 Przecinanie się kierunków ruchu")
    assert {line.page for line in art26.lines} == {1, 2}  # artykuł przechodzi przez 2 strony
    assert units[2].headings[-1] == "Oddział 8 Włączanie się do ruchu"


def test_chunk_has_context_header_and_all_pages_as_source_ids():
    chunks = legal_chunks(USTAWA, "Prawo o ruchu drogowym", size=300, overlap=0)
    art26 = next(c for c in chunks if "Art. 26." in c.text)
    assert art26.text.startswith(
        "[Prawo o ruchu drogowym › DZIAŁ II Ruch drogowy › "
        "Oddział 7 Przecinanie się kierunków ruchu › Art. 25 – Art. 26]\n"
    )
    assert art26.metadata["source_ids"] == ["ustawa.pdf#p1", "ustawa.pdf#p2"]
    assert art26.metadata["page"] == 1
    assert art26.metadata["chunking"] == "legal"
    assert [c.metadata["chunk_index"] for c in chunks] == list(range(len(chunks)))


def test_small_units_under_same_heading_are_merged():
    chunks = legal_chunks(USTAWA, "Ustawa", size=500, overlap=0)
    labels = [c.metadata["section"] for c in chunks]
    assert any(label.endswith("Art. 25 – Art. 26") for label in labels)
    # Art. 28 jest pod innym oddziałem → osobny chunk mimo wolnego miejsca.
    assert any(label.endswith("Art. 28") for label in labels)


TARYFIKATOR = _pages(
    "Dziennik Ustaw – 4 – Poz. 2484\nII. Przepisy o bezpieczeństwie pieszych\n"
    "A. Naruszenie przez kierującego pojazdem mechanicznym\n"
    "41 Wyprzedzanie pojazdu na przejściu dla pieszych 1500 / 3000\n"
    "B. Naruszenie przez kierującego pojazdem innym niż mechaniczny\n"
    "45 Nieustąpienie pierwszeństwa pieszemu 50−500\n"
    "III. Przepisy dotyczące ruchu pojazdów\nH. Holowanie\n150 Holowanie bez linki 100\n"
    "I. Przepisy dodatkowe o ruchu rowerów\n160 Jazda rowerem po chodniku 50",
    source="taryfikator.pdf",
)


def test_table_sections_are_separate_chunks_with_section_header():
    chunks = legal_chunks(TARYFIKATOR, "Taryfikator mandatów", size=800, overlap=0)
    by_text = {c.text.split("\n", 1)[1]: c.text.split("\n", 1)[0] for c in chunks}
    assert by_text["41 Wyprzedzanie pojazdu na przejściu dla pieszych 1500 / 3000"].endswith(
        "A. Naruszenie przez kierującego pojazdem mechanicznym]"
    )
    assert by_text["45 Nieustąpienie pierwszeństwa pieszemu 50−500"].endswith(
        "B. Naruszenie przez kierującego pojazdem innym niż mechaniczny]"
    )


def test_letter_i_after_h_is_a_subsection_not_a_roman_numeral():
    current = ["", "III. Przepisy dotyczące ruchu pojazdów", "H. Holowanie"]
    assert match_heading("I. Przepisy dodatkowe o ruchu rowerów", current).level == 2
    assert match_heading("I. Przepisy o ruchu pieszych", ["", "", ""]).level == 1
    chunks = legal_chunks(TARYFIKATOR, "T", size=800, overlap=0)
    rower = next(c for c in chunks if "Jazda rowerem" in c.text)
    assert "III. Przepisy dotyczące ruchu pojazdów › I. Przepisy dodatkowe" in rower.text


def test_punkty_rows_are_units():
    blocks = _pages(
        "E. Naruszenia przepisów dotyczących dopuszczalnej prędkości\n"
        "Przekroczenie dopuszczalnej prędkości:\nE 01 – o więcej niż 70 km/h 15\n"
        "E 02 – od 61 do 70 km/h 14",
        source="punkty.pdf",
    )
    units = split_units(document_lines(blocks))
    assert [u.label for u in units] == ["", "E 01", "E 02"]


def test_long_unit_is_cut_before_item_start_with_overlap():
    lines = [
        Line("Art. 20. 1. Prędkość wynosi:", 1),
        Line("a) na autostradzie – 140 km/h,", 1),
        Line("b) na drodze ekspresowej jednojezdniowej – 100", 1),
        Line("km/h,", 1),
        Line("c) na pozostałych drogach – 90 km/h.", 2),
    ]
    pieces = _split_long(lines, size=110, overlap=40)
    texts = ["\n".join(line.text for line in piece) for piece in pieces]
    assert all("– 100\nkm/h," in t or "– 100" not in t for t in texts)  # punkt b) w całości
    assert "b)" not in texts[0]  # cięcie PRZED punktem b), a nie w jego środku
    assert texts[1].startswith("a) na autostradzie")  # overlap: końcówka poprzedniego kawałka


def test_default_title():
    assert default_title("taryfikator_punktow.pdf") == "taryfikator punktow"


def test_legal_prompt_style():
    messages = build_messages("Pytanie?", [], prompt_style="legal")
    assert messages[0]["content"] == SYSTEM_PROMPT_LEGAL
    assert "recydywy" in messages[0]["content"]
