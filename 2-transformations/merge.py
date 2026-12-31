"""
Phase 3: Merge cleaned films dataset with World Bank US CPI (FP.CPI.TOTL).

Reads:
  - 2-transformations/films_clean.csv  (709 feature films, 2000-2025)
  - 1-raw-data/us_cpi.csv              (66 annual records, 1960-2025; 2025 is NaN)

Writes:
  - 2-transformations/films_merged.csv (709 rows; left join on year, no film lost)

Run from repository root:
  python3 2-transformations/merge.py

Design follows Module 6 (M6.09 Merging datasets):
  - Never modifies input files.
  - Uses a left join on integer release year so no film row is silently dropped.
  - Reports matched rows, unmatched rows, and exact unmatched key values.
  - Adjusts nominal USD budgets and box offices into constant 2024 USD
    (base year = latest year with a non-null World Bank CPI value: 2024).
  - Leaves 2025 inflation-adjusted values as NaN (never imputes or fabricates CPI).
"""

from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
IN_FILMS = REPO_ROOT / "2-transformations" / "films_clean.csv"
IN_CPI = REPO_ROOT / "1-raw-data" / "us_cpi.csv"
OUT_MERGED = REPO_ROOT / "2-transformations" / "films_merged.csv"


def main() -> None:
    films = pd.read_csv(IN_FILMS)
    cpi_raw = pd.read_csv(IN_CPI)

    # Keep only the columns needed from US CPI; verify key uniqueness
    cpi = cpi_raw[["year", "cpi_value", "last_updated"]].copy()
    cpi["year"] = cpi["year"].astype(int)
    assert cpi["year"].is_unique, "Duplicate year in CPI table"

    # Determine base year = latest year with an observed CPI value (2024)
    valid_cpi = cpi.dropna(subset=["cpi_value"])
    base_year = int(valid_cpi["year"].max())
    base_cpi = float(valid_cpi.loc[valid_cpi["year"] == base_year, "cpi_value"].iloc[0])

    # Left join so no film is lost
    merged = films.merge(
        cpi.rename(columns={"cpi_value": "us_cpi_2010_base", "last_updated": "cpi_last_updated"}),
        on="year",
        how="left",
        validate="many_to_one",
    )

    # Inflation adjustment into constant base-year USD (2024 USD)
    # Note: return_ratio is scale-invariant (box_office_adj / budget_adj == box_office / budget)
    merged["cpi_base_year"] = base_year
    merged["cpi_base_value"] = base_cpi
    merged["cpi_factor_to_2024"] = base_cpi / merged["us_cpi_2010_base"]
    merged["budget_adj_2024_usd"] = merged["budget_usd"] * merged["cpi_factor_to_2024"]
    merged["box_office_adj_2024_usd"] = merged["box_office_usd"] * merged["cpi_factor_to_2024"]

    # Audit counts
    n_before = len(films)
    n_after = len(merged)
    n_matched = int(merged["us_cpi_2010_base"].notna().sum())
    unmatched = merged[merged["us_cpi_2010_base"].isna()]
    n_unmatched = len(unmatched)
    assert n_before == n_after, "Row count changed during many-to-one left join!"

    # Save merged dataset
    merged.to_csv(OUT_MERGED, index=False)

    # Print verification report
    print("=== PHASE 3 MERGE SUMMARY ===")
    print(f"Films before merge:             {n_before}")
    print(f"Rows after left join:           {n_after}")
    print(f"Matched with non-null CPI:      {n_matched} ({n_matched/n_after*100:.2f}%)")
    print(f"Unmatched (missing CPI):        {n_unmatched}")
    print(f"Unmatched release years:        {sorted(unmatched['year'].unique().tolist())}")
    print(f"CPI base year (latest valid):   {base_year} (CPI = {base_cpi:.6f}, 2010 = 100)")
    print(f"CPI last_updated:               {cpi_raw['last_updated'].iloc[0]}")
    print("\n--- UNMATCHED FILMS (2025, no World Bank CPI yet) ---")
    print(
        unmatched[["film_qid", "filmLabel", "year", "budget_usd", "box_office_usd", "return_ratio"]].to_string(
            index=False
        )
    )
    print("\n--- SPOT-CHECK INFLATION ADJUSTMENT (sample years) ---")
    for yr in [2000, 2005, 2010, 2015, 2020, 2024]:
        row = merged[merged["year"] == yr].iloc[0]
        print(
            f"  {yr}: CPI={row['us_cpi_2010_base']:.4f} | factor={row['cpi_factor_to_2024']:.4f}x | "
            f"example '{row['filmLabel']}': "
            f"${row['budget_usd']/1e6:.2f}M nominal -> ${row['budget_adj_2024_usd']/1e6:.2f}M (2024 USD)"
        )
    print("\n--- RETURN RATIO INVARIANCE CHECK (adj vs nominal) ---")
    has_cpi = merged.dropna(subset=["us_cpi_2010_base"])
    max_diff = (has_cpi["box_office_adj_2024_usd"] / has_cpi["budget_adj_2024_usd"] - has_cpi["return_ratio"]).abs().max()
    print(f"Max |adj_ratio - nominal_ratio|: {max_diff:.2e}")


if __name__ == "__main__":
    main()
