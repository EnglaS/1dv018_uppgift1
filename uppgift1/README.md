# 1DV018 – Programmeringsuppgift 1 (Python)

Detta repo innehåller lösningar och mätningar för:

* **Union-Find**

  * Quick-Find
  * Weighted Quick-Union + Path Compression
* **3Sum**

  * Brute force (O(N³))
  * Två pekare / sorterad (O(N²))

Projektet är strukturerat för att enkelt kunna köra tester, benchmarks och notebook-analyser.

## Krav & installation

* Python 3.11 (rekommenderat via **conda**)
* Installera miljön (från projektroten):

```bash
conda env create -f environment.yml
conda activate algods
```

### (Valfritt) Jupyter-kernel i VS Code

```bash
python -m ipykernel install --user --name algods --display-name "Python (algods)"
```

## Projektstruktur (kort)

```
src/algods/                 # själva implementationerna
scripts/                    # benchmark-skript
tests/                      # pytest-tester
notebooks/                  # CSV-resultat + grafer + notebookar
```

---

## Så kör du programmen

### Tester (snabb verifikation)

```bash
conda activate algods
pytest -q
```

### Union-Find – benchmark & analys

1. Kör benchmark (skriver CSV):

```bash
python scripts/bench_unionfind.py
# -> notebooks/unionfind_results.csv
```

2. Öppna notebook:

* `notebooks/perf_unionfind.ipynb` (VS Code/Cursor → kernel **Python (algods)**)
* Kör alla celler för att generera grafer (PNG sparas i `notebooks/`).

### 3Sum – benchmark & analys

1. Kör benchmark (skriver CSV):

```bash
python scripts/bench_threesum.py
# -> notebooks/threesum_results.csv
```

2. Öppna notebook:

* `notebooks/perf_threesum.ipynb` (alternativt kör cellerna i union-find-notebooken)
* Kör alla celler för att generera grafer.

> Alla skript är självbärande och lägger automatiskt till `src/` på `PYTHONPATH`.

---

# Union-Find: Metod, parametrar, resultat & slutsats

## Metod

* Implementerade:

  * **Quick-Find** (`src/algods/unionfind_quickfind.py`)
  * **Weighted Quick-Union + Path Compression** (`src/algods/unionfind_quickunion.py`)
* Gemensam benchmark-grid i `scripts/bench_unionfind.py` (samma `n`, `ops`, `ratio_union` för båda).
  Resultat: **`notebooks/unionfind_results.csv`**.
* Analys i `notebooks/perf_unionfind.ipynb` (sparar grafer som PNG).

### Repro

```bash
conda activate algods
python scripts/bench_unionfind.py
# öppna notebooks/perf_unionfind.ipynb och kör
```

## Parametrar (gemensam grid)

* Antal element `n`: **1 000, 5 000, 10 000, 20 000**
* Union-andel: **0.3**, **0.6**
* Repetitioner per mätpunkt: **3** (medel + std), seed **42**
* Operationer per körning: `ops = max(2000, n // 5)`
  (håller Quick-Find rimlig men jämförbar)

> *Utöver detta kördes en liten “uf-extra” för den snabba varianten på större `n`.*

## Resultat (grafer)

* **Tid per operation vs n (union-andel 0.3)**
  `notebooks/plot_time_per_op_vs_n_union_30.png`
* **Tid per operation vs n (union-andel 0.6)**
  `notebooks/plot_time_per_op_vs_n_union_60.png`
* **Tid per operation vs union-andel (n=20000)**
  `notebooks/plot_time_per_op_vs_union_n20000.png`
* **Wall-time vs n (log–log)**
  `notebooks/plot_loglog_walltime_vs_n.png`

## Observationer

* **Quick-Find:** `time_per_op` ökar tydligt med `n`, särskilt vid hög union-andel → stämmer med **`union` = O(N)** (många id-uppdateringar).
* **Weighted Quick-Union + Path Compression:** `time_per_op` nästan konstant över `n` och union-andelar → i linje med **amorterad \~O(1)** (formellt O(α(N))).

## Slutsats

Mätningarna bekräftar teorin: Quick-Find är enkel men skalar dåligt när många `union` krävs; Weighted Quick-Union med path compression skalar väl och är praktiskt taget konstant per operation. För större problemstorlekar bör den viktade/komprimerade varianten användas.

### Snabbtabell

| Algoritm               | Trend när `n` ökar  | Påverkan av hög union-andel             |
| ---------------------- | ------------------- | --------------------------------------- |
| Quick-Find             | Nära linjär uppgång | Stor påverkan (blir mycket långsammare) |
| Weighted + Compression | Nästan platt        | Liten påverkan                          |

---

# 3Sum – metod, parametrar och resultat

**Algoritmer**

* `threesum_bruteforce` – O(N³)
* `threesum_two_pointers` – O(N²) (sortering + två pekare)

**Benchmark**

* Script: `scripts/bench_threesum.py` → `notebooks/threesum_results.csv`
* Data: uniforma heltal i intervallet `[-span, span]` med `span = 10*N` (minskar dubbletter för rättvis O(N²)-profil).
* Repetitioner: **3** per mätpunkt (medel + std), seed **1234**

**N-värden**

* Brute force: `N ∈ {60, 90, 120, 150}`
* Two pointers: `N ∈ {500, 1000, 2000, 4000, 8000}` (kan justeras efter dator)

**Resultat (grafer)**

* `notebooks/threesum_time_vs_n.png` – väggtid vs N
* `notebooks/threesum_loglog_time_vs_n.png` – log–log tid vs N

**Empirisk lutning (log–log)**

* Brute force: ≈ **3.09**
* Two pointers: ≈ **1.99**

**Tolkning & slutsats**

* Brute force växer kubiskt och blir snabbt opraktisk redan vid N ≈ 150–200 i Python.
* Two pointers skalar kvadratiskt och klarar N i tusental.
* När dataspridningen ökades med `span = 10*N` minskade dubbletter; den kvadratiska varianten fick lutning nära 2 (utan det ser den lätt \~linjär ut eftersom antalet unika värden begränsar antalet i-iterationer).

---

## Körsammanfattning

```bash
# Setup
conda env create -f environment.yml
conda activate algods
pytest -q

# Benchmarks
python scripts/bench_unionfind.py
python scripts/bench_threesum.py

# Notebook-analys (VS Code/Cursor)
# - öppna notebooks/perf_unionfind.ipynb och/eller perf_threesum.ipynb
# - välj kernel: "Python (algods)"
# - kör alla celler (grafer sparas i notebooks/)
```

## Övrigt

* Alla Pythonfiler som använts för analys (skript + notebookar) är inkluderade.
* Importer fungerar utan extra inställningar när skript körs från projektroten (de lägger själva till `src/` på `sys.path`).
