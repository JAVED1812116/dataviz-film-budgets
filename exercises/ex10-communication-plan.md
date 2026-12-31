# Exercise 10 · Communication Plan

> **Course:** Data Visualization 2026/27 · Università di Milano-Bicocca  
> **Exercise status:** Optional (Evidence file for Section 8 of the final project PDF)  
> **Date:** `2026-12-31`

Project: **Bigger Budgets Bring Bigger Grosses — Not Better Returns Per Dollar (2000–2025)**  
Data: Wikidata (`CC0 1.0`, `n = 709` feature films; `n = 705` CPI-adjusted) and World Bank US CPI `FP.CPI.TOTL` (`CC BY 4.0`).

---

## The six-part communication plan (Module 8)

| Part | Audience 1 (Primary): Data Visualization instructor & film/data analysts | Audience 2 (Secondary): General film readers (e.g., on mobile / social summary) |
|---|---|---|
| **1. Audience** | Familiar with charts, statistics, and open-data verification; needs reproducible figures, honest uncertainty, and licences to evaluate the work in a desktop PDF + GitHub repo. | Interested in movie economics, little time, low statistical jargon; reads casually and can stop reading at any moment. |
| **2. Message** | Bigger inflation-adjusted film budgets strongly increase **total box office gross** (`ρ = 0.82`) and **≥2× hit rate** (`79.4%` above `$120M`), but **do not raise median return per dollar** (`ρ = 0.03`). | Spending more on a movie buys bigger ticket totals and safer odds — not more dollars back per dollar spent. |
| **3. First seconds** | Action-title headlines state each finding directly; single consistent colour-blind-safe palette (Blue `#1E5AA8` for primary highlight/median, Ochre `#8A5A08` for outliers/mean/reference lines, Slate Grey `#5F6C7B` for context). | One headline figure in plain words: *"$120M+ films clear 2× nearly 8 in 10 times, yet their median return multiple matches mid-budget movies."* |
| **4. Order** | (1) **Q1 scatter**: flat efficiency vs. budget (`ρ = 0.03`). (2) **Q1 budget tiers**: risk & skew (`mean 9.57×` vs `median 2.52×` under `$15M`; `79.4% ≥ 2×` over `$120M`). (3) **Q2 genres**: romance/mystery/crime thriller lead. (4) **Q3 constant-USD budgets**: swings, no steady rise, missing 2025 CPI gap. (5) **Q3 returns**: 2010s peak, 2020 dip. (6) **Q4 follow-ups**: `3.96×` vs `2.84×` median, mean inverted by outliers. | Lead immediately with Q1 (scale vs. return) and Q4 (sequels vs. originals), then 2-sentence takeaway on genre and 2020 drop. |
| **5. Deeper layers** | Direct outlier annotations (*Super Size Me* `318×`, *The Irishman* `0.006×`), hollow markers for years `<15` films, grey shaded `2025` CPI gap, source/licence/tool footnotes, printed long alt texts, exact CSVs in `3-chart-data/`, full Python scripts in `2-transformations/`. | Keep nuances intact in short notes (*"box office gross ≠ net profit; excludes marketing and streaming"*), linking to the full PDF and GitHub repository for readers who dig deeper. |
| **6. Form** | Controlled-order static **16:9 PDF presentation** following the course template (Sections Cover → 1–9 → Appendix A), paired with an open public GitHub repository. | Short guided web page or 3-slide visual summary with one chart per card (not built here; noted as a future option). |

---

## Checking my charts against the plan

- **Insight titles (Part 3):** Every chart title states the result rather than just the variable (e.g., *"Bigger inflation-adjusted budgets do not raise return multiples"* instead of *"Budget vs. Return Scatter"*).
- **Honest proportions & dropped tests (Part 4):** Dropped the linear-axis Q1 scatter, the 18-slice genre pie chart, and the dual-y-axis Q3 chart (archived in `3-chart-data/tests/` for Exercise 7) because each distorted perception or violated Module 8 rules.
- **Deeper layers preserved (Part 5):** Low-sample years (`2020`, `2023`, `2024`, `2025`), missing 2025 CPI, mean-vs-median skew (`Super Size Me` `318×`, Netflix limited releases), and `wdt:P155` proxy limits appear visibly on the charts and in the printed long descriptions below them.

---

## Use of AI

Antigravity drafted the layout of this communication plan (`Allowed`, Present phase, `2026-12-31`). The audience definition, key message, chart sequence, and caveats match our verified Phase 3–4 outputs. Recorded in **Appendix A** and `ai-conversations/`.
