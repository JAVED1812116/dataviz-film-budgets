# Methodology & Find Log — Film Budgets vs. Box Office Returns (2000–2025)

> **Course:** Data Visualization 2026/27 · Università di Milano-Bicocca  
> **Author:** `[Student Name]` (`[Student ID]` · `[University Email]`)  
> **Repository:** <https://github.com/JAVED1812116/dataviz-film-budgets> *(single link, identical across the final PDF)*  
> **Current status:** Complete through **Phase 5 (Present)** — ready for instructor DRAFT submission (with personal placeholders `[Student Name]`, `[Student ID]`, `[University Email]` kept locally for privacy until upload).  
> **Last updated:** 2026-12-31

---

## 1 · Research questions

- **Q1 (Primary):** Among feature films released from 2000 to 2025 with Wikidata-reported USD production budgets and worldwide box office grosses, how do inflation-adjusted production budgets relate to worldwide box office returns and return multiples (box office ÷ budget)?
- **Q2 (Secondary — Genres):** How do median production budgets, worldwide box office grosses, and return multiples differ across major film genres?
- **Q3 (Secondary — Inflation-adjusted trends over time):** How have inflation-adjusted (constant-USD) production budgets, worldwide box office grosses, and return multiples changed over time from 2000 to 2025?
- **Q4 (Secondary — Sequels and follow-ups):** Do films linked as sequels or follow-ups via Wikidata's `follows` property (`wdt:P155`) achieve different median budgets, worldwide box office grosses, and return multiples compared with films without a `wdt:P155` predecessor link?

**Context and audience:** Popular coverage of cinema often conflates headline box office totals with profitability and compares nominal dollars across decades. By crossing Wikidata's structured film records with World Bank US Consumer Price Index (CPI) data, this project aims to offer film analysts, cultural-economics readers, and data-literacy audiences a transparent, reproducible look at budget-to-gross efficiency—while stating clearly what reported production budgets and gross receipts cannot measure (e.g., marketing spend, studio revenue share, streaming income).

---

## 2 · Find plan (Module 4)

### Framing questions

- **Ideal dataset:** A complete, audited global registry of theatrical feature films (2000–2025) with verified production budgets, prints-and-advertising (P&A) spend, worldwide theatrical grosses, home/streaming revenue, genre taxonomy, franchise/sequel flags, and matching annual deflators.
- **How close we can get openly:** Publicly licensed open data omit P&A costs, net studio shares, and streaming revenues, and proprietary aggregators (e.g., IMDbPro, Box Office Mojo, The Numbers) restrict bulk reuse or redistribution.
- **Acceptable compromise:** Wikidata structured data (`CC0 1.0`) provides openly reusable USD production budgets, strictly scoped *worldwide* USD box office grosses, genres, release dates, durations, countries, and `wdt:P155` predecessor links; World Bank Open Data (`CC BY 4.0`) provides official annual US CPI (`FP.CPI.TOTL`) to convert nominal USD into constant USD.
- **Required variables:** Entity URI, title, earliest release date/year, USD budget (`P2130`), worldwide USD box office (`P2142` with `P3005 = Q13780930`), genre (`P136`), follows/prequel link (`P155`), runtime (`P2047`, to verify feature-film status), country (`P495`), instance types (`P31`), and annual US CPI (`FP.CPI.TOTL`).

### Four-step plan

| Step | Decision |
|---|---|
| **Where** | Wikidata Query Service (SPARQL endpoint) and World Bank Open Data API v2 (`World Development Indicators`). |
| **Options considered** | *Wikidata*: open `CC0 1.0`, live SPARQL, reproducible; **con:** crowd-sourced coverage bias toward major English-language films and sharp drop after 2022. Filtering `pq:P3005 wd:Q13780930` reduced distinct candidate films (before earliest-year filtering) from **1,698** (any USD `P2142`, mixing 996 unqualified, 581 US-only, 39 UK-only, etc.) to **731** strictly worldwide records, and filtering by earliest release year (`2000–2025`) yielded **710** films. *Commercial/wiki box-office sites* (IMDb, Box Office Mojo, The Numbers): broader coverage, **but** Terms of Use restrict redistribution/scraping without written permission — excluded under Course Rule §3. *World Bank `FP.CPI.TOTL`*: open `CC BY 4.0`, official API; **con:** lags for the most recent year (2025 is currently `null` as of `lastupdated: 2026-12-16`). |
| **How** | Direct HTTP retrieval via `curl` on 2026-12-31 with a descriptive `User-Agent` header complying with Wikimedia policy; SPARQL query stored verbatim in [`1-raw-data/films_query.sparql`](../1-raw-data/films_query.sparql). |
| **Method & known limits** | Crowd-maintained structured statements (`P2130`, `P2142`) reflect secondary reported estimates and may carry multiple competing values or omit films whose box office lacks a `worldwide` (`Q13780930`) qualifier. `FP.CPI.TOTL` reflects annual US consumer prices (IMF IFS, base `2010 = 100`), not cinema-ticket inflation specifically. |

---

## 3 · Sources, licences, and Terms of Use (verified 2026-12-31)

### Source 1 · Wikidata (Structured Film Data)

- **Published by:** Wikimedia Foundation / Wikidata contributors (passive crowd-sourced structured knowledge base).
- **Data access endpoint:** `https://query.wikidata.org/sparql` (query file: [`1-raw-data/films_query.sparql`](../1-raw-data/films_query.sparql))
- **Item class / properties used:** `wd:Q11424` (film), `wdt:P577` (publication date), `p:P2130` (cost/budget), `p:P2142` (box office), `pq:P3005 wd:Q13780930` (valid in place: worldwide), `wd:Q4917` (United States dollar), `wdt:P136` (genre), `wdt:P155` (follows), `p:P2047` normalized via `psn:P2047` (duration in seconds), `wdt:P495` (country of origin), `wdt:P31` (instance of). *(Note: `wd:Q24869` "feature film" was tested on 2026-12-31 and returned **0** matching items with USD budget and worldwide USD box office, so `wd:Q11424` is queried alongside `durationSeconds` and `instanceTypes` for explicit feature-film screening in Phase 2.)*
- **Licence:** **CC0 1.0 Universal** (Public Domain Dedication) for structured data in Wikidata main namespaces.
  - Wikidata Licensing page (checked HTTP 200): <https://www.wikidata.org/wiki/Wikidata:Licensing>
  - Creative Commons CC0 1.0 Deed (checked HTTP 200): <https://creativecommons.org/publicdomain/zero/1.0/>
- **Terms of Use:** Wikimedia Foundation Terms of Use (checked HTTP 200): <https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use>
  - What they allow: free copying, modification, redistribution, visualization, and publication of main-namespace structured data without permission or mandatory attribution (attribution is still provided for transparency).
  - *Note on namespace distinction:* Prose text on Wikipedia and non-structured wiki namespaces is `CC BY-SA 4.0`; this project retrieves **only** Wikidata structured statements (`CC0 1.0`).
  - *Technical policy:* Automated queries must send a descriptive `User-Agent` header.
- **Written permission needed:** Not needed.

### Source 2 · World Bank Open Data — US Consumer Price Index (`FP.CPI.TOTL`)

- **Published by:** The World Bank (*World Development Indicators*, source ID `2`), compiling underlying data from the **International Financial Statistics (IFS) database, International Monetary Fund (IMF)**.
- **Indicator:** `FP.CPI.TOTL` — *Consumer price index (2010 = 100)*, United States (`USA` / `US`).
- **Source note (from API metadata):** *"Index of the prices of consumption goods and services, as compared to a certain reference period (2010=100)."*
- **Data page:** <https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=US> *(note: returned HTTP 403 to automated `curl` requests on 2026-12-31; confirm in a regular browser prior to PDF upload if desired)*.
- **API endpoints (checked HTTP 200 on 2026-12-31):**
  - Data: `https://api.worldbank.org/v2/country/USA/indicator/FP.CPI.TOTL?format=json&per_page=100`
  - Metadata: `https://api.worldbank.org/v2/indicator/FP.CPI.TOTL?format=json`
- **API `lastupdated` date:** `2026-12-16`
- **Licence:** **Creative Commons Attribution 4.0 International (CC BY 4.0)**, with the World Bank's mandatory dispute-resolution and attribution clauses for Datasets.
  - Creative Commons CC BY 4.0 Deed (checked HTTP 200): <https://creativecommons.org/licenses/by/4.0/>
- **Terms of Use:**
  - World Bank Terms of Use for Datasets (checked HTTP 200): <https://www.worldbank.org/ext/en/legal/terms-conditions/datasets> *(note: the legacy URL `https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets` redirects with HTTP 301/302 to `https://www.worldbank.org/ext/en/legal/terms-conditions`, which links to `/datasets`)*
  - What they allow: free extraction, downloading, copying, redistribution, adaptation, and visualization (including via API), provided appropriate attribution is given and any sub-licensees receive the same acknowledgment requirement (or Terms of Use URL).
  - Required attribution string: *The World Bank: Consumer price index (2010 = 100) (FP.CPI.TOTL), World Development Indicators: International Financial Statistics database, International Monetary Fund (IMF).*
- **Written permission needed:** Not needed.

### Confirmed Licence Compatibility (Section 9)

Both sources permit derivative works (charts, analytical tables, reports) and redistribution: Wikidata structured data is **CC0 1.0** (no restrictions) and World Bank Open Data (`FP.CPI.TOTL`) is **CC BY 4.0** (requires attribution and Terms acknowledgment, allows derivatives, and imposes no ShareAlike restriction). Licensing this project work under **Creative Commons Attribution 4.0 International (CC BY 4.0)** (<https://creativecommons.org/licenses/by/4.0/>) with full attribution to both sources and the World Bank Terms of Use for Datasets URL is fully compatible with both datasets.

---

## 4 · Five verification questions (Module 4)

| Question | Wikidata (`films_raw.csv`) | World Bank (`us_cpi.csv`) |
|---|---|---|
| **Who?** | Volunteer editors and bots contributing to Wikidata (hosted by Wikimedia Foundation). | World Bank Development Data Group, republishing IMF International Financial Statistics. |
| **Why?** | To maintain a free, multilingual, machine-readable knowledge graph of factual claims. | To provide harmonized macroeconomic indicators for international development comparison. |
| **Why now?** | Live snapshot retrieved on **2026-12-31**; Wikidata updates continuously as editors add or refine statements. | Dataset last updated **2026-12-16** by the World Bank; snapshot retrieved on **2026-12-31**. |
| **When?** | Films whose **earliest** recorded publication date (`P577`) falls in **2000–2025** (`n = 710`). Older pre-2000 films re-released in 2000–2025 are excluded. Coverage thins sharply after 2022 (2023: 13; 2024: 7; 2025: 4). | Annual series covering **1960–2025** (66 rows). **2025 is currently `null` (missing)**; 2000–2024 are all populated. |
| **How?** | Structured statements with optional qualifiers (`pq:P3005`) and ranks. Deprecated statements excluded; competing Normal/Preferred values preserved pipe-separated (`\|`). Labels use English (`en`) with fallback to Wikidata multilingual (`mul`). | Annual index (`2010 = 100`) retrieved via World Bank API v2 JSON and losslessly converted to CSV (`us_cpi_raw.json` kept unchanged alongside `us_cpi.csv`). |

---

## 5 · Reproducible retrieval commands & raw file verification

### Commands executed on 2026-12-31

```bash
# 1. Wikidata SPARQL query -> 1-raw-data/films_raw.csv
curl -sS \
  -H "User-Agent: DataVizBicoccaProject/1.0 (academic-dataviz-project)" \
  -H "Accept: text/csv" \
  --get --data-urlencode "query@1-raw-data/films_query.sparql" \
  -o 1-raw-data/films_raw.csv \
  "https://query.wikidata.org/sparql"

# 2. World Bank API v2 JSON -> 1-raw-data/us_cpi_raw.json
curl -sS \
  -o 1-raw-data/us_cpi_raw.json \
  "https://api.worldbank.org/v2/country/USA/indicator/FP.CPI.TOTL?format=json&per_page=100"
```

*Note:* The initial Wikidata test used `FILTER(LANG(?label) = "en")` only, which left 229/710 film titles and 87/190 prequel labels blank because Wikidata stores many proper-noun titles under the `mul` (multilingual) language tag. Adding an `en` → `mul` `COALESCE` fallback in `1-raw-data/films_query.sparql` reduced missing `filmLabel` values to **0/710** and aligned `followsLabels` exactly with `followsUris` (190 populated, 520 empty).

### Raw file inventory & checksums

| File | Size (bytes) | Rows | SHA-256 |
|---|---:|---:|---|
| `1-raw-data/films_raw.csv` | 149,948 | 710 | `368824dc2c773d85adb51b4009a01ab3a4ab28a6e48137e2c2a9e7a158ec179c` |
| `1-raw-data/us_cpi_raw.json` | 14,977 | 66 records | `3393b0ff27f3dd7cf6311f21684949fbc12a4f08a70af901add9c9bc41d1fb18` |
| `1-raw-data/us_cpi.csv` | 7,013 | 66 | `a18950e6cbfdf50503cccc98539749e102d42cdd4e6cfbb27226a811ef34872c` |

### Raw quality preview (issues logged for Phase 2 — NOT cleaned yet)

- **`films_raw.csv` (710 unique film URIs, 12 columns):**
  - 0 missing values in `film`, `filmLabel`, `firstReleaseDate`, `releaseDateCount`, `budgetUsdValues`, `boxOfficeWorldwideUsdValues`, `genres`, `countries`, `instanceTypes`.
  - `followsUris` and `followsLabels`: 520/710 empty (73.2%) — i.e., **190 films (26.8%)** have a `wdt:P155` predecessor link.
  - `durationSeconds`: 3/710 empty (0.4%).
  - Pipe-separated (`|`) multi-valued rows: `budgetUsdValues` (4), `boxOfficeWorldwideUsdValues` (2), `genres` (658), `followsUris` (8), `durationSeconds` (39), `countries` (245), `instanceTypes` (16).
  - Non-positive budgets/box offices: 0. Budgets < $10,000: 0.
  - Short runtime (< 40 min / 2,400 s): 1 (`The Lego Movie: 4D - A New Adventure`, 12.0 min, also tagged `animated short film`).
  - Release-year skew: 21–42 films/year during 2000–2019, dipping to 10 in 2020, 24 in 2021, 35 in 2022, then 13 (2023), 7 (2024), and 4 (2025).
- **`us_cpi.csv` (66 rows, 1960–2025, 11 columns):**
  - `cpi_value`: 1/66 missing (**year `2025`** is `null` in the World Bank API as of `2026-12-16`).
  - `unit` and `obs_status`: 66/66 empty (API returns blank strings for these metadata fields on `FP.CPI.TOTL`).
  - Sample CPI values (`2010 = 100`): `2000 = 78.9707`, `2010 = 100`, `2020 = 118.6905`, `2024 = 143.8573`, `2025 = MISSING`.

### Early substantive limits to carry forward

1. **Selection & survivorship bias:** Wikidata films with *both* USD budgets and strictly `worldwide`-qualified USD box offices skew heavily toward well-documented, higher-budget English-language releases (and under-represent indie, regional, and post-2022 releases).
2. **Gross vs. net profit:** `P2130` generally reflects reported production budgets (excluding marketing/P&A), and `P2142` reports theatrical gross receipts (before exhibitor splits, taxes, and without home-video/streaming revenues). A return multiple (`box office ÷ budget`) is therefore **not** net profit or ROI.
3. **`wdt:P155` proxy limitation:** Absence of a `wdt:P155` link does not guarantee a film is an original IP (remakes, reboots, spin-offs, or unlinked sequels may lack `P155`).
4. **Inflation index:** US CPI (`FP.CPI.TOTL`) measures general US consumer prices, not global inflation or average movie-ticket prices, and omits **2025** in this World Bank release.

---

## 6 · End-to-end processing pipeline & repository structure

1. **Clean (`2-transformations/clean.py`):** Reads untouched `1-raw-data/films_raw.csv` (710 rows), parses integer `year` and `film_qid`, resolves 4 multi-value budgets and 2 multi-value box offices using neutral median/midpoint (preserving raw pipe-separated strings and min/max columns), writes pre-removal snapshot `films_v2_parsed.csv` (710 rows), excludes 1 non-feature 12-min short film (`The Lego Movie: 4D - A New Adventure`, `Q27536498`), flags outliers/low-budget/missing-duration records without deleting true values, verifies 0 duplicates, and writes `2-transformations/films_clean.csv` (**709 rows**). Documented in `2-transformations/cleaning-log.md` and `exercises/ex04-cleaning-report.md`.
2. **Merge (`2-transformations/merge.py`):** Many-to-one left join of `films_clean.csv` (709 rows) with `1-raw-data/us_cpi.csv` (66 rows, `FP.CPI.TOTL`, `2010 = 100`, updated `2026-12-16`) on integer `year` → `2-transformations/films_merged.csv` (**709 rows**, **705 matched** 2000–2024, **4 unmatched** in `2025` kept as `NaN` with no imputation). Converts nominal USD to constant **2024 USD** (`base CPI = 143.857336`). Documented in `exercises/ex06-merge-log.md`.
3. **Analyze (`3-chart-data/analysis.py`):** Computes scalar headline statistics, Spearman/Pearson correlations, sensitivity checks (excluding `<$100k` budgets and extreme outliers), Mann-Whitney `U` test, budget tiers, multi-label genres (`≥ 30` films), yearly nominal & 2024-USD series, and `wdt:P155` follow-up comparisons → `q1.csv`, `q2.csv`, `q3.csv`, `q4.csv`, `q_summary.csv`.
4. **Visualize (`3-chart-data/charts_matplotlib.py`, `charts_plotly.py`, `charts_tests.py`):** Generates 6 publication-ready charts across **two tools** (`matplotlib 3.11.0`: `q1_scatter.png`, `q3_budget_2024.png`, `q3_returns.png`; `Plotly 6.7.0` + `kaleido`: `q1_tiers.png`, `q2_genres.png`, `q4_sequels.png`) plus 1 SVG wireframe sketch and 3 dropped test charts in `3-chart-data/tests/`. Audited in `exercises/ex07-tool-tests.md` and `exercises/ex11-accessibility.md` (`check_accessibility.py`).
5. **Present (`project-work.html` → `project-work.pdf`):** Follows the official `template-project-work-2026-27.pptx` exact sections and order (`Cover` → `1`–`9` → `A · Generative AI Usage`).

### One number followed back (Module 1 reproducibility test)

- **Claim in PDF (Section 6 / Q1):** *Get Out (2017)* achieved a **56.83×** theatrical return multiple on a **$5.76M** constant-2024-USD budget.
- `1-raw-data/films_raw.csv` (`Q25136235`): `firstReleaseDate = 2017-01-24T00:00:00Z`, `budgetUsdValues = 4500000`, `boxOfficeWorldwideUsdValues = 255745157`.
- `2-transformations/films_clean.csv`: `year = 2017`, `return_ratio = 255745157 / 4500000 = 56.832257`, `flag_extreme_high_return_gt_50x = True`.
- `1-raw-data/us_cpi.csv`: `year = 2017`, `cpi_value = 112.411557302307`; `year = 2024`, `cpi_value = 143.857336014607`.
- `2-transformations/films_merged.csv`: `budget_adj_2024_usd = 4500000 × (143.857336014607 / 112.411557302307) = 5,758,820.78` (**$5.76M**).
- `3-chart-data/q1.csv` → `3-chart-data/q1_scatter.png` (labelled ochre diamond outlier) → PDF Section 6.

### Repository map

| Path | Contents |
|---|---|
| `README.md` | Project overview, navigation map, licences, and quick reproduction commands |
| `project-work.pdf` / `project-work.html` | Final presentation matching the official 2026/27 template (Cover → 1–9 → Appendix A) |
| `1-raw-data/` | Unchanged raw retrieved files and SPARQL query (`films_query.sparql`, `films_raw.csv`, `us_cpi_raw.json`, `us_cpi.csv`) |
| `2-transformations/` | `clean.py`, `films_v2_parsed.csv`, `films_clean.csv`, `cleaning-log.md`, `merge.py`, `films_merged.csv` |
| `3-chart-data/` | `analysis.py`, `q1.csv`–`q4.csv`, `q_summary.csv`, `charts_matplotlib.py`, `charts_plotly.py`, `charts_tests.py`, `check_accessibility.py`, 6 kept PNGs, `tests/`, `notes.md` |
| `4-method/` | Methodology log (`method.md`) |
| `exercises/` | Mandatory (`ex01`, `ex04`, `ex07`, `ex11`) and optional (`ex06`, `ex08`, `ex10`) evidence files |
| `ai-conversations/` | Full exported AI conversation logs linked from Appendix A |
