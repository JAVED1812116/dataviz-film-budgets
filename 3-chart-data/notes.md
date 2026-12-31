# Chart Data & Visuals Index (`3-chart-data/`)

Every chart in the final project PDF traces directly back to one CSV in this folder, generated reproducibly by [`3-chart-data/analysis.py`](analysis.py) from [`2-transformations/films_merged.csv`](../2-transformations/films_merged.csv) (which comes from untouched raw files in [`1-raw-data/`](../1-raw-data/)).

| File | Description | Backing script / chart |
|---|---|---|
| `q1.csv` | 705 films (2000–2024) with constant-2024-USD budget, box office, return ratio, budget tier, and flags | `analysis.py` → `q1_scatter.png`, `q1_tiers.png` |
| `q2.csv` | 18 genres with ≥ 30 films (multi-label exploded from 709 films), median/mean return, nominal & 2024-USD medians | `analysis.py` → `q2_genres.png` |
| `q3.csv` | Annual summaries 2000–2025 (`n = 709`; 2025 constant-USD columns `NaN` due to missing CPI), `<15` film flags | `analysis.py` → `q3_returns.png`, `q3_budget_2024.png` |
| `q4.csv` | `wdt:P155` follow-ups (`n = 190`) vs. other films (`n = 519`), median/mean returns, `≥2×` rate, 2024-USD medians | `analysis.py` → `q4_sequels.png` |
| `q_summary.csv` | Scalar headline stats, correlation tests (`Spearman`, `Pearson`), sensitivity checks, Mann-Whitney `U` | `analysis.py` → Sections 4, 5, 7 of PDF |
| `tests/` | Exploratory/dropped chart tests and rough design layout archived for **Exercise 7** | `charts_tests.py` |
