# Phase 1 Conversation Export — Setup, Research Questions, Exercise 1 & Find Data

- **Date:** `2026-12-31`
- **Phase:** `Find` (plus repository setup & mandatory Exercise 1)
- **Tool & Model:** Antigravity (Gemini)
- **Local Session ID:** `02000cd1-76b4-4fd2-8d88-e1079c260246` (*"Data Visualization 2026/27 - Film Budgets Project"*)
- **Privacy:** No personal name, student ID, or personal e-mail was shared.

---

## User Prompt (verbatim)

> I am starting a new individual project work from scratch today for the Data Visualization 2026/27 course (Università di Milano-Bicocca).
>
> We will work strictly phase by phase following the course methodology (Find -> Clean -> Analyze -> Visualize -> Present) so that every step, verification, and exercise is cleanly documented for Appendix A and the oral exam. Keep all personal data (real name, student ID, personal email) out of prompts and AI-processed files; use placeholders like [Student Name], [Student ID], [University Email] where needed so I can fill them in locally.
>
> For this first turn, let's complete **Phase 1 (Setup, Research Questions, Exercise 1, and Find Data)** only:
> 1. Review the course requirements and template (Module 1, Module 2, Module 4, `template-project-work-2026-27.pptx`, `Exercise-1-example-personal-statement.pdf`).
> 2. Initialize the new project repository with README.md, .gitignore, 1-raw-data/, 2-transformations/, 3-chart-data/, 4-method/, exercises/, and ai-conversations/, and initialize git.
> 3. Propose Q1 (primary, one sentence) and Q2–Q4 (genres, inflation-adjusted trends, sequels/follow-ups), and record them with data sources, licences, and official Terms of Use links in 4-method/method.md.
> 4. Complete Exercise 1 (Mandatory) in exercises/ex01-statement.md.
> 5. Write 1-raw-data/films_query.sparql (Wikidata CC0 1.0) and identify World Bank US CPI (FP.CPI.TOTL, CC BY 4.0); fetch fresh raw datasets into 1-raw-data/films_raw.csv and 1-raw-data/us_cpi.csv; verify row counts, columns, missing values, licences, and Terms of Use URLs. Do not proceed to Phase 2 yet.

---

## Actions, Iterations & Key Findings

1. **Course review:** Read Module 1, Module 2, Module 4, `template-project-work-2026-27.pptx`, and `Exercise-1-example-personal-statement.pdf`.
2. **Repository setup:** Created `.gitignore`, `README.md`, `1-raw-data/`, `2-transformations/`, `3-chart-data/`, `4-method/`, `exercises/`, `ai-conversations/`, and initialized `git` on `main`.
3. **SPARQL iterations (modified during testing):**
   - Tested `wd:Q24869` ("feature film") → returned **0** items with USD budget and worldwide USD box office, so switched to `wd:Q11424` ("film") while retrieving `durationSeconds` (`p:P2047`) and `instanceTypes` (`wdt:P31`) for explicit feature-film screening in Phase 2.
   - Filtered `pq:P3005 wd:Q13780930` ("worldwide") → narrowed pre-year-filter candidates from **1,698** (mixing 996 unqualified, 581 US-only, 39 UK-only, etc.) to **731** strictly worldwide records, and **710** within earliest release years `2000–2025`.
   - Initial `FILTER(LANG(?label) = "en")` left 229/710 film titles and 87/190 prequel labels blank because proper-noun titles use Wikidata's `mul` tag → added `COALESCE(en, mul)` fallback, reducing missing `filmLabel` to **0/710** and aligning `followsLabels` 1:1 with `followsUris` (190 populated, 520 empty).
4. **World Bank US CPI retrieval (`FP.CPI.TOTL`, `USA`):**
   - Retrieved `https://api.worldbank.org/v2/country/USA/indicator/FP.CPI.TOTL?format=json&per_page=100` (`lastupdated: 2026-12-16`) → `1-raw-data/us_cpi_raw.json` (66 records, 1960–2025) and converted losslessly to `1-raw-data/us_cpi.csv`. Confirmed `2025` is `null`.
5. **Licence & Terms of Use verification (HTTP 200 checks):**
   - Wikidata: `CC0 1.0` (`https://www.wikidata.org/wiki/Wikidata:Licensing`), Terms (`https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use`).
   - World Bank Open Data: `CC BY 4.0` (`https://creativecommons.org/licenses/by/4.0/`), Terms of Use for Datasets (`https://www.worldbank.org/ext/en/legal/terms-conditions/datasets`). Note: `data.worldbank.org` web page returned HTTP 403 to automated `curl` (to be confirmed in a regular browser before final upload).
6. **Raw checksums recorded** in `4-method/method.md`; `exercises/ex01-statement.md` drafted with privacy placeholders.

---

## Verification & Outcome

- **Learning Agreement level:** `Allowed` (asking AI where to look & drafting SPARQL/API retrieval queries; checking metadata/licences).
- **Verification:** Checked live HTTP 200 responses, SHA-256 checksums, exact row counts (`710` films, `66` CPI rows), zero missing titles, and confirmed `2025` CPI is genuinely `null`.
- **Outcome:** **Modified** (iterated SPARQL query twice to fix `Q24869` returning 0 rows and `en`→`mul` missing titles) and then **accepted**.
