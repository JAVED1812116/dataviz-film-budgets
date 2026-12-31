# Film Budgets vs. Box Office Returns (2000–2025)

Individual project work for **Data Visualization 2026/27**, Università di Milano-Bicocca.

- **Author:** `[Student Name]` (`[Student ID]` · `[University Email]`)
- **Repository:** <https://github.com/JAVED1812116/dataviz-film-budgets> *(single link, identical across the final PDF)*
- **Current Phase:** **Phase 2 — Clean & Exercise 4** *(complete; ready for Phase 3 Analyze)*
- **Planned Licence of this Work:** CC BY 4.0 *(compatible with Wikidata CC0 1.0 and World Bank CC BY 4.0; to be confirmed in Section 9 of the final PDF)*

---

## Repository Map

| Path | Purpose | Phase 1 Status |
|---|---|---|
| [`1-raw-data/`](1-raw-data/) | Original, unchanged raw data and retrieval query (`films_query.sparql`, `films_raw.csv`, `us_cpi_raw.json`, `us_cpi.csv`) | Populated & verified (2026-12-31) |
| [`2-transformations/`](2-transformations/) | Reproducible cleaning script (`clean.py`), pre-filter snapshot (`films_v2_parsed.csv`), clean dataset (`films_clean.csv`, 709 films), and [`cleaning-log.md`](2-transformations/cleaning-log.md) | Phase 2 complete (2026-12-31) |
| [`3-chart-data/`](3-chart-data/) | Final aggregated tables backing each chart in the PDF | Ready for Phases 3–4 |
| [`4-method/`](4-method/) | Research questions, Find plan, licences, Terms of Use checks, and provenance (`method.md`) | Populated |
| [`exercises/`](exercises/) | Course exercise evidence (`ex01-statement.md`, `ex04-cleaning-report.md`) | Exercises 1 & 4 complete |
| [`ai-conversations/`](ai-conversations/) | Full exported AI conversation logs linked from Appendix A | Initialized with naming/privacy guide |

---

## Research Questions (Summary)

- **Q1 (Primary):** Among feature films released from 2000 to 2025 with Wikidata-reported USD production budgets and worldwide box office grosses, how do inflation-adjusted production budgets relate to worldwide box office returns and return multiples (box office ÷ budget)?
- **Q2:** How do median production budgets, worldwide box office grosses, and return multiples differ across major film genres?
- **Q3:** How have inflation-adjusted (constant-USD) production budgets, worldwide box office grosses, and return multiples changed over time from 2000 to 2025?
- **Q4:** Do films linked as sequels or follow-ups via Wikidata's `follows` property (`wdt:P155`) achieve different median budgets, worldwide box office grosses, and return multiples compared with films without a `wdt:P155` predecessor link?

Full definitions, data sources, licences, official Terms of Use links, checksums, and early data-quality flags are documented in [`4-method/method.md`](4-method/method.md).

---

## Data Sources & Licences

1. **Wikidata** — Structured film data via SPARQL (`https://query.wikidata.org/sparql`)  
   - Licence: **CC0 1.0 Universal** (<https://www.wikidata.org/wiki/Wikidata:Licensing>)  
   - Terms of Use: <https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use>
2. **World Bank Open Data** — *Consumer price index (2010 = 100)*, indicator `FP.CPI.TOTL` (USA), *World Development Indicators* (underlying source: IMF International Financial Statistics)  
   - Licence: **CC BY 4.0** (<https://creativecommons.org/licenses/by/4.0/>)  
   - Terms of Use for Datasets: <https://www.worldbank.org/ext/en/legal/terms-conditions/datasets>

---

## Privacy & AI Transparency

Personal identifiers are kept as placeholders (`[Student Name]`, `[Student ID]`, `[University Email]`) inside this repository and all AI-processed files; replace them locally only in the private submission copy of the PDF. All consequential AI interactions will be exported to [`ai-conversations/`](ai-conversations/) and declared in **Appendix A · Generative AI Usage**.
