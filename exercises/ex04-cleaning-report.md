# Exercise 4 · Quality Assessment and Cleaning Report

> **Course:** Data Visualization 2026/27 · Università di Milano-Bicocca  
> **Exercise status:** Mandatory (Evidence file for Section 8 of the final project PDF)  
> **Date:** `2026-12-31`

**Primary research question:** Among feature films released from 2000 to 2025 with Wikidata-reported USD production budgets and worldwide box office grosses, how do inflation-adjusted production budgets relate to worldwide box office returns and return multiples (box office ÷ budget)?

**Data inspected (originals untouched in `1-raw-data/`):**
1. `1-raw-data/films_raw.csv` — Wikidata SPARQL snapshot retrieved `2026-12-31` (**710 rows, 12 columns**; `CC0 1.0`).
2. `1-raw-data/us_cpi.csv` — World Bank Open Data US CPI (`FP.CPI.TOTL`, `2010 = 100`, updated `2026-12-16`; **66 rows, 11 columns**, 1960–2025; `CC BY 4.0`).

---

## 1. Cleaning plan (before changing anything)

**What I looked at:** Before editing or filtering any data, I inspected both raw CSV files read-only via Python (`shape`, column types, null counts, unique values, duplicate checks, pipe-delimited multi-value rows, string whitespace/casing, runtime anomalies, low budgets, extreme return ratios, and release-year counts). The table structure is already tidy at the film level (one row per unique Wikidata film URI, one column per variable).

Following the **Module 5 eight-item cleaning checklist** (from structure to duplicates last), I noted the following issues and prioritized them before running any transformation:

| Problem found in raw inspection | Checklist task (Module 5) | Priority |
|---|---|---|
| `firstReleaseDate` stored as full ISO 8601 UTC timestamp string; `film` stored as full HTTP URI | 2. Type and format / 3. Conventions | 1 |
| Pipe-separated competing values in `budgetUsdValues` (4 films) and `boxOfficeWorldwideUsdValues` (2 films) prevent numeric calculation | 5. Multiple values / 2. Type and format | 1 |
| 1 non-feature record (`The Lego Movie: 4D - A New Adventure`, 12.0 min, `animated short film`, likely misattributed $80M / $472M values) violates feature-film scope | 1. Structure & scope fit (irreversible row removal) | 1 |
| `us_cpi.csv` missing `cpi_value` for **2025** (`null` in World Bank API as of `2026-12-16`); `unit` and `obs_status` empty in all 66 rows; 3 films missing `durationSeconds` | 4. NULL values | 2 (document & keep; do not fill with 0) |
| `genres` (658/710 rows), `countries` (245/710 rows), and `durationSeconds` (39/710 rows) contain pipe-separated multiple values | 5. Multiple values | 2 (keep 1 row/film here; explode `genres` in Phase 3 for Q2) |
| 3 films have budgets under $100k (`Super Size Me` $65k, `Upstream Color` $50k, `Coherence` $50k); 3 exceed 50× return; 3 fall below 0.05× return | Outlier check (verify before removing) | 3 (flag, do **not** delete genuine releases) |
| Check leading/trailing/double spaces and casing consistency across `filmLabel`, `genres` (177), and `countries` (40) | 6. Spelling / 7. Disambiguation | 3 |
| Verify no repeated observations by full row, Wikidata QID, or lowercase `title + year` | 8. Duplicates | Last |

---

## 2. Cleaning log (one line for each step)

The original raw files (`1-raw-data/films_raw.csv` and `1-raw-data/us_cpi.csv`) remain completely untouched. An intermediate snapshot (`2-transformations/films_v2_parsed.csv`, 710 rows) is saved **before** step 5 because removing a row is irreversible. All steps are executed reproducibly by [`2-transformations/clean.py`](../2-transformations/clean.py).

| Step | What changed | Rows or cells affected | File version (before → after) |
|---|---|---|---|
| 1 | Parsed `firstReleaseDate` into integer `year` (verified all in 2000–2025) and extracted `film_qid` from URI; kept original columns | 710 rows (+2 columns) | v1 (`films_raw.csv`) → v2 (`films_v2_parsed.csv`) |
| 2 | Verified whitespace trimming on `filmLabel`, `genres`, `countries`, `instanceTypes` | 0 cells modified | v1 → v2 |
| 3 | Resolved pipe-separated numeric fields by keeping originals and adding min, max, and neutral median/midpoint columns (`budget_usd`, `box_office_usd`, `duration_min_minutes`, `duration_max_minutes`); missing durations kept as empty/`NA` | 4 budgets, 2 box offices, 39 multi-cut durations, 3 missing durations | v1 → v2 |
| 4 | Added derived columns `follows_another_film` (0/1), `genre_count`, `country_count`, and `return_ratio = box_office_usd / budget_usd` | 710 rows (+4 columns) | v1 → v2 |
| 5 | Removed non-feature short film `The Lego Movie: 4D - A New Adventure` (`Q27536498`, 2016, 12.0 min, `animated short film`) | 1 row removed (710 → 709) | v2 (`films_v2_parsed.csv`) → v3 (`films_clean.csv`) |
| 6 | Added audit flags (all genuine rows kept): `flag_low_budget_under_100k`, `flag_extreme_high_return_gt_50x`, `flag_extreme_low_return_lt_0_05x`, `flag_missing_duration` | 3 low-budget, 3 high-return, 3 low-return, 3 missing-duration (0 removed) | v2 → v3 |
| 7 | Ran spelling, disambiguation, and duplicate checks **last**: 177/177 genres unique case-insensitively, 40/40 countries unique case-insensitively, 0 exact duplicates, 0 duplicate QIDs, 0 title+year collisions | 0 rows removed | v3 (verified) |

### Detail on resolved multi-value numeric records (Step 3)

| QID | Film | Year | Raw Wikidata values (USD) | Neutral median/midpoint used | Spread (max/min) |
|---|---|---:|---|---|---:|
| `Q23006268` | Venom | 2018 | Budget: `100,000,000 \| 140,000,000` | `$120,000,000` | 1.40× |
| `Q57966215` | The Wandering Earth | 2019 | Budget: `75,000,000 \| 50,000,000` | `$62,500,000` | 1.50× |
| `Q28912376` | The New Mutants | 2020 | Budget: `67,000,000 \| 80,000,000` | `$73,500,000` | 1.19× |
| `Q115053037` | Godzilla Minus One | 2023 | Budget: `13,000,000 \| 15,000,000` | `$14,000,000` | 1.15× |
| `Q17036671` | What We Do in the Shadows | 2014 | Box office: `5,886,859 \| 7,253,160` | `$6,570,009.5` | 1.23× |
| `Q18199330` | Fantastic Beasts and Where to Find Them | 2016 | Box office: `814,037,575 \| 814,044,001` | `$814,040,788` | 1.00001× |

### Detail on flagged records kept for analysis (Step 6)

- **Low budget (< $100,000 — 3 films):** `Super Size Me` (2004, $65k / $20.65M, **317.63×**), `Upstream Color` (2013, $50k / $587k, 11.74×), `Coherence` (2013, $50k / $140k, 2.79×). All three are real independent/documentary feature films, not data-entry typos; they are kept and flagged so Phase 3 can test sensitivity with/without them.
- **Extreme high return (> 50× — 3 films):** `Super Size Me` (317.63×), `My Big Fat Greek Wedding` (2002, $5M / $368.74M, 73.75×), `Get Out` (2017, $4.5M / $255.75M, 56.83×).
- **Extreme low return (< 0.05× — 3 films):** `The Irishman` (2019, $159M / $885,600, **0.0056×**), `Marriage Story` (2019, $18M / $232,737, **0.0129×**), `Down` (2001, $15M / $535,658, **0.0357×**). Notably, *The Irishman* and *Marriage Story* are streaming-first Netflix productions with very limited theatrical releases — their theatrical gross does not capture their streaming value!
- **Missing duration (3 films, kept):** `The Country Bears` (2002), `What We Left Behind` (2019), `The Secret Life of Pets 2` (2019) — all typed `film` in Wikidata with plausible feature-length budgets and box office figures.

---

## 3. Before and after

**Files in repository:**
- Original (unchanged): `1-raw-data/films_raw.csv` (v1), `1-raw-data/us_cpi.csv`
- Pre-removal snapshot: `2-transformations/films_v2_parsed.csv` (v2, 710 rows)
- Final clean file: `2-transformations/films_clean.csv` (v3, 709 rows)
- Script and log: `2-transformations/clean.py`, `2-transformations/cleaning-log.md`

| Metric | Before (v1, raw max values) | After (v3, median-resolved clean) | Change explanation |
|---|---:|---:|---|
| Rows (films) | 710 | 709 | −1 short film (`The Lego Movie: 4D`, 12 min) |
| Exact duplicate rows / QIDs | 0 / 0 | 0 / 0 | Verified unique |
| Total production budgets (USD) | $57,867,491,704 | $57,747,491,704 | Exact −$120,000,000 (−$80M short film, −$40M midpoint resolution on 4 multi-value budgets) |
| Total worldwide box office (USD) | $219,494,179,922 | $219,021,493,558 | Exact −$472,686,364 (−$472M short film, −$686,364 midpoint resolution on 2 box offices) |
| Median budget (USD) | $60,000,000 | $60,000,000 | Unchanged |
| Median worldwide box office (USD) | $195,903,462 | $195,702,963 | Minimal shift (−$200,499) |
| Median return multiple | 3.20× | 3.20× | Unchanged |
| Return multiple range | 0.0056× – 317.63× | 0.0056× – 317.63× | Outliers preserved & flagged |
| Films with `wdt:P155` follow-up link | 190 (26.8%) | 190 (26.8%) | Unchanged |
| Missing US CPI years (2000–2025) | 1 (`2025`) | 1 (`2025`) | Preserved as missing; will exclude 4 films from 2025 CPI adjustment in Phase 3 |

---

## 4. Limits of your data

1. **Crowd-sourced selection bias & completeness:** Wikidata includes only films where volunteer editors added *both* a USD budget and a worldwide-qualified USD box office (`pq:P3005 wd:Q13780930`). This strongly favors major English-language releases (628/709 films list the United States as a country of origin) and severely under-represents small indie, non-USD, and recent films (`2020`: 10, `2023`: 13, `2024`: 7, `2025`: 4).
2. **Gross theatrical revenue ≠ net profit:** Production budget (`P2130`) typically excludes marketing/prints-and-advertising (P&A), and worldwide box office (`P2142`) is gross ticket sales before cinema exhibitor splits, taxes, and without streaming/home-video/licensing revenue. Return ratio (`box office ÷ budget`) is a rough theatrical multiple, **not** profit or ROI.
3. **Streaming-first releases distort low returns:** As seen in *The Irishman* (0.0056×) and *Marriage Story* (0.0129×), films funded by streaming platforms with limited theatrical runs appear as massive theatrical losses even when commercially successful on subscription platforms.
4. **Missing 2025 inflation data & US-centric deflator:** World Bank `FP.CPI.TOTL` (updated `2026-12-16`) has no 2025 value, so the 4 films released in 2025 cannot be inflation-adjusted in Phase 3. US CPI also measures general US consumer prices rather than global inflation or movie-ticket prices.
5. **Multi-value statements & unverified references:** 4 films have conflicting budget estimates (up to 1.50× apart) and 2 have conflicting box office figures (up to 1.23× apart); using the midpoint is neutral but does not independently verify which source estimate is authoritative. I did not manually audit the primary reference behind each of the 709 Wikidata records.
6. **Approximate sequel proxy:** `wdt:P155` (`follows`) misses unlinked sequels, remakes, or spin-offs, and in a few cases (8 multi-linked films) references related works or earlier TV seasons (e.g., *Stargate: The Ark of Truth*).
7. **Multi-genre counting & missing runtimes:** Most films (657/709 in v3) belong to multiple genres, so exploding genres in Phase 3 counts one film across several genres (genres are not mutually exclusive). Three films lack runtime metadata in Wikidata (`The Country Bears`, `What We Left Behind`, `The Secret Life of Pets 2`).
8. **Outliers remain in the dataset:** High-return outliers (`Super Size Me` at 317.63×) skew the *mean* heavily, so Phase 3 will compute both mean and median and emphasize median summaries and log scales.

---

## Use of AI

In Phase 2 (`2026-12-31`), Antigravity drafted `2-transformations/clean.py`, `2-transformations/cleaning-log.md`, and this report based on the read-only raw audit of `1-raw-data/films_raw.csv` and `1-raw-data/us_cpi.csv`. I must execute `python3 2-transformations/clean.py` and verify the reported counts, multi-value resolutions, and flagged films independently prior to submission. Full interaction details will be recorded in **Appendix A · Generative AI Usage** and `ai-conversations/`.
