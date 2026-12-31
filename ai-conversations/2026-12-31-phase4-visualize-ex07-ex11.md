# Phase 4 Conversation Export — Visualizations & Exercises 7 & 11

- **Date:** `2026-12-31`
- **Phase:** `Visualize`
- **Tool & Model:** Antigravity (Gemini)
- **Local Session ID:** `a7f6cbad-4ae6-4578-8821-1f3c60131db2`
- **Privacy:** All charting ran 100% locally in Python (`matplotlib 3.11.0`, `Plotly 6.7.0` + `kaleido`). No data was uploaded to cloud charting platforms.

---

## Actions, Iterations & Visual QA Fixes

1. **Initial scripts written:**
   - `3-chart-data/charts_matplotlib.py` → `q1_scatter.png`, `q3_budget_2024.png`, `q3_returns.png`.
   - `3-chart-data/charts_plotly.py` → `q1_tiers.png`, `q2_genres.png`, `q4_sequels.png`.
   - `3-chart-data/charts_tests.py` → `tests/01-layout-sketch.svg` + 3 dropped anti-pattern tests (`02-test-q1-linear-scatter.png`, `03-test-q2-pie-chart.png`, `04-test-q3-dual-axis.png`).
   - `3-chart-data/check_accessibility.py` → exact WCAG 2.x relative luminance contrast ratios + Machado et al. (2009) full-severity Protanopia, Deuteranopia, and Tritanopia simulations.
2. **Defects caught and fixed during automated WCAG + visual inspection:**
   - **Ochre contrast failure for small text:** Initial `#A66E10` tested at **4.32:1** on white (passes `3:1` graphical marks, *fails* `4.5:1` annotation text). Darkened to **`#8A5A08`** → **5.92:1** (PASS for both text and graphics across normal vision and all 3 CVD simulations: `5.23:1` to `7.33:1`).
   - **Legend & line-label collisions:** Moved legends cleanly above axes frame on `q3_budget_2024.png` and `q3_returns.png` (unblocking `2015 peak: $146M` and `2011 peak: 4.35×`), added opaque white `bbox` pills behind decade-median labels and `2× multiple`, widened `q3_budget_2024` right margin for the `2025: no CPI data yet` strip, and set `layer="below"` on the `3.20×` vertical line in `q2_genres.png`.
   - **Scatter outlier overlap (`q1_scatter.png`):** Re-iterated offsets twice (*My Big Fat Greek Wedding* and *Get Out* labels first collided with each other, then *Get Out* grazed blue cluster dots) until all 5 outlier callouts sat in unobstructed whitespace.
3. **Exercises completed:**
   - `exercises/ex07-tool-tests.md` (Mandatory — 10 tests, 2 tools, 6 kept, 3 dropped, 1 SVG sketch).
   - `exercises/ex11-accessibility.md` (Mandatory — full WCAG table, CVD simulation matrix, short + long alt texts for all 6 charts, list of fixes made).

---

## Verification & Outcome

- **Learning Agreement level:** `Allowed` (chart code & alt-text drafts); `Encouraged` (chart critique).
- **Verification:** Visual inspection of every generated PNG (and all 3 dropped tests), automated WCAG/CVD script re-run after darkening ochre, and number cross-check against `q1.csv`–`q4.csv` and `q_summary.csv`.
- **Outcome:** **Modified** (two visual/contrast polish passes after catching `#A66E10` text contrast `< 4.5:1` and label overlaps) and **accepted**.
