# Exercise 6 · Merge Log

> **Course:** Data Visualization 2026/27 · Università di Milano-Bicocca  
> **Exercise status:** Optional (Evidence file for Section 8 of the final project PDF)  
> **Date:** `2026-12-31`

---

## 1. The datasets and the key

| Dataset | File in repository | Rows | Key & relevant columns | Licence |
|---|---|---:|---|---|
| Feature films (cleaned, Phase 2) | `2-transformations/films_clean.csv` | 709 | `year` (integer, 2000–2025), `budget_usd`, `box_office_usd`, `return_ratio` | CC0 1.0 (Wikidata) |
| US Consumer Price Index (`FP.CPI.TOTL`, `2010 = 100`) | `1-raw-data/us_cpi.csv` | 66 | `year` (integer, 1960–2025; unique key), `cpi_value`, `last_updated` (`2026-12-16`) | CC BY 4.0 (World Bank Open Data) |

- **Join key:** `year` (integer release year vs. annual CPI year).
- **How I merged:** Many-to-one left join (`how="left", validate="many_to_one"`) in [`2-transformations/merge.py`](../2-transformations/merge.py), preserving both input files untouched so no film is lost.
- **Inflation-adjustment formula (base year = latest observed CPI year, `2024`, CPI = `143.857336`):**
  - `cpi_factor_to_2024 = 143.857336 / us_cpi_2010_base`
  - `budget_adj_2024_usd = budget_usd × cpi_factor_to_2024`
  - `box_office_adj_2024_usd = box_office_usd × cpi_factor_to_2024`

---

## 2. The counts after the merge

| Check | Result |
|---|---|
| Films before merge | **709** |
| Rows after left join | **709** (no rows lost or duplicated) |
| Matches with non-null CPI | **705** (`99.44%`, release years `2000–2024`) |
| Rows without a CPI match | **4** (`0.56%`) |
| Unmatched key values | **`2025`** (World Bank `FP.CPI.TOTL` `last_updated: 2026-12-16` contains `null` for 2025) |

### Unmatched films (preserved with `NaN` in constant-USD columns)

| QID | Film | Year | Nominal budget (USD) | Nominal box office (USD) | Return ratio |
|---|---|---:|---:|---:|---:|
| `Q110585119` | Hi-Five | 2025 | $11,000,000 | $14,125,640 | 1.28× |
| `Q118904382` | How to Train Your Dragon | 2025 | $150,000,000 | $371,482,710 | 2.48× |
| `Q125908027` | The Naked Gun | 2025 | $42,000,000 | $102,147,396 | 2.43× |
| `Q114802043` | The Conjuring: Last Rites | 2025 | $55,000,000 | $460,164,908 | 8.37× |

---

## 3. Decision / handling (no artificial imputation)

Unlike a typo in a join key, `2025` is missing because the World Bank had not yet published the 2025 annual IMF IFS figure as of `2026-12-16`.

- **Decision:** Keep all 4 films in `2-transformations/films_merged.csv` (so nominal counts, Q2, and Q4 cover all **709** films), leave their `budget_adj_2024_usd` and `box_office_adj_2024_usd` columns as `NaN` (do **not** invent or carry forward 2024 CPI), and explicitly exclude `2025` only from constant-2024-USD analyses (**n = 705**, `2000–2024`) while clearly labeling the missing year in Q3 charts.
- **Scale-invariance verification:** Maximum absolute difference between `box_office_adj_2024_usd / budget_adj_2024_usd` and nominal `return_ratio` across all 705 matched films is `7.11 × 10⁻¹⁵` (floating-point precision only).

### Spot-check across years

| Year | US CPI (`2010 = 100`) | Factor to 2024 USD | Example film | Nominal budget → 2024 USD |
|---:|---:|---:|---|---|
| 2000 | 78.9707 | 1.8217× | *Shadow of the Vampire* | `$8.00M → $14.57M` |
| 2005 | 89.5605 | 1.6063× | *Yours, Mine and Ours* | `$45.00M → $72.28M` |
| 2010 | 100.0000 | 1.4386× | *Incendies* | `$6.80M → $9.78M` |
| 2015 | 108.6957 | 1.3235× | *Run All Night* | `$50.00M → $66.17M` |
| 2020 | 118.6905 | 1.2120× | *Honest Thief* | `$30.00M → $36.36M` |
| 2024 | 143.8573 | 1.0000× | *Dune: Part Two* | `$190.00M → $190.00M` |

---

## 4. Limits of this merge

- **US consumer inflation applied globally:** Although films are international releases (and 81/709 do not list the US among their countries of origin), budgets and box offices are denominated in USD in Wikidata and adjusted using US CPI, which measures general US consumer prices rather than global inflation or cinema ticket prices.
- **2025 gap:** The 4 matched-year-missing films in 2025 cannot appear on the constant-2024-USD budget chart (and `2025` has only 4 films anyway, flagged as low sample `< 15`).

**Output file:** [`2-transformations/films_merged.csv`](../2-transformations/films_merged.csv) (709 rows, both raw and inflation-adjusted values preserved).

---

## Use of AI

Antigravity drafted `2-transformations/merge.py` and this log (`2026-12-31`). I verified the script output (709 → 709 rows, 705 matched, 4 unmatched in 2025, invariance check `7.11e-15`). Recorded in **Appendix A** and `ai-conversations/`.
