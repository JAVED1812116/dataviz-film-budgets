# Phase 2 Conversation Export — Clean Data & Mandatory Exercise 4

- **Date:** `2026-12-31`
- **Phase:** `Clean` (plus GitHub remote setup & push of Phase 1)
- **Tool & Model:** Antigravity (Gemini)
- **Local Session ID:** `a7f6cbad-4ae6-4578-8821-1f3c60131db2`
- **Privacy:** No personal name, student ID, or personal e-mail was shared. Git author uses GitHub noreply address.

---

## User Request (summary & key instruction)

- Connected the public GitHub repository (`https://github.com/JAVED1812116/dataviz-film-budgets`), updated `[Repository URL]` placeholders in `README.md`, `4-method/method.md`, and `exercises/ex01-statement.md`, committed and pushed Phase 1 (rebased cleanly onto GitHub's initial stub README, zero co-author trailer).
- Started **Phase 2 (Clean + Mandatory Exercise 4)** following Module 5 (`Module-5-Clean-slides.pdf`) and `example-ex04-cleaning-report.pdf`.

---

## Actions, Iterations & Key Findings

1. **Read-only raw inspection (no raw file edited):**
   - Verified `films_raw.csv` (`710` unique URIs, `0` duplicate rows/titles, `0` leading/trailing/double spaces, `177` genres = `177` lowercase unique, `40` countries = `40` lowercase unique).
   - Identified **4 multi-value budgets** (*Venom* `100M|140M`, *The Wandering Earth* `50M|75M`, *The New Mutants* `67M|80M`, *Godzilla Minus One* `13M|15M`) and **2 multi-value worldwide box offices** (*What We Do in the Shadows* `5.89M|7.25M`, *Fantastic Beasts* `814.038M|814.044M`).
   - Identified **1 non-feature short film**: *The Lego Movie: 4D - A New Adventure* (`Q27536498`, `2016`, `12.0 min`, `animated short film`, likely misattributed `$80M / $472M`).
   - Identified **3 low-budget genuine feature/doc releases** (`<$100k`: *Super Size Me* `$65k`, *Upstream Color* `$50k`, *Coherence* `$50k`), **3 extreme high returns** (`>50×`), **3 extreme low returns** (`<0.05×`, incl. Netflix streaming-first *The Irishman* `0.0056×` and *Marriage Story* `0.0129×`), and **3 missing durations**.
   - Confirmed `us_cpi.csv` has only **1 missing year (`2025`)** in `2000–2025`.
2. **Script & outputs (`2-transformations/clean.py`):**
   - Preserved all original raw columns alongside parsed numeric columns and min/max bounds; resolved multi-value conflicts with neutral median/midpoint.
   - Saved intermediate snapshot `2-transformations/films_v2_parsed.csv` (`710` rows) **before** removing the 1 short film.
   - Wrote `2-transformations/films_clean.csv` (**709 rows**), keeping all genuine outliers and flagging them for Phase 3 sensitivity checks.
   - Wrote `2-transformations/cleaning-log.md` and `exercises/ex04-cleaning-report.md` (exact 4-part structure).
3. **Self-correction caught during verification:**
   - Caught an arithmetic slip in the draft `ex04-cleaning-report.md` text (`629/709` US films → verified directly via Python as **`628/709`** because the excluded short film was US-tagged). Corrected before committing.
   - Fixed a minor Python f-string syntax bug during inspection before producing final verified output.
4. **Git commit & push:** `97c7a74` — *"Phase 2: add cleaning script, clean data, log, and Exercise 4"*.

---

## Verification & Outcome

- **Learning Agreement level:** `Allowed` (AI drafted cleaning code & docs; `Encouraged` for documenting transformations).
- **Verification:** Reconciled exact before/after sums (`−$120,000,000` budget = `−$80M` short film `−$40M` midpoint adjustments; `−$472,686,364` box office = `−$472M` short film `−$686,364` midpoint adjustments), verified `628/709` US count and `657/709` multi-genre count, confirmed 0 duplicates.
- **Outcome:** **Modified** (corrected `629`→`628` US count and added snapshot/flagging rules) and **accepted**.
