# Exercise 8 · How My Research Questions Changed

> **Course:** Data Visualization 2026/27 · Università di Milano-Bicocca  
> **Exercise status:** Optional (Evidence file for Section 8 of the final project PDF)  
> **Date:** `2026-12-31`

**Starting question before data exploration and charts:** *Do bigger film budgets earn higher box office returns?*

---

## Table of changes

| Analysis / Chart made | What I saw | Question before | Question after | What I did next |
|---|---|---|---|---|
| **1. Wikidata raw query test** (`P2142` box office) | Without `pq:P3005 wd:Q13780930`, 1,698 films mixed worldwide, US-only (581), UK-only (39), and unqualified figures — an apples-to-oranges trap. | Do bigger film budgets earn higher box office returns? | Among films with strictly *worldwide* USD box office, do bigger budgets pay off better? | Restricted SPARQL query to `pq:P3005 wd:Q13780930` (yielding 710 films, 709 after excluding 1 short film). |
| **2. Cleaning audit & CPI inspection** (`clean.py` + `merge.py`) | Nominal dollars from 2000 are worth ~1.82× less than 2024 dollars (`CPI 78.97 → 143.86`), and World Bank CPI lacks 2025. One 12-min short film carried suspicious `$80M / $472M` values. | Do bigger nominal budgets yield higher returns? | How do *inflation-adjusted* (constant 2024 USD) production budgets relate to worldwide box office and return multiples across 2000–2024? | Added World Bank `FP.CPI.TOTL` merge (`ex06`), excluded the short film (`ex04`), and kept 2025 visible as missing CPI rather than imputing. |
| **3. Q1 scatter & budget-tier breakdown** (`analysis.py` + log-log scatter) | Total box office rises strongly with budget (`ρ = 0.82`), yet return multiple (`box office ÷ budget`) is flat (`ρ = 0.03`, `p = 0.40`). However, tiers show low-budget films (`<$15M`) have huge upside skew (mean `9.57×`, median `2.52×`), while `>$120M` films hit `≥2×` **79.4%** of the time! | Do bigger budgets earn higher *return multiples*? | Why do bigger budgets produce much higher *total gross* and hit rates (`≥2×`) without raising the *median return multiple* — and which budget tiers drive the extreme skew? | Kept **Q1** centered on *both* total box office returns and return multiples, and added a companion budget-tier chart (`q1_tiers.png`) to reveal risk vs. skew. |
| **4. Q3 yearly trend check** (nominal vs. 2024 USD) | Low-sample years (`2020`: 10, `2023`: 13, `2024`: 7, `2025`: 4) create dramatic spikes/dips, and `2004`'s mean return (`13.98×`) explodes due to *Super Size Me* (`317.63×`) while the median stays `3.50×`. | Are film budgets and returns growing steadily over time? | How have *median* constant-USD budgets, grosses, and returns shifted across decades (2000–2009 vs. 2010–2019 vs. 2020–2024), marking small-sample years and the 2025 CPI gap? | Replaced nominal-only trends with median constant-2024-USD series, hollow markers for `n < 15`, and explicit break/note for missing 2025 CPI. |
| **5. Q4 mean vs. median comparison** (`wdt:P155` follow-ups vs. other films) | Follow-ups (`n = 190`) beat other films on *median* return (**3.96× vs. 2.84×**, `p = 5.55e-6`) and `≥2×` rate (**83.7% vs. 65.7%**), yet have a *lower mean* (**4.55× vs. 4.90×**) because indie breakouts skew the "other" group! | Do sequels earn better returns than other films? | **Final Q1–Q4 set** (see `4-method/method.md`): comparing median *and* mean budgets, grosses, and return multiples across budget size (Q1), genres (Q2), time (Q3), and `wdt:P155` follow-ups (Q4). | Annotated both median and mean (and sample sizes) in Q4 and Section 5/7 so readers see why the average reverses the median. |

---

## Reflection

The check that changed my framing the most was **Step 3 (Q1 scatter + budget tiers)**, paired with **Step 5 (Q4 mean vs. median)**. Asking simply *"do bigger budgets pay off?"* hid two completely different answers: bigger budgets reliably generate bigger **total box office** (`ρ = 0.82`) and higher **hit rates** (`79.4%` reach ≥ 2× above `$120M`), while **return efficiency per dollar** stays flat (`ρ = 0.03`). Similarly, in Q4, a careless mean-only comparison would falsely conclude that non-sequels outperform sequels (`4.90×` vs. `4.55×`), whereas the median (`2.84×` vs. `3.96×`) shows the opposite. Separating *total scale*, *typical efficiency (median)*, and *skewed hit risk (mean & `≥2×` share)* gave the final project a far more honest story.

---

## Use of AI

Antigravity proposed alternative framing checks during analysis (`Encouraged` level, Analyze phase, `2026-12-31`). The final wording of Q1–Q4 and the decision to retain both scale and efficiency metrics are documented in `4-method/method.md`, **Appendix A**, and `ai-conversations/`.
