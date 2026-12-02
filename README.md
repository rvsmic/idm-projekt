# Projekt IDM: Asystent Prawa o Ruchu Drogowym i Taryfikatora

**Autorzy:** Mateusz Chmurzyński, Michał Rusinek

## 1. Temat projektu

Projekt zakłada stworzenie asystenta, który pomaga użytkownikom sprawdzać przepisy ruchu drogowego oraz ustalać konsekwencje popełnionych wykroczeń, w tym wysokość mandatów i liczbę punktów karnych. System wykorzystuje podejście RAG (Retrieval-Augmented Generation) oraz lokalny model językowy (LLM), aby udzielać odpowiedzi na podstawie oficjalnych aktów prawnych.

## 2. Jaki problem rozwiązuje system?

Informacje potrzebne do oceny konkretnego wykroczenia są często rozproszone w kilku aktach prawnych. Przepisy określające zasady zachowania na drodze, wysokość grzywny i liczbę punktów karnych znajdują się w różnych dokumentach, dlatego znalezienie kompletnej odpowiedzi może wymagać samodzielnego przeanalizowania kilku źródeł.

Dodatkowym wyzwaniem jest sposób, w jaki kierowcy zadają pytania. Zamiast posługiwać się terminologią prawną, używają potocznych określeń, takich jak „jazda na zderzaku”, albo opisują konkretne sytuacje, np. wyprzedzanie na przejściu dla pieszych.

Asystent ma rozpoznawać intencję użytkownika, wyszukiwać odpowiednie fragmenty dokumentów i łączyć informacje z różnych źródeł w jednej odpowiedzi. Przykładowo, na pytanie „Jaka kara grozi za jazdę na zderzaku na autostradzie - mandat i punkty?” system powinien znaleźć zarówno przepisy dotyczące bezpiecznego odstępu, jak i informacje o konsekwencjach danego wykroczenia.

Odpowiedzi mają być oparte na dostarczonych dokumentach i zawierać odwołania do źródeł, tak aby użytkownik mógł samodzielnie zweryfikować przedstawione informacje.

## 3. Zakres danych

### Dokumenty źródłowe (RAG)

System korzysta z oficjalnych aktów prawnych pobranych z systemu ISAP i zapisanych w formacie PDF w katalogu `data/raw/` (stan prawny na 14.11.2026):

| Plik | Akt | Publikacja | Uwagi |
|---|---|---|---|
| `prawo_o_ruchu_drogowym.pdf` | Ustawa z dnia 20 czerwca 1997 r. - Prawo o ruchu drogowym | tekst ujednolicony Kancelarii Sejmu z 12.10.2026 | |
| `taryfikator_mandatow.pdf` | Rozporządzenie Prezesa Rady Ministrów z dnia 30 grudnia 2021 r. zmieniające rozporządzenie w sprawie wysokości grzywien nakładanych w drodze mandatów karnych za wybrane rodzaje wykroczeń | Dz.U. 2021 poz. 2484 | nadaje nowe brzmienie tabeli B (wykroczenia drogowe), obowiązuje od 1.01.2022 |
| `taryfikator_mandatow_zmiana_2023.pdf` | Rozporządzenie Prezesa Rady Ministrów z dnia 30 czerwca 2023 r. zmieniające to samo rozporządzenie | Dz.U. 2023 poz. 1256 | dodaje pozycje 101a i 154a (pojazdy ciężarowe na autostradach i drogach ekspresowych) |
| `taryfikator_punktow.pdf` | Rozporządzenie Ministra Spraw Wewnętrznych i Administracji z dnia 29 maja 2026 r. w sprawie ewidencji kierujących pojazdami naruszających przepisy ruchu drogowego | Dz.U. 2026 poz. 724 | obowiązuje od 3.06.2026 (zastąpiło rozporządzenie z 2023 r.) |
| `znaki_i_sygnaly_drogowe.pdf` | Rozporządzenie Ministrów Infrastruktury oraz Spraw Wewnętrznych i Administracji z dnia 31 lipca 2002 r. w sprawie znaków i sygnałów drogowych | tekst jednolity Dz.U. 2019 poz. 2310 | bez późniejszych nowelizacji (Dz.U. 2021 poz. 433 i 2065, 2022 poz. 2372, 2026 poz. 133) |

Znane ograniczenia danych:

- Taryfikator mandatów nie ma aktualnego oficjalnego tekstu ujednoliconego, dlatego zamiast jednego dokumentu w bazie są dwie nowelizacje, które razem zawierają obowiązujące stawki za wykroczenia drogowe (tabela B).
- Rozporządzenie o znakach jest w wersji z 2019 r.; późniejsze nowelizacje dotyczą głównie znaków informacyjnych i znaków kierunku.
- Wzory znaków są w rozporządzeniu grafikami, więc ich wygląd (kształt, kolory) nie jest dostępny dla systemu w formie tekstu.

### Zestaw ewaluacyjny (Golden Set)

Do oceny działania systemu przygotowano zbiór 150 pytań zapisany w pliku `eval/golden_set.jsonl` (90 `easy`, 34 `multi`, 26 `out_of_scope`). Każde pytanie ma oczekiwaną odpowiedź oraz źródła wskazane na poziomie stron dokumentów (np. `prawo_o_ruchu_drogowym.pdf#p32`), niezależnie od strategii chunkingu. Oczekiwane odpowiedzi zweryfikowano z treścią dokumentów 14.11.2026; od pomiaru bazowego zestaw jest zamrożony.

Pytania obejmują różne rodzaje zapytań, od prostych pytań o przepisy po przypadki wymagające połączenia informacji z kilku dokumentów.

Zbiór podzielono na trzy kategorie:

- **`easy`** - proste pytania dotyczące przepisów i znaków drogowych, również sformułowane językiem potocznym.
- **`multi`** - pytania wymagające połączenia informacji z kilku źródeł, np. ustalenia zasad dotyczących danego wykroczenia, wysokości mandatu i liczby punktów karnych.
- **`out_of_scope`** - pytania wykraczające poza zakres dostępnych aktów prawnych, np. dotyczące akcyzy, mechaniki pojazdów, ubezpieczeń OC/AC czy mandatów za granicą. Ta kategoria pozwala sprawdzić, czy system potrafi rozpoznać pytania, na które nie powinien odpowiadać na podstawie dostępnej bazy wiedzy.

Golden set służy do porównywania odpowiedzi systemu i oceny, czy poprawnie wyszukuje informacje, łączy dane z różnych dokumentów oraz rozpoznaje pytania spoza swojego zakresu.

## 4. Zadanie agenta w etapie 3 (Tool Calling)

W trzecim etapie projektu (E3) system zostanie rozszerzony o narzędzia napisane w Pythonie. Pozwolą one wykonywać obliczenia i sprawdzać warunki, w których samo generowanie odpowiedzi przez model językowy mogłoby prowadzić do błędów.

Planowane narzędzia:

1. **`calculate_speeding_penalty`** - obliczanie konsekwencji przekroczenia prędkości na podstawie podanej prędkości i obowiązującego limitu. Narzędzie uwzględni odpowiednią stawkę mandatu, punkty karne, przesłanki recydywy oraz warunki związane z zatrzymaniem prawa jazdy na 3 miesiące.

2. **`calculate_safe_distance`** - obliczanie wymaganego odstępu od poprzedzającego pojazdu na autostradzie lub drodze ekspresowej oraz sprawdzanie szczególnych zasad dotyczących odstępu w tunelach.

3. **`check_driver_points_limit`** - sprawdzanie, czy liczba punktów karnych kierowcy przekracza właściwy limit, z uwzględnieniem stażu kierowcy i zasad dotyczących okresu obowiązywania punktów.

Połączenie wyszukiwania dokumentów, generowania odpowiedzi przez LLM i deterministycznych narzędzi ma zwiększyć spójność oraz wiarygodność odpowiedzi. RAG będzie dostarczał kontekst prawny, a narzędzia pomogą przeprowadzać obliczenia i weryfikować określone warunki.

## 5. Uruchomienie

Pełne instrukcje instalacji (wymagania sprzętowe, okno kontekstu Ollamy, Gemini API, troubleshooting) są w [README_orig.md](README_orig.md). Skrócona ścieżka - działa także na Windowsie bez `make`:

```bash
uv sync                              # zależności (Python 3.12)
cp .env.example .env                 # Windows: copy .env.example .env
ollama pull qwen3.5:4b               # 16 GB RAM: qwen3.5:9b (zmień LLM_MODEL w .env)
ollama pull qwen3-embedding:0.6b
docker compose up -d                 # Qdrant; bez Dockera ustaw w .env QDRANT_URL=local:./.qdrant
uv run rag check                     # smoke test
uv run rag ingest                    # indeksuje data/raw (DATA_DIR w .env)
uv run rag ask "Jaki mandat grozi za jazdę na zderzaku na autostradzie?"
uv run rag eval --generate           # ewaluacja na eval/golden_set.jsonl
uv run rag grade eval/results/<plik>_ocena.csv   # podsumowanie oceny odpowiedzi
```

Przy `--generate` ewaluacja zapisuje w `eval/results/` także arkusz `…_ocena.csv` (otwiera się w Excelu i Google Sheets). Kolumna `ocena_wstepna` jest wypełniana automatycznie - m.in. na podstawie tego, czy kwoty, punkty i inne liczby z oczekiwanej odpowiedzi pojawiają się w odpowiedzi systemu. W kolumnie `ocena` wpisujecie ręcznie `poprawna`, `błędna` albo `poprawna_odmowa`; ma ona pierwszeństwo przed oceną wstępną. `uv run rag grade` liczy z arkusza wyniki per kategoria i zapisuje tabelę `…_wynik.md`.

Folder `eval/results/` jest ignorowany przez gita (brudnopis na próbne uruchomienia). Pomiary, które idą do raportu, przenosimy do osobnego folderu w `eval/`, np. `eval/baseline/` dla wyniku bazowego.

Przed pierwszym uruchomieniem ustaw zmienną systemową `OLLAMA_CONTEXT_LENGTH=8192` i zrestartuj Ollamę - inaczej Ollama po cichu obcina zbyt długi prompt (szczegóły w README_orig.md).

## 6. Wynik bazowy (E1)

Pomiar wykonano 14.11.2026 na całym zbiorze `eval/golden_set.jsonl` (150 pytań).

- **Konfiguracja:** LLM `qwen3.5:4b`, embedding `qwen3-embedding:0.6b`, chunking
  `recursive` (800/120), `TOP_K=5`, structured output `auto` (w pomiarze użyto native).
- **Retrieval:**

  | kategoria | pytań | recall@1 | recall@3 | recall@5 | MRR |
  |---|---:|---:|---:|---:|---:|
  | `easy` | 90 | 0.40 | 0.67 | 0.78 | 0.56 |
  | `multi` | 34 | 0.17 | 0.38 | 0.47 | 0.63 |
  | `out_of_scope` | 26 | — | — | — | — |

- **Odpowiedzi:**

  | kategoria | pytań | poprawne | błędne | poprawne odmowy | trafność |
  |---|---:|---:|---:|---:|---:|
  | `easy` | 90 | 40 | 50 | 0 | 44% |
  | `multi` | 34 | 2 | 32 | 0 | 6% |
  | `out_of_scope` | 26 | 0 | 0 | 26 | 100% |
  | **razem** | **150** | **42** | **82** | **26** | **45%** |

- **Pliki z wynikami:** [JSON z odpowiedziami](eval/baseline/20261114-170738_golden_set_docs_qwen3.5-4b.json),
  [raport retrieval](eval/baseline/20261114-170738_golden_set_docs_qwen3.5-4b.md),
  [arkusz ocen](eval/baseline/20261114-170738_golden_set_docs_qwen3.5-4b_ocena.csv) i
  [podsumowanie ocen](eval/baseline/20261114-170738_golden_set_docs_qwen3.5-4b_ocena_wynik.md).

## 7. Etap 2 (E2): zaawansowany RAG

Analiza wyniku E1 pokazała trzy źródła błędów:

1. **Pytania `multi` przegrywają w retrievalu**: jedno zapytanie zwraca top-5 i przeważnie nie
   trafia we wszystkie trzy dokumenty (przepis, mandat, punkty); 31 z 34 pytań miało niepełny
   retrieval (recall@5 = 0.47).
2. **Chunki tracą kontekst**: chunking po stronach PDF rozcina artykuły, a wiersz taryfikatora
   („o 11–15 km/h 100”) nie wie, z którego działu pochodzi. Model mylił np. stawki dla pojazdu
   mechanicznego (1500 zł) i innego niż mechaniczny (50–500 zł).
3. **Model źle czyta poprawny kontekst**: 33 z 70 pytań `easy` z pełnym retrievalem miało błędną
   odpowiedź (pomylone pozycje wyliczeń i tabel, odmowy mimo odpowiedzi w kontekście).

Każda technika jest osobną funkcją włączaną w `.env`; domyślne wartości odtwarzają E1.

| Technika | Ustawienie | Kod | Cel |
|---|---|---|---|
| **Chunking wg struktury + nagłówki kontekstowe** | `CHUNKING=legal` (ingest) | `src/rag/legal_chunking.py` | Jednostką jest artykuł / paragraf / wiersz taryfikatora punktów; chunk zaczyna się nagłówkiem `[tytuł dokumentu › dział › część › Art. N]`; `source_ids` = wszystkie strony chunka. Długie artykuły cięte przed początkiem ustępu/punktu. |
| **Dekompozycja zapytania + RRF** | `QUERY_STRATEGY=decompose` | `src/rag/query_rewrite.py`, `retrieve.rrf_fuse` | LLM rozbija pytanie na 1–3 zapytania językiem przepisów (przepis / grzywna / punkty), retrieval dla każdego, fuzja Reciprocal Rank Fusion z gwarancją, że najlepszy wynik każdego zapytania trafia do kontekstu. |
| **Prompt dla aktów prawnych** | `PROMPT_STYLE=legal` | `generate.SYSTEM_PROMPT_LEGAL` | Opis źródeł, zapis „1500 / 3000” (recydywa), czytanie właściwego wiersza tabeli, częściowa odpowiedź zamiast odmowy. |

### Jak uruchomić pomiary

Wartości z powłoki mają pierwszeństwo przed `.env`, więc kolejne warianty puszczamy bez edycji
pliku (Windows: zmieniamy wartości w `.env`). Wynik E1 zostaje w kolekcji `docs`, chunking
`legal` idzie do osobnej kolekcji `docs_legal`.

```bash
# 0. jednorazowo: indeks z chunkingiem legal (osobna kolekcja, E1 zostaje nietknięte)
uv run rag ingest --chunking legal --collection docs_legal --recreate

# 1. ablacja retrievalu (szybko, bez ręcznej oceny): recall@k i MRR per kategoria
uv run rag eval                                                            # E1 – kontrola
uv run rag eval --collection docs_legal                                    # + chunking legal
QUERY_STRATEGY=decompose uv run rag eval                                   # + decompose
QUERY_STRATEGY=decompose uv run rag eval --collection docs_legal           # legal + decompose

# 2. pomiar końcowy z generacją (wszystkie trzy techniki) i ręczna ocena arkusza
QUERY_STRATEGY=decompose PROMPT_STYLE=legal uv run rag eval --generate --collection docs_legal
uv run rag grade eval/results/<plik>_ocena.csv
```

Wyniki, które idą do raportu, przenosimy do `eval/e2/` (jak `eval/baseline/` dla E1).
Konfiguracja każdego przebiegu jest zapisana w JSON-ie wyników (`config`), a nazwa pliku zawiera
kolekcję i włączone techniki.

Uwagi do porównania:
- `ctx_chars` w `legal` jest nieco większe niż w E1 (nagłówek kontekstowy ~100–200 znaków na chunk);
  chunk przechodzący przez dwie strony liczy się jako trafienie obu (`source_ids`).
- `decompose` to +1 wywołanie LLM na pytanie (dłuższy czas odpowiedzi – raportujemy `latency_s`).
- Golden set i model (`qwen3.5:4b`) bez zmian – porównanie przed/po na tym samym zestawie.

### Oczekiwania i ryzyka (przed pomiarem)

Spodziewamy się wzrostu recall@5 dla `multi` (chunking `legal` + `decompose`)
oraz poprawności odpowiedzi dla `easy` i `multi` (chunking `legal` + prompt `legal`). Na co uważać przy analizie wyników:
- **`out_of_scope` (E1: 100%)** – prompt `legal` zachęca do odpowiedzi częściowej zamiast odmowy,
  a `decompose` dokłada więcej „podobnych” fragmentów; model może częściej odpowiadać na pytania
  spoza zakresu. Przy wyraźnym spadku – doprecyzować warunek odmowy w `SYSTEM_PROMPT_LEGAL`.
- **Jakość dekompozycji na `qwen3.5:4b`** – mały model może generować słabe podzapytania i zaszumiać
  kontekst; przy błędzie structured output retrieval wraca do samego pytania. Warto podejrzeć
  podzapytania: `uv run rag -v ask "..."`.
- **Nagłówki kontekstowe** mogą rozmyć embedding krótkich chunków – efekt chunkingu `legal` widać
  w ablacji retrievalu.

Ablacja (E1 → +chunking `legal` → +`decompose` → oba → +prompt `legal`) pokazuje wkład każdej techniki; także pogorszenie w jednej
kategorii jest wynikiem do raportu.
