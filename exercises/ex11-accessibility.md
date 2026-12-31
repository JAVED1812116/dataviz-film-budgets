# Exercise 11 · Accessibility Check

> **Course:** Data Visualization 2026/27 · Università di Milano-Bicocca  
> **Exercise status:** Mandatory (Evidence file for Section 8 of the final project PDF)  
> **Date:** `2026-12-31`

All **6 final charts** share a unified, colour-blind-safe palette on a pure white (`#FFFFFF`) background. Contrast ratios and colour-blindness simulations were computed mathematically by [`3-chart-data/check_accessibility.py`](../3-chart-data/check_accessibility.py) using the **WCAG 2.x** relative-luminance formula (ratios not rounded up) and **Machado et al. (2009)** full-severity matrices in linear RGB.

---

## 1. Shared WCAG 2.x contrast audit (all 6 charts)

| Chart element pair | Colours | Ratio | WCAG 2.x reference | Result |
|---|---|---:|---|---|
| Titles & direct data value labels on white | `#14213D` on `#FFFFFF` | **15.97:1** | 4.5:1 (normal text) | **PASS** |
| Axis titles, ticks, legends, footers on white | `#3D4C63` on `#FFFFFF` | **8.71:1** | 4.5:1 (normal text) | **PASS** |
| Primary blue (bars, lines, circles) on white | `#1E5AA8` on `#FFFFFF` | **6.81:1** | 3.0:1 (graphics) / 4.5:1 (text) | **PASS** |
| Highlight ochre (after fix — *see §4*) on white | `#8A5A08` on `#FFFFFF` | **5.92:1** | 4.5:1 (text) / 3.0:1 (graphics) | **PASS** |
| Neutral slate grey (bars, ref lines) on white | `#5F6C7B` on `#FFFFFF` | **5.36:1** | 3.0:1 (graphics) / 4.5:1 (text) | **PASS** |
| Primary blue vs. ochre directly touching | `#1E5AA8` on `#8A5A08` | **1.15:1** | 3.0:1 if relying on hue alone | **MITIGATED** *(white marker borders, distinct shapes, direct labels & legend)* |
| Decorative gridlines on white | `#E2E8F0` on `#FFFFFF` | **1.23:1** | Not required (decorative) | Decorative |
| Missing-2025 shaded strip (`q3_budget_2024`) | `#EDF2F7` on `#FFFFFF` | **1.13:1** | Not required (decorative) | Decorative *(labeled directly)* |

---

## 2. Colour-blindness safety (Machado et al., 2009 — full severity)

- **No red vs. green anywhere** in the project. The palette pairs **blue (`#1E5AA8`)** with **deep ochre (`#8A5A08`)** and **slate grey (`#5F6C7B`)**.
- **Colour is never the only encoding:**
  - `q1_scatter`: regular films are **circles**, extreme outliers are **diamonds** with white borders and direct text callouts.
  - `q1_tiers` & `q4_sequels`: grouped bars have consistent **left = median, right = mean** position, direct numerical value labels, and separate zero-based panels.
  - `q2_genres`: sorted horizontal bars with direct value labels and `(n=...)` counts.
  - `q3_budget_2024` & `q3_returns`: years with `< 15` films use **hollow circles** (shape, not colour); `2025` missing CPI uses a labeled vertical gap band.

| Simulation (severity = 1.0) | Blue (`#1E5AA8`) becomes | Ochre (`#8A5A08`) becomes | Grey (`#5F6C7B`) becomes | Ratios on `#FFFFFF` (B / O / G) |
|---|---|---|---|---|
| **Protanopia** (no red cones) | `#3061AB` | `#6B5D00` | `#676C7C` | 6.13:1 / 6.58:1 / 5.23:1 (all PASS) |
| **Deuteranopia** (no green cones) | `#0B55A6` | `#76690C` | `#63697B` | 7.33:1 / 5.53:1 / 5.47:1 (all PASS) |
| **Tritanopia** (no blue cones) | `#006D79` | `#974E4C` | `#586F71` | 6.06:1 / 5.98:1 / 5.35:1 (all PASS) |

In all three simulations, **blue vs. ochre remain distinct hues** (blue/teal vs. olive/dusty-red) and every data mark stays **well above 3:1** on white.

---

## 3. Alternative text (short + long descriptions, printed in PDF)

The **long descriptions** below are also printed visibly beneath each chart in `project-work.pdf` so every reader benefits, not only screen-reader users.

### Chart 1 · `q1_scatter.png` (`matplotlib 3.11.0`, Answers: Q1)
- **Short:** Log–log scatter plot of constant-2024-USD production budget versus box office return multiple for 705 films (2000–2024). Details below.
- **Long:** Scatter plot of 705 feature films released from 2000 to 2024, both axes on logarithmic scales (4 films from 2025 excluded due to missing World Bank CPI). Horizontal axis shows production budget in constant 2024 USD from about $0.08M to $500M+; vertical axis shows worldwide box office divided by budget from 0.01× to 318×, with dashed 1× break-even and dotted 2× reference lines. Return multiples vary widely across every budget level with virtually no correlation (Spearman ρ = 0.03, p = 0.40; log–log Pearson r = −0.002). Three extreme high-return outliers (ochre diamonds) are labeled: *Super Size Me* (2004, $0.11M adj., 318×), *My Big Fat Greek Wedding* (2002, 74×), and *Get Out* (2017, 57×). Two Netflix streaming-first theatrical outliers sit at the bottom: *The Irishman* (2019, 0.006×) and *Marriage Story* (2019, 0.013×).

### Chart 2 · `q1_tiers.png` (`Plotly 6.7.0`, Answers: Q1)
- **Short:** Two-panel bar chart comparing median vs. mean return multiples and ≥2× hit rates across four 2024-USD budget tiers (705 films). Details below.
- **Long:** Two side-by-side bar charts starting at zero for four constant-2024-USD budget tiers (2000–2024, n = 705). Left panel compares median (blue) and mean (ochre) return multiples: Under $15M (n = 101) has median 2.52× vs. mean 9.57× (pulled up by extreme indie hits); $15M–$50M (n = 157) median 3.54× vs. mean 5.01×; $50M–$120M (n = 170) median 2.82× vs. mean 3.57×; Over $120M (n = 277) median 3.33× vs. mean 3.73×. Right panel shows the percentage of films earning at least 2× their budget in gross receipts: 61.4% (Under $15M), 68.2% ($15M–$50M), 63.5% ($50M–$120M), and 79.4% (Over $120M, highlighted in blue).

### Chart 3 · `q2_genres.png` (`Plotly 6.7.0`, Answers: Q2)
- **Short:** Horizontal sorted bar chart of median return multiples for 18 Wikidata film genres with at least 30 films (n = 709). Details below.
- **Long:** Horizontal bar chart starting at zero showing median box office divided by budget for all 18 Wikidata genres containing at least 30 films (2000–2025; 657 of 709 films belong to multiple genres). A vertical dashed ochre line marks the overall median across all 709 films (3.20×). The top three genres (highlighted in blue) are romance film (4.39×, n = 40), mystery film (3.93×, n = 64), and crime thriller film (3.68×, n = 33), followed by horror film (3.59×, n = 84), comedy drama (3.55×, n = 36), and thriller film (3.51×, n = 167). The lowest among the 18 genres are drama film (2.96×, n = 288), family film (2.90×, n = 36), war film (2.84×, n = 31), and dystopian film (2.67×, n = 42).

### Chart 4 · `q3_budget_2024.png` (`matplotlib 3.11.0`, Answers: Q3)
- **Short:** Line chart of annual median production budgets in constant 2024 USD, 2000–2024, with 2025 marked as missing CPI. Details below.
- **Long:** Line chart starting at zero showing annual median production budgets in constant 2024 USD for 705 feature films from 2000 to 2024, with hollow markers flagging years with fewer than 15 films (2020: n = 10; 2023: n = 13; 2024: n = 7) and a shaded vertical strip marking 2025 (n = 4) because World Bank US CPI is not yet published. Budgets fluctuate widely without a steady linear trend: lowest annual median is $37.82M in 2007 (n = 32), highest is $145.58M in 2015 (n = 29). Dashed ochre lines show decade medians: 2000–2009 at $71.89M (n = 282), 2010–2019 at $91.06M (n = 334), and 2020–2024 at $80.39M (n = 89).

### Chart 5 · `q3_returns.png` (`matplotlib 3.11.0`, Answers: Q3)
- **Short:** Line chart of annual median box office return multiples, 2000–2025 (n = 709), with decade medians and low-sample markers. Details below.
- **Long:** Line chart starting at zero showing annual median box office divided by budget from 2000 to 2025 (n = 709 films; 2025 included because ratios are scale-invariant and require no CPI). Hollow markers mark low-sample years (< 15 films): 2020 (n = 10), 2023 (n = 13), 2024 (n = 7), and 2025 (n = 4). A dotted line marks 1× break-even gross. Median returns rose from a 2000–2009 decade median of 2.97× to 3.68× in 2010–2019 (peaking at 4.35× in 2011, n = 25), then dropped sharply to 0.78× in 2020 during pandemic cinema closures, with a 2020–2024 median of 2.38× and 2.45× in 2025 (n = 4). Footnote notes 2004's mean return is 13.98× due to *Super Size Me*.

### Chart 6 · `q4_sequels.png` (`Plotly 6.7.0`, Answers: Q4)
- **Short:** Two-panel bar chart comparing films with a Wikidata `wdt:P155` predecessor link (n = 190) against other films (n = 519). Details below.
- **Long:** Two side-by-side zero-based bar charts comparing films with a Wikidata `follows` (`wdt:P155`) link (n = 190; median 2024-USD budget $173.62M) against other films (n = 519; median 2024-USD budget $61.23M). Left panel shows median (blue) vs. mean (ochre) return multiples: follow-ups have a significantly higher median return of 3.96× versus 2.84× for other films (+39%, Mann–Whitney U = 60,279, p = 5.55 × 10⁻⁶), yet a lower mean return of 4.55× versus 4.90× because breakout indie hits skew the "other" group. Right panel shows that 83.7% of follow-ups earn at least 2× their budget in gross receipts compared with 65.7% of other films.

---

## 4. What I changed after the accessibility & visual audit

1. **Darkened ochre accent (`#A66E10` → `#8A5A08`):** The initial ochre tested at **4.32:1** on white — passing for graphical marks (`3:1`) but *failing* WCAG AA for small annotation text (`4.5:1`). Darkening to `#8A5A08` raised contrast to **5.92:1**, passing for both text and graphics across all charts and simulations.
2. **Moved legends & added white label halos (`q3_budget_2024`, `q3_returns`, `q1_scatter`):** Initial layouts placed legends over the `2015 peak` and `2011 peak` callouts and allowed *My Big Fat Greek Wedding* and *Get Out* annotations to overlap. Legends were moved above the plot frame, white text backgrounds (`bbox`) were added where reference lines crossed text, white borders were applied to scatter markers so overlaps remain separable, and outlier label offsets were adjusted.
3. **Refined layer order (`q2_genres`):** Set `layer="below"` on the dashed `3.20×` median line so numeric bar labels render cleanly on top.
4. **No colour-only cues:** Retained distinct shapes (circles vs. diamonds in Q1; filled vs. hollow points in Q3) and direct text labels across all 6 charts.

---

## Use of AI

Antigravity wrote `check_accessibility.py` and drafted the alternative texts (`Allowed`, Present/Visualize phases, `2026-12-31`). Contrast ratios and CVD hex outputs were computed directly by running the Python script, and every number in the alt texts was verified against `3-chart-data/q1.csv`–`q4.csv` and `q_summary.csv`. Recorded in **Appendix A** and `ai-conversations/`.
