"""Dekompozycja zapytania (multi-query) i fuzja RRF – na atrapach, bez sieci."""

from dataclasses import replace
from types import SimpleNamespace

import pytest

from rag import query_rewrite, retrieve
from rag.config import load_settings
from rag.query_rewrite import SubQueries, decompose_query
from rag.retrieve import Hit, rrf_fuse
from rag.structured import StructuredOutputError


def _hit(name: str) -> Hit:
    return Hit(text=f"tekst {name}", score=0.5, metadata={"source": name, "chunk_index": 0})


def _names(hits: list[Hit]) -> list[str]:
    return [h.metadata["source"] for h in hits]


@pytest.fixture
def settings(monkeypatch):
    monkeypatch.setenv("STRUCTURED_OUTPUT", "prompt")
    decompose_query.cache_clear()
    return replace(load_settings(env_file=None), query_strategy="decompose")


# --------------------------------------------------------------------------- RRF


def test_rrf_rewards_chunks_found_by_many_queries():
    a, b, c = _hit("a"), _hit("b"), _hit("c")
    fused = rrf_fuse([[a, b], [c, b], [b]], k=3, keep_top_of_each=False)
    assert _names(fused)[0] == "b"  # w trzech rankingach
    assert fused[0].score == pytest.approx(1 / 62 + 1 / 62 + 1 / 61)


def test_rrf_deduplicates_and_respects_k():
    a, b = _hit("a"), _hit("b")
    fused = rrf_fuse([[a, b], [a, b]], k=5)
    assert _names(fused) == ["a", "b"]


def test_rrf_keeps_best_hit_of_each_ranking():
    # „p” (punkty) jest 1. tylko w jednej liście; x, y są średnio wysoko w dwóch listach.
    x, y, z, p = _hit("x"), _hit("y"), _hit("z"), _hit("p")
    rankings = [[z, x, y], [z, y, x], [p]]
    assert "p" not in _names(rrf_fuse(rankings, k=3, keep_top_of_each=False))
    assert "p" in _names(rrf_fuse(rankings, k=3, keep_top_of_each=True))


def test_retrieve_with_decompose_fuses_all_queries(settings, monkeypatch):
    monkeypatch.setattr(query_rewrite, "decompose_query", lambda q, s: ("mandat", "punkty"))
    results = {
        "pytanie": [_hit("ustawa"), _hit("inne")],
        "mandat": [_hit("taryfikator_mandatow")],
        "punkty": [_hit("taryfikator_punktow")],
    }
    seen: list[str] = []

    def fake_search(query, settings, k, collection, filters=None):
        seen.append(query)
        return results[query]

    monkeypatch.setattr(retrieve, "dense_search", fake_search)
    hits = retrieve.retrieve("pytanie", settings, k=3)
    assert seen == ["pytanie", "mandat", "punkty"]
    assert set(_names(hits)) == {"ustawa", "taryfikator_mandatow", "taryfikator_punktow"}


# --------------------------------------------------------------------------- dekompozycja


def test_subqueries_cleanup():
    assert SubQueries.model_validate({"queries": "jedno"}).queries == ["jedno"]
    raw = {"queries": [" a ", "", "a", "b", "c", "d"]}
    assert SubQueries.model_validate(raw).queries == ["a", "b", "c"]


class FakeLLM:
    def __init__(self, reply: str):
        self.reply = reply
        self.calls = 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, **kwargs):
        self.calls += 1
        msg = SimpleNamespace(content=self.reply, tool_calls=None)
        return SimpleNamespace(choices=[SimpleNamespace(message=msg)])


def test_decompose_query_parses_and_caches(settings, monkeypatch):
    fake = FakeLLM('{"queries": ["Pytanie?", "grzywna za X", "punkty karne za X"]}')
    monkeypatch.setattr(query_rewrite, "llm_client", lambda s: fake)
    assert decompose_query("Pytanie?", settings) == ("grzywna za X", "punkty karne za X")
    decompose_query("Pytanie?", settings)
    assert fake.calls == 1  # drugi raz z cache (eval robi retrieval dwa razy)


def test_decompose_query_falls_back_to_no_subqueries(settings, monkeypatch):
    def broken(*args, **kwargs):
        raise StructuredOutputError("zły JSON")

    monkeypatch.setattr(query_rewrite, "llm_client", lambda s: None)
    monkeypatch.setattr(query_rewrite, "complete_structured", broken)
    assert decompose_query("Pytanie?", settings) == ()


def test_invalid_query_strategy(monkeypatch):
    monkeypatch.setenv("QUERY_STRATEGY", "magic")
    with pytest.raises(ValueError, match="QUERY_STRATEGY"):
        load_settings(env_file=None)
