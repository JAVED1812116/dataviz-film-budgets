"""
Phase 2: Data cleaning pipeline for Film Budgets vs. Box Office Returns (2000-2025).

Reads original, unchanged raw files from 1-raw-data/ and writes:
  - 2-transformations/films_v2_parsed.csv  (710 rows; snapshot BEFORE irreversible row removal)
  - 2-transformations/films_clean.csv      (709 rows; final cleaned dataset, 1 row per feature film)

Run from repository root:
  python3 2-transformations/clean.py

Design follows Module 5 (Clean):
  - Never modifies 1-raw-data/ files.
  - Preserves original raw columns alongside parsed numeric columns.
  - Saves a snapshot before the irreversible short-film exclusion.
  - Flags genuine outliers and low-budget films instead of deleting them.
  - Checks spelling/casing/disambiguation before checking duplicates last.
"""

from pathlib import Path
import statistics
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_FILMS = REPO_ROOT / "1-raw-data" / "films_raw.csv"
RAW_CPI = REPO_ROOT / "1-raw-data" / "us_cpi.csv"
OUT_V2 = REPO_ROOT / "2-transformations" / "films_v2_parsed.csv"
OUT_CLEAN = REPO_ROOT / "2-transformations" / "films_clean.csv"


def parse_pipe_floats(value) -> list[float]:
    if pd.isna(value) or str(value).strip() == "":
        return []
    return sorted(float(tok) for tok in str(value).split("|"))


def main() -> None:
    # ------------------------------------------------------------------
    # Load untouched raw datasets (v1)
    # ------------------------------------------------------------------
    raw = pd.read_csv(RAW_FILMS)
    cpi = pd.read_csv(RAW_CPI)
    n_raw = len(raw)

    # Read-only verification of raw US CPI (never overwritten)
    cpi_2000_2025 = cpi[(cpi["year"] >= 2000) & (cpi["year"] <= 2025)]
    cpi_missing_years = cpi_2000_2025.loc[
        cpi_2000_2025["cpi_value"].isna(), "year"
    ].tolist()

    # ------------------------------------------------------------------
    # Step 1 (Type, format & conventions): IDs and release year
    # ------------------------------------------------------------------
    d = raw.copy()
    d["film_qid"] = d["film"].str.rsplit("/", n=1).str[-1]
    parsed_dates = pd.to_datetime(d["firstReleaseDate"], errors="raise", utc=True)
    d["year"] = parsed_dates.dt.year.astype(int)
    assert d["year"].between(2000, 2025).all(), "Release year out of 2000-2025 range"

    # Trim safety check (verifies raw strings have no leading/trailing/double spaces)
    trimmed_cells = 0
    for col in ["filmLabel", "genres", "countries", "instanceTypes"]:
        cleaned = d[col].fillna("").astype(str).str.strip().str.replace(r"\s{2,}", " ", regex=True)
        diff = (d[col].fillna("").astype(str) != cleaned).sum()
        trimmed_cells += int(diff)
        d[col] = cleaned.where(d[col].notna(), None)

    # ------------------------------------------------------------------
    # Step 2 (Multiple values in numeric/duration cells; keep originals)
    # ------------------------------------------------------------------
    budget_lists = d["budgetUsdValues"].apply(parse_pipe_floats)
    bo_lists = d["boxOfficeWorldwideUsdValues"].apply(parse_pipe_floats)
    dur_lists = d["durationSeconds"].apply(parse_pipe_floats)

    d["budget_has_multiple"] = budget_lists.apply(lambda xs: len(xs) > 1)
    d["budget_min_usd"] = budget_lists.apply(lambda xs: xs[0])
    d["budget_max_usd"] = budget_lists.apply(lambda xs: xs[-1])
    # Neutral midpoint/median across competing Normal/Preferred statements
    d["budget_usd"] = budget_lists.apply(statistics.median)

    d["box_office_has_multiple"] = bo_lists.apply(lambda xs: len(xs) > 1)
    d["box_office_min_usd"] = bo_lists.apply(lambda xs: xs[0])
    d["box_office_max_usd"] = bo_lists.apply(lambda xs: xs[-1])
    d["box_office_usd"] = bo_lists.apply(statistics.median)

    d["duration_has_multiple"] = dur_lists.apply(lambda xs: len(xs) > 1)
    d["duration_min_minutes"] = dur_lists.apply(
        lambda xs: round(xs[0] / 60.0, 1) if xs else pd.NA
    )
    d["duration_max_minutes"] = dur_lists.apply(
        lambda xs: round(xs[-1] / 60.0, 1) if xs else pd.NA
    )

    # Numeric sanity checks: all budgets and box offices strictly positive
    assert (d["budget_usd"] > 0).all()
    assert (d["box_office_usd"] > 0).all()

    # ------------------------------------------------------------------
    # Step 3 (Derived indicators & counts; genres kept pipe-separated
    # at 1 row/film here and exploded in Phase 3 for Q2 analysis)
    # ------------------------------------------------------------------
    d["follows_another_film"] = d["followsUris"].notna().astype(int)
    d["genre_count"] = d["genres"].apply(
        lambda s: len([g for g in str(s).split("|") if g]) if pd.notna(s) else 0
    )
    d["country_count"] = d["countries"].apply(
        lambda s: len([c for c in str(s).split("|") if c]) if pd.notna(s) else 0
    )
    d["return_ratio"] = d["box_office_usd"] / d["budget_usd"]

    # ------------------------------------------------------------------
    # Step 4 (Save pre-removal snapshot v2 BEFORE irreversible filtering)
    # ------------------------------------------------------------------
    d.to_csv(OUT_V2, index=False)

    # ------------------------------------------------------------------
    # Step 5 (Scope fit: exclude non-feature short film < 40 min)
    # ------------------------------------------------------------------
    is_short_film = d["instanceTypes"].str.contains(
        r"\bshort film\b", case=False, na=False
    ) | (d["duration_max_minutes"].notna() & (d["duration_max_minutes"] < 40.0))

    removed_short = d[is_short_film].copy()
    d = d[~is_short_film].copy()

    # ------------------------------------------------------------------
    # Step 6 (Flag genuine outliers and low-budget films — keep all rows)
    # ------------------------------------------------------------------
    d["flag_low_budget_under_100k"] = d["budget_usd"] < 100_000
    d["flag_extreme_high_return_gt_50x"] = d["return_ratio"] > 50.0
    d["flag_extreme_low_return_lt_0_05x"] = d["return_ratio"] < 0.05
    d["flag_missing_duration"] = d["duration_min_minutes"].isna()

    # ------------------------------------------------------------------
    # Step 7 (Spelling, disambiguation & duplicates check — LAST)
    # ------------------------------------------------------------------
    all_genres = d["genres"].dropna().str.split("|").explode()
    all_countries = d["countries"].dropna().str.split("|").explode()
    genre_case_collisions = all_genres.nunique() - all_genres.str.lower().nunique()
    country_case_collisions = all_countries.nunique() - all_countries.str.lower().nunique()

    dup_rows = int(d.duplicated().sum())
    dup_qids = int(d["film_qid"].duplicated().sum())
    dup_title_year = int(
        d.assign(_low=d["filmLabel"].str.lower()).duplicated(subset=["_low", "year"]).sum()
    )
    assert genre_case_collisions == 0
    assert country_case_collisions == 0
    assert dup_rows == 0 and dup_qids == 0 and dup_title_year == 0

    # Write final cleaned table (one row per feature film)
    d.to_csv(OUT_CLEAN, index=False)

    # ------------------------------------------------------------------
    # Print reproducible verification summary
    # ------------------------------------------------------------------
    print("=== PHASE 2 CLEANING SUMMARY ===")
    print(f"Raw films (v1):              {n_raw}")
    print(f"Snapshot pre-filter (v2):    {len(pd.read_csv(OUT_V2))}")
    print(f"Removed short films:         {len(removed_short)}")
    for _, r in removed_short.iterrows():
        print(
            f"  - {r['film_qid']} | {r['filmLabel']} ({r['year']}) | "
            f"{r['duration_max_minutes']} min | {r['instanceTypes']} | "
            f"budget={r['budget_usd']:.0f}, box_office={r['box_office_usd']:.0f}"
        )
    print(f"Final clean films (v3):      {len(d)}")
    print(f"Whitespace cells trimmed:    {trimmed_cells}")
    print(f"Multi-value budgets resolved:    {int(d['budget_has_multiple'].sum())}")
    print(f"Multi-value box office resolved: {int(d['box_office_has_multiple'].sum())}")
    print(f"Multi-value durations noted:     {int(d['duration_has_multiple'].sum())}")
    print(f"Missing durations (kept):        {int(d['flag_missing_duration'].sum())}")
    print(f"Genre unique / case collisions:  {all_genres.nunique()} / {genre_case_collisions}")
    print(f"Country unique / case collisions:{all_countries.nunique()} / {country_case_collisions}")
    print(f"Duplicates (rows/QIDs/title+yr): {dup_rows} / {dup_qids} / {dup_title_year}")
    print(f"CPI 2000-2025 missing years:     {cpi_missing_years}")

    print("\n--- BEFORE (raw max values) vs AFTER (clean median-resolved) ---")
    raw_b_max = raw["budgetUsdValues"].apply(lambda s: max(parse_pipe_floats(s)))
    raw_bo_max = raw["boxOfficeWorldwideUsdValues"].apply(lambda s: max(parse_pipe_floats(s)))
    raw_ratio_max = raw_bo_max / raw_b_max
    print(f"Budget median (v1 raw max / v3 clean):     ${raw_b_max.median():,.0f} / ${d['budget_usd'].median():,.0f}")
    print(f"Budget sum (v1 raw max / v3 clean):        ${raw_b_max.sum():,.0f} / ${d['budget_usd'].sum():,.0f}")
    print(f"Box office median (v1 raw max / v3 clean): ${raw_bo_max.median():,.0f} / ${d['box_office_usd'].median():,.0f}")
    print(f"Box office sum (v1 raw max / v3 clean):    ${raw_bo_max.sum():,.0f} / ${d['box_office_usd'].sum():,.0f}")
    print(f"Return ratio median (v1 / v3):             {raw_ratio_max.median():.2f}x / {d['return_ratio'].median():.2f}x")
    print(f"Return ratio min-max (v3):                 {d['return_ratio'].min():.4f}x to {d['return_ratio'].max():.2f}x")
    print(f"Follows another film (v3):                 {int(d['follows_another_film'].sum())} of {len(d)} ({d['follows_another_film'].mean()*100:.1f}%)")

    print("\n--- RESOLVED MULTI-VALUE BUDGETS (v3) ---")
    cols_mb = ["film_qid", "filmLabel", "year", "budgetUsdValues", "budget_usd", "return_ratio"]
    print(d[d["budget_has_multiple"]][cols_mb].to_string(index=False))

    print("\n--- RESOLVED MULTI-VALUE BOX OFFICES (v3) ---")
    cols_mbo = ["film_qid", "filmLabel", "year", "boxOfficeWorldwideUsdValues", "box_office_usd", "return_ratio"]
    print(d[d["box_office_has_multiple"]][cols_mbo].to_string(index=False))

    print("\n--- FLAGGED LOW-BUDGET (< $100k) ---")
    print(d[d["flag_low_budget_under_100k"]][["film_qid", "filmLabel", "year", "budget_usd", "box_office_usd", "return_ratio"]].to_string(index=False))

    print("\n--- FLAGGED EXTREME HIGH RETURN (> 50x) ---")
    print(d[d["flag_extreme_high_return_gt_50x"]][["film_qid", "filmLabel", "year", "budget_usd", "box_office_usd", "return_ratio"]].sort_values("return_ratio", ascending=False).to_string(index=False))

    print("\n--- FLAGGED EXTREME LOW RETURN (< 0.05x) ---")
    print(d[d["flag_extreme_low_return_lt_0_05x"]][["film_qid", "filmLabel", "year", "budget_usd", "box_office_usd", "return_ratio"]].sort_values("return_ratio").to_string(index=False))

    print("\n--- MISSING DURATION (kept) ---")
    print(d[d["flag_missing_duration"]][["film_qid", "filmLabel", "year", "instanceTypes", "budget_usd", "box_office_usd"]].to_string(index=False))


if __name__ == "__main__":
    main()
