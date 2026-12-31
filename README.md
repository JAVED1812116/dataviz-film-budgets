# Bigger Budgets Bring Bigger Grosses — Not Better Returns Per Dollar (2000–2025)

Individual project work for **Data Visualization 2026/27**, Università di Milano-Bicocca.

- **Author:** `[Student Name]` (`[Student ID]` · `[University Email]`) *(placeholders kept in repo for privacy; replace locally in private submission PDF)*
- **Repository:** <https://github.com/JAVED1812116/dataviz-film-budgets> *(single link, identical across the final PDF)*
- **Deliverable:** [`project-work.pdf`](project-work.pdf) *(built from [`project-work.html`](project-work.html), following the official `template-project-work-2026-27.pptx` sections, titles, and order)*
- **Status:** Complete through **Phase 5 (Present)** — ready for **DRAFT** submission (after local placeholder replacement & browser verification)
- **Licence of this Work:** **Creative Commons Attribution 4.0 International (CC BY 4.0)** — <https://creativecommons.org/licenses/by/4.0/> *(compatible with both Wikidata CC0 1.0 and World Bank CC BY 4.0)*

---

## Repository Map

| Path | Purpose | Status |
|---|---|---|
| [`project-work.pdf`](project-work.pdf) | Final 16:9 PDF presentation (Cover → Sections 1–9 → Appendix A) | Complete (draft-ready) |
| [`project-work.html`](project-work.html) | Editable HTML/CSS source used to print `project-work.pdf` via headless Chrome | Complete |
| [`1-raw-data/`](1-raw-data/) | Original, unchanged raw data and query (`films_query.sparql`, `films_raw.csv`, `us_cpi_raw.json`, `us_cpi.csv`) | Verified (2026-12-31) |
| [`2-transformations/`](2-transformations/) | [`clean.py`](2-transformations/clean.py), `films_v2_parsed.csv`, `films_clean.csv` (709), [`cleaning-log.md`](2-transformations/cleaning-log.md), [`merge.py`](2-transformations/merge.py), `films_merged.csv` (709; 705 CPI-matched) | Complete & verified |
| [`3-chart-data/`](3-chart-data/) | [`analysis.py`](3-chart-data/analysis.py), `q1.csv`–`q4.csv`, `q_summary.csv`, `charts_matplotlib.py`, `charts_plotly.py`, `charts_tests.py`, `check_accessibility.py`, 6 kept PNGs, `tests/`, [`notes.md`](3-chart-data/notes.md) | Complete & verified |
| [`4-method/`](4-method/) | Research questions, Find plan, licences, Terms of Use, pipeline, and one-number traceability ([`method.md`](4-method/method.md)) | Complete |
| [`exercises/`](exercises/) | Mandatory (`ex01`, `ex04`, `ex07`, `ex11`) and optional (`ex06`, `ex08`, `ex10`) evidence files | 7 exercises complete |
| [`ai-conversations/`](ai-conversations/) | Phase-by-phase English AI interaction exports linked from Appendix A | Complete (5 exports) |

---

## Research Questions & Key Answers

- **Q1 (Primary):** Among feature films released from 2000 to 2025 with Wikidata-reported USD production budgets and worldwide box office grosses, how do inflation-adjusted production budgets relate to worldwide box office returns and return multiples (box office ÷ budget)?  
  *Answer (n = 705, constant 2024 USD):* Total box office grows strongly with budget (**Spearman ρ = 0.82**), and `$120M+` films clear `2×` most often (**79.4%**), but **return multiples show virtually no relationship with budget** (**ρ = 0.03, p = 0.40**; log–log Pearson `r = −0.002`).
- **Q2 (Genres):** Romance (`4.39×`), mystery (`3.93×`), and crime thriller (`3.68×`) lead median returns among 18 overlapping genres (`≥ 30` films); dystopian (`2.67×`), war (`2.84×`), and family (`2.90×`) sit lowest.
- **Q3 (Trends over time):** Constant-2024-USD median budgets fluctuate between `$37.82M` (2007) and `$145.58M` (2015) with no steady rise (`2025` missing CPI). Median returns peaked in the 2010s (`3.68×`, high `4.35×` in 2011) before dropping to `0.78×` in 2020 (`n = 10`).
- **Q4 (Follow-ups, `wdt:P155`):** Follow-ups (`n = 190`) outperform other films (`n = 519`) on **median return** (**3.96× vs. 2.84×**, `p = 5.55 × 10⁻⁶`) and `≥ 2×` hit rate (**83.7% vs. 65.7%**), yet have a lower **mean** (**4.55× vs. 4.90×**) because indie breakouts skew the "other" group.

---

## Data Sources, Licences & Attribution

1. **Wikidata** — Structured film data via SPARQL (`https://query.wikidata.org/sparql`, retrieved `2026-12-31`)  
   - **Licence:** **CC0 1.0 Universal** (<https://www.wikidata.org/wiki/Wikidata:Licensing>)  
   - **Terms of Use:** <https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use>
2. **World Bank Open Data** — *Consumer price index (2010 = 100)* (`FP.CPI.TOTL`, USA), *World Development Indicators* (underlying source: IMF International Financial Statistics; `lastupdated: 2026-12-16`)  
   - **Licence:** **CC BY 4.0** (<https://creativecommons.org/licenses/by/4.0/>)  
   - **Terms of Use for Datasets:** <https://www.worldbank.org/ext/en/legal/terms-conditions/datasets>  
   - **Attribution:** *The World Bank: Consumer price index (2010 = 100) (FP.CPI.TOTL), World Development Indicators: International Financial Statistics database, International Monetary Fund (IMF).*

---

## Reproduce Everything Locally

```bash
python3 2-transformations/clean.py
python3 2-transformations/merge.py
python3 3-chart-data/analysis.py
python3 3-chart-data/charts_matplotlib.py
python3 3-chart-data/charts_plotly.py
python3 3-chart-data/charts_tests.py
python3 3-chart-data/check_accessibility.py
```

*Note:* To update `[Student Name]`, `[Student ID]`, and `[University Email]` locally before submission, edit them in `exercises/ex01-statement.md` and `project-work.html`, then re-print `project-work.pdf` via Google Chrome (`File → Print → Save as PDF`, Landscape, 16:9, Background Graphics enabled, Margins: None).
