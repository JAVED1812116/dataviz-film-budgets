# Cleaning Log — Film Budgets vs. Box Office Returns (2000–2025)

Original raw files in [`1-raw-data/`](../1-raw-data/) are **never edited**:
- `1-raw-data/films_raw.csv` (v1, 710 rows, 12 columns)
- `1-raw-data/us_cpi.csv` (66 rows, 1960–2025; read-only verification only — `2025` is missing/`NaN` as of World Bank update `2026-12-16`)

Reproducible script: [`2-transformations/clean.py`](clean.py) (`python3 2-transformations/clean.py` from repo root).

| Step | Task (Module 5 checklist) | What changed | Rows / cells affected | File version (before → after) |
|---|---|---|---|---|
| 1 | Type, format & conventions | Parsed ISO 8601 `firstReleaseDate` into integer `year` (2000–2025) and extracted `film_qid` from URI; kept original columns | 710 rows (+2 columns) | `films_raw.csv` (v1) → `films_v2_parsed.csv` (v2) |
| 2 | Spelling / whitespace check | Verified no leading, trailing, or double spaces in `filmLabel`, `genres`, `countries`, `instanceTypes` | 0 cells changed | v1 → v2 |
| 3 | Multiple values (numeric & duration) | Kept raw pipe-separated strings and resolved competing values with neutral median/midpoint alongside min/max columns (`budget_usd`, `box_office_usd`, `duration_min_minutes`, `duration_max_minutes`); missing durations left as empty/`NA` | 4 budget rows, 2 box office rows, 39 multi-cut durations, 3 missing durations | v1 → v2 |
| 4 | Derived fields (1 row/film preserved) | Added `follows_another_film` (0/1), `genre_count`, `country_count`, `return_ratio = box_office_usd / budget_usd`; kept `genres` pipe-separated here (exploded in Phase 3 for Q2) | 710 rows (+4 columns) | v1 → v2 |
| 5 | Scope fit (irreversible row removal) | Excluded non-feature short film `The Lego Movie: 4D - A New Adventure` (`Q27536498`, 2016, 12.0 min, `animated short film`, likely misattributed $80M / $472M figures). Snapshot v2 kept intact | 1 row removed (710 → 709) | `films_v2_parsed.csv` (v2) → `films_clean.csv` (v3) |
| 6 | Outlier & anomaly flags (no deletion) | Added boolean audit flags: `flag_low_budget_under_100k` (3), `flag_extreme_high_return_gt_50x` (3), `flag_extreme_low_return_lt_0_05x` (3), `flag_missing_duration` (3) | 709 rows (+4 flag columns; 0 rows deleted) | v2 → v3 |
| 7 | Spelling, disambiguation & duplicates (last) | Confirmed 177 genres = 177 lowercase unique, 40 countries = 40 lowercase unique, 0 exact duplicate rows, 0 duplicate QIDs, 0 title+year collisions | 0 rows removed | v3 (verified) |

## Verification snapshot (v1 raw max vs. v3 clean)

- Rows: **710 → 709** (`1` short film excluded)
- Total reported budgets: **$57,867,491,704 → $57,747,491,704** (exact −$120,000,000: −$80M short film and −$40M from resolving 4 multi-value budgets from max to midpoint)
- Total reported box office: **$219,494,179,922 → $219,021,493,558** (exact −$472,686,364: −$472M short film and −$686,364 from resolving 2 multi-value box offices from max to midpoint)
- Median budget: **$60,000,000 → $60,000,000**
- Median worldwide box office: **$195,903,462 → $195,702,963**
- Median return multiple: **3.20× → 3.20×** (range in v3: **0.0056× to 317.63×**)
- Films with `wdt:P155` predecessor link: **190 of 709 (26.8%)**

Full plan, diagnostics, and limitations: [`exercises/ex04-cleaning-report.md`](../exercises/ex04-cleaning-report.md).
