import pytest

from rag.eval import recall_at_k, reciprocal_rank, summarize, summarize_by_tag, to_markdown


def test_recall_at_k():
    retrieved = [["a"], ["b", "c"], ["d"]]
    assert recall_at_k(retrieved, ["a", "d"], k=1) == 0.5
    assert recall_at_k(retrieved, ["a", "d"], k=3) == 1.0
    assert recall_at_k(retrieved, ["c"], k=2) == 1.0


def test_reciprocal_rank():
    retrieved = [["x"], ["y"], ["a"]]
    assert reciprocal_rank(retrieved, ["a"]) == pytest.approx(1 / 3)
    assert reciprocal_rank(retrieved, ["zzz"]) == 0.0
    assert reciprocal_rank(retrieved, ["y", "a"]) == 0.5


def test_summarize_by_tag():
    rows = [
        {"id": "a", "tags": ["easy"], "recall@1": 1.0, "mrr": 1.0},
        {"id": "b", "tags": ["easy"], "recall@1": 0.0, "mrr": 0.5},
        {"id": "c", "tags": ["multi"], "recall@1": 0.5, "mrr": 1.0},
        {"id": "d", "tags": ["out_of_scope"], "refusal_ok": True},
    ]
    by_tag = summarize_by_tag(rows, ks=(1,))
    assert set(by_tag) == {"easy", "multi", "out_of_scope"}
    assert by_tag["easy"]["questions"] == 2
    assert by_tag["easy"]["recall@1"] == 0.5
    assert by_tag["easy"]["mrr"] == 0.75
    assert by_tag["multi"]["recall@1"] == 0.5
    assert by_tag["out_of_scope"]["recall@1"] is None  # pytania spoza dokumentów nie mają źródeł
    assert by_tag["out_of_scope"]["refusal_ok"] == 1.0


def test_markdown_has_tag_table():
    rows = [{"id": "a", "question": "q", "tags": ["easy"], "recall@1": 1.0, "mrr": 1.0}]
    by_tag = summarize_by_tag(rows, (1,))
    results = {"rows": rows, "summary": summarize(rows, (1,)), "by_tag": by_tag}
    md = to_markdown(results, "test")
    assert "Średnie per kategoria" in md
    assert "| easy | 1 |" in md
