# Phase 3 Conversation Export — Merge, Analysis & Exercises 6 & 8

- **Date:** `2026-12-31`
- **Phase:** `Analyze`
- **Tool & Model:** Antigravity (Gemini)
- **Local Session ID:** `a7f6cbad-4ae6-4578-8821-1f3c60131db2`
- **Privacy:** No personal data shared.

---

## User Request

> "sb kch aik saath krkay phir push kro" *(Complete all remaining phases — Phases 3, 4, and 5 — together and push cleanly with no co-author mention.)*

---

## Actions, Outputs & Verified Numbers

1. **Merge (`2-transformations/merge.py` → `2-transformations/films_merged.csv`):**
   - Many-to-one left join on integer `year` between `films_clean.csv` (`709` rows) and `us_cpi.csv` (`66` rows, `FP.CPI.TOTL`, `2010 = 100`, updated `2026-12-16`).
   - Result: **709 rows kept**, **705 matched** (`99.44%`, `2000–2024`), **4 unmatched** (`2025`: *Hi-Five*, *How to Train Your Dragon*, *The Naked Gun*, *The Conjuring: Last Rites*) preserved with `NaN` (no CPI imputation).
   - Constant-2024-USD factor verified (`base CPI = 143.857336`); return-ratio scale-invariance max diff = `7.11 × 10⁻¹⁵`.
   - Documented in `exercises/ex06-merge-log.md` (Optional Exercise 6).
2. **Statistical Analysis (`3-chart-data/analysis.py`):**
   - Exported `q1.csv`, `q2.csv` (18 genres `≥ 30` films, multi-label), `q3.csv` (2000–2025, `2025` constant-USD columns `NaN`), `q4.csv`, `q_summary.csv`, and `3-chart-data/notes.md`.
   - **Q1 (`n = 705`, 2024 USD):** budget vs. box office `Spearman ρ = 0.8189`; budget vs. return ratio `Spearman ρ = 0.0319 (p = 0.3984)`, `log–log Pearson r = −0.0024 (p = 0.9500)`. Sensitivity checks: excl. `<$100k` (`n = 702`, `ρ = 0.0399`); excl. extreme outliers (`n = 699`, `ρ = 0.0416`). Budget tiers show `Under $15M` mean `9.57×` vs. median `2.52×`, and `Over $120M` clears `2×` **79.4%** of the time.
   - **Q2 (`n = 709`):** Romance (`4.39×`), mystery (`3.93×`), crime thriller (`3.68×`) highest median return; dystopian (`2.67×`), war (`2.84×`), family (`2.90×`) lowest.
   - **Q3:** Constant-2024-USD median budget ranges `$37.82M` (2007) to `$145.58M` (2015); decade medians `2000–09: $71.89M`, `2010–19: $91.06M`, `2020–24: $80.39M`. Median return peaks at `4.35×` (2011) and dips to `0.78×` (2020, `n = 10`); `2004` mean is `13.98×` due to *Super Size Me*.
   - **Q4 (`n = 709`):** Follow-ups (`wdt:P155`, `n = 190`) median `3.96×`, mean `4.55×`, `83.7% ≥ 2×`; other films (`n = 519`) median `2.84×`, mean `4.90×`, `65.7% ≥ 2×` (`Mann–Whitney U = 60,279.0`, `p = 5.545 × 10⁻⁶`).
3. **Exercise 8 (`exercises/ex08-how-my-research-questions-changed.md`):** Documented 5 framing pivots driven by raw-data audit, CPI check, Q1 tier split, Q3 low-sample flags, and Q4 mean/median reversal.

---

## Verification & Outcome

- **Learning Agreement level:** `Allowed` (analysis Python code); `Encouraged` (alternative framing/indicators); note on **Restricted** awareness: *every* reported number was computed by running `merge.py` and `analysis.py` locally and spot-checked against raw CSVs — no number was accepted solely from AI prose.
- **Outcome:** **Accepted** after independent Python execution and invariance/sensitivity verification.
