# Exercise 7 · Log of Tests with Tools and Libraries

> **Course:** Data Visualization 2026/27 · Università di Milano-Bicocca  
> **Exercise status:** Mandatory (Evidence file for Section 8 of the final project PDF)  
> **Date:** `2026-12-31`

**Project work:** *Bigger Budgets Bring Bigger Grosses — Not Better Returns Per Dollar (2000–2025)*  
**Data:** Wikidata (`CC0 1.0`, 709 cleaned feature films) and World Bank US CPI `FP.CPI.TOTL` (`CC BY 4.0`, 705 matched films 2000–2024).

## Before choosing visualization tools (data privacy & export check)

All visualization tools used in this project run **100% locally in Python** — no dataset was uploaded to any third-party cloud charting website (such as Datawrapper, Flourish, or Tableau Public). Both `matplotlib` (PSF-based open-source licence) and `Plotly` + `kaleido` (MIT licence) export lossless high-resolution PNG images locally with full reproducibility from code.

## Where the files are

- Kept communication charts: [`3-chart-data/`](../3-chart-data/) (`charts_matplotlib.py`, `charts_plotly.py`)
- Design sketch and dropped tests: [`3-chart-data/tests/`](../3-chart-data/tests/) (`charts_tests.py`)

## Complete test log

| Date | Tool / library (version) | What I tried (chart and data) | Result (file) | Kept or dropped, and why |
|---|---|---|---|---|
| `2026-12-31` | SVG wireframe (`charts_tests.py`) | Layout sketch of all 6 planned panels, encoding rules, and consistent palette (`#1E5AA8`, `#8A5A08`, `#5F6C7B`) | `3-chart-data/tests/01-layout-sketch.svg` | **Kept** — blueprint guiding tool choices and visual consistency across all charts |
| `2026-12-31` | Python, `matplotlib 3.11.0` | Q1 scatter on **linear** axes (2024-USD budget vs. return ratio) | `3-chart-data/tests/02-test-q1-linear-scatter.png` | **Dropped** — extreme skew (*Super Size Me* `318×` and `$400M+` budgets) crushes almost all films against the origin |
| `2026-12-31` | Python, `Plotly 6.7.0` + `kaleido` | Q2 **pie chart** of film counts across 18 genres (`≥ 30` films) | `3-chart-data/tests/03-test-q2-pie-chart.png` | **Dropped** — violates Module 8.02 pie rules: too many slices (18) and multi-label genres (`657/709` overlap) do not sum to 100% |
| `2026-12-31` | Python, `matplotlib 3.11.0` | Q3 **dual y-axis** line chart (2024-USD budget + return ratio overlaid) | `3-chart-data/tests/04-test-q3-dual-axis.png` | **Dropped** — violates Module 8.01 honest-axes rules: two units with separate scales can suggest spurious correlation; replaced by two aligned single-axis charts |
| `2026-12-31` | Python, `matplotlib 3.11.0` | **Q1 scatter on log–log axes** (`n = 705`, 2024 USD) with `1×`/`2×` lines and diamond markers for extreme outliers | `3-chart-data/q1_scatter.png` | **Kept** — clearly reveals both wide variance and zero trend (`ρ = 0.03`), while separating outlier shapes |
| `2026-12-31` | Python, `Plotly 6.7.0` + `kaleido` | **Q1 budget tiers** (2 side-by-side zero-based bar panels: median vs. mean return; share `≥ 2×`) | `3-chart-data/q1_tiers.png` | **Kept** — shows how low-budget skew lifts the mean (`9.57×`) while `$120M+` films clear `2×` most often (`79.4%`) |
| `2026-12-31` | Python, `Plotly 6.7.0` + `kaleido` | **Q2 horizontal bar chart** of 18 genres (`≥ 30` films), sorted by median return with `3.20×` ref line | `3-chart-data/q2_genres.png` | **Kept** — long genre labels and `(n=...)` counts are effortlessly readable; zero baseline respected |
| `2026-12-31` | Python, `matplotlib 3.11.0` | **Q3 constant-2024-USD median budget line** (`2000–2024`, zero baseline, hollow `n < 15`, shaded missing `2025` CPI strip) | `3-chart-data/q3_budget_2024.png` | **Kept** — honestly marks both small-sample uncertainty and the missing World Bank 2025 CPI value |
| `2026-12-31` | Python, `matplotlib 3.11.0` | **Q3 median return line** (`2000–2025`, zero baseline, hollow `n < 15`, decade medians) | `3-chart-data/q3_returns.png` | **Kept** — includes 2025 safely because return ratios are scale-invariant; cleanly shows 2010s peak and 2020 dip |
| `2026-12-31` | Python, `Plotly 6.7.0` + `kaleido` | **Q4 follow-ups vs. other films** (2 side-by-side zero-based bar panels: median vs. mean; share `≥ 2×`) | `3-chart-data/q4_sequels.png` | **Kept** — highlights the median lead (`3.96×` vs. `2.84×`) and the mean reversal (`4.55×` vs. `4.90×`) at a glance |

## Summary

- **10 documented tests** across **2 Python visualization libraries** (`matplotlib 3.11.0`, `Plotly 6.7.0` + `kaleido`) plus the initial SVG wireframe sketch.
- **Kept for the final PDF:** 6 charts — **3 made with `matplotlib`** (`q1_scatter`, `q3_budget_2024`, `q3_returns`) and **3 made with `Plotly`** (`q1_tiers`, `q2_genres`, `q4_sequels`), satisfying Course Rule §3 (at least two different visualization tools).
- **Dropped with explicit reasons:** 3 exploratory/anti-pattern tests (`02-test-q1-linear-scatter`, `03-test-q2-pie-chart`, `04-test-q3-dual-axis`).

## Use of AI

Antigravity wrote the plotting scripts (`charts_matplotlib.py`, `charts_plotly.py`, `charts_tests.py`) (`Allowed`, Visualize phase, `2026-12-31`). Every generated chart image is visually inspected and checked against the underlying CSVs in `3-chart-data/`. Recorded in **Appendix A** and `ai-conversations/`.
