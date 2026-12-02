# AGENTS.md

Kontekst dla agentów kodujących (Claude Code, Codex, Cursor, Copilot…) pracujących w tym repo.
Czytaj w całości przed zmianami. Instrukcje dla ludzi: `README.md`.

## Cel projektu

Starter RAG dla studentów kursu „Inżynieria dużych modeli językowych” (WEiTI PW). Priorytetem jest
**czytelność dydaktyczna**: student ma zrozumieć cały przepływ, czytając kod. Wybieraj proste,
jawne rozwiązania zamiast sprytnych abstrakcji. Repo musi działać na laptopach 8–16 GB
(macOS/Windows/Linux).

To repo jest projektem zespołowym zbudowanym na starterze: **asystent prawa o ruchu drogowym
i taryfikatorów** (mandaty, punkty karne, znaki) – szczegóły w `README.md`. Dane źródłowe to akty
prawne z ISAP w `data/raw` (stan na 14.11.2026). Złoty zbiór to `eval/golden_set.jsonl`: 150 pytań
(easy / multi / out_of_scope) ze źródłami na poziomie stron (`plik.pdf#pN`).

## Architektura

```
cli.py ──► ingest.py ──► normalize.py ──► chunking.py ──► embeddings.py ──► store.py (Qdrant)
   │            └────► legal_chunking.py (CHUNKING=legal, E2)
   ├─► generate.py ──► retrieve.py ──► embeddings.py, store.py
   │                       └────────► query_rewrite.py (QUERY_STRATEGY=decompose, E2) ──► llm.py
   │        └────────► structured.py ──► llm.py (OpenAI SDK, base_url z .env)
   ├─► agent.py ────► retrieve.py (narzędzie search_docs), llm.py
   ├─► eval.py ─────► retrieve.py, generate.py, grading.py (ocena odpowiedzi, arkusz CSV)
   └─► check.py ────► wszystko powyżej (smoke test)
config.py – jedyne źródło ustawień (dataclass `Settings` z .env)
```

Kluczowe kontrakty:
- **Chunk payload** w Qdrancie: `text`, `source`, `page`|`section`, `source_ids` (lista), `chunking`,
  `chunk_index`, `embed_model`. Wektor nazwany `dense` (miejsce na sparse `bm25`).
- **`source_ids`** są niezależne od chunkingu (`plik.pdf#p3`, `plik.md#Sekcja`, `plik.txt`);
  złote zbiory w `eval/*.jsonl` się do nich odwołują. Zmiana formatu = aktualizacja złotych zbiorów.
- **Cytowania**: model zwraca numery fragmentów kontekstu (`Answer.citations`), mapowanie na źródła
  robi kod (`RagResult.cited_hits`). Nie każ modelowi przepisywać nazw plików.
- **Structured output**: zawsze przez `structured.complete_structured()` (`auto`: native → prompt;
  `tool` tylko jawnie w `.env`). Nie wywołuj `response_format` bezpośrednio – nie działa na Ollamie z runnerem MLX.

## Komendy

```bash
make setup | pull | up | down          # środowisko
make check                             # smoke test (wymaga Ollamy i Qdranta)
make ingest [DATA=...] [ARGS=...]      # uv run rag ingest
make ask Q="..." | make agent Q="..."  # uv run rag ask / agent
make eval [ARGS=--generate]            # uv run rag eval
make test                              # pytest, bez sieci – uruchamiaj po każdej zmianie
make lint                              # ruff check + ruff format --check
```

Przed zakończeniem pracy: `make lint && make test`. Jeśli zmieniasz retrieval, chunking albo prompt –
także `make eval` i porównaj z poprzednim wynikiem w `eval/results/`.

## Konwencje

- Python 3.12, `uv` (zależności tylko przez `uv add`), typy w sygnaturach, docstring w każdym
  module i publicznej funkcji. Ruff (`line-length = 100`).
- Docstringi, komentarze i komunikaty dla użytkownika **po polsku**, ale terminy techniczne
  **po angielsku**: embedding, chunk, chunking, retrieval, reranking, bag of words, prompt, tool calling.
  Nie tłumacz ich („osadzenie”, „fragmentacja” – źle).
- Małe moduły o jednej odpowiedzialności; nowe techniki jako osobne funkcje włączane flagą/ustawieniem,
  a nie przepisanie istniejących.
- Nowe ustawienie = pole w `Settings` + wpis w `.env.example` z komentarzem + wiersz w README.
- Testy jednostkowe nie mogą wymagać sieci, Ollamy ani Qdranta (atrapy jak w `tests/test_structured.py`,
  Qdrant `:memory:`).
- Błędy dla użytkownika: `RuntimeError`/`ValueError` z komunikatem „co się stało + jak naprawić”
  (CLI wypisuje je bez tracebacka).
- Commity małe i logiczne, opis po polsku lub angielsku, bez sekretów.

## Czego NIE robić

- **Nie uruchamiaj Ollamy w Dockerze** – na Macu brak dostępu do Metal (GPU). `docker-compose.yml`
  jest tylko dla Qdranta.
- **Nie dodawaj LangChaina, LlamaIndexa ani innych frameworków RAG/agentowych** – cały sens repo
  to jawny, zrozumiały kod. LLM i embeddingi wyłącznie przez SDK `openai` z `base_url`.
- **Nie instaluj niczego globalnie** (`pip install`, `brew install`, `npm -g`) bez pytania użytkownika.
- **Nie commituj** `.env`, kluczy API, `eval/results/*`, `.qdrant/`. Wyjątek: PDF-y w `data/raw` są
  w repo celowo (publiczne akty prawne) – nie usuwaj ich z gita. Oficjalne pomiary (te do raportu)
  przenosimy z `eval/results/` do osobnego folderu w `eval/`, np. `eval/baseline/` – te foldery są w repo.
- **Nie zmieniaj oczekiwanych odpowiedzi** w `eval/golden_set.jsonl` bez zgody zespołu – zestaw jest
  zamrożony przed pomiarem bazowym, a porównania przed/po wymagają tej samej wersji.
- Nie zmieniaj `EMBED_MODEL` w kodzie ani domyślnych wartości bez ponownego ingestu i aktualizacji README.
- Nie ustawiaj domyślnie thinkingu (`LLM_REASONING_EFFORT`) na nic innego niż `none` – qwen3.5
  z thinkingiem odpowiada ~100× wolniej.
- Nie zakładaj, że `response_format` / `tool_choice` są respektowane przez każdy serwer.
- Nie wstawiaj do kodu twardych adresów, kluczy ani nazw modeli poza `config.py`.
