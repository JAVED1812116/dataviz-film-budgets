"""
Phase 3: Statistical analysis & chart-data generation for Q1-Q4.

Reads:
  - 2-transformations/films_merged.csv  (709 feature films; 705 with 2024-USD CPI adjustment)

Writes chart-ready CSVs to 3-chart-data/:
  - q1.csv          (705 films with inflation-adjusted budgets, box office, return ratio, flags)
  - q2.csv          (genre summaries with >= 25 films; one film can appear in multiple genres)
  - q3.csv          (yearly nominal + inflation-adjusted metrics, 2000-2025; 2025 adj values NaN)
  - q4.csv          (wdt:P155 follow-ups vs. other films, nominal + inflation-adjusted)
  - q_summary.csv   (overall headline stats & sensitivity checks for audit/reproducibility)

Run from repository root:
  python3 3-chart-data/analysis.py
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

REPO_ROOT = Path(__file__).resolve().parent.parent
IN_MERGED = REPO_ROOT / "2-transformations" / "films_merged.csv"
OUT_DIR = REPO_ROOT / "3-chart-data"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(IN_MERGED)
    adj = df.dropna(subset=["us_cpi_2010_base"]).copy()  # 705 films (2000-2024)

    # ------------------------------------------------------------------
    # OVERALL HEADLINE STATS & SENSITIVITY CHECKS
    # ------------------------------------------------------------------
    n_all = len(df)
    n_adj = len(adj)
    n_profitable = int((df["return_ratio"] >= 1.0).sum())
    n_profitable_2x = int((df["return_ratio"] >= 2.0).sum())
    n_profitable_adj = int((adj["return_ratio"] >= 1.0).sum())

    # Q1 correlations (inflation-adjusted 2024 USD, n = 705)
    spearman_br, spearman_br_p = stats.spearmanr(adj["budget_adj_2024_usd"], adj["return_ratio"])
    pearson_br, pearson_br_p = stats.pearsonr(adj["budget_adj_2024_usd"], adj["return_ratio"])
    pearson_log_br, pearson_log_br_p = stats.pearsonr(
        np.log10(adj["budget_adj_2024_usd"]), np.log10(adj["return_ratio"])
    )
    spearman_bbo, spearman_bbo_p = stats.spearmanr(
        adj["budget_adj_2024_usd"], adj["box_office_adj_2024_usd"]
    )
    pearson_log_bbo, pearson_log_bbo_p = stats.pearsonr(
        np.log10(adj["budget_adj_2024_usd"]), np.log10(adj["box_office_adj_2024_usd"])
    )

    # Sensitivity checks (exclusions documented in Ex 4)
    no_low_b = adj[~adj["flag_low_budget_under_100k"]]
    sp_no_low_b, _ = stats.spearmanr(no_low_b["budget_adj_2024_usd"], no_low_b["return_ratio"])
    no_outliers = adj[
        (~adj["flag_extreme_high_return_gt_50x"]) & (~adj["flag_extreme_low_return_lt_0_05x"])
    ]
    sp_no_out, _ = stats.spearmanr(no_outliers["budget_adj_2024_usd"], no_outliers["return_ratio"])

    # Budget tiers (constant 2024 USD) for intuitive comparison alongside scatter
    bins = [0, 15e6, 50e6, 120e6, np.inf]
    labels = ["Under $15M", "$15M–$50M", "$50M–$120M", "Over $120M"]
    adj["budget_tier_2024"] = pd.cut(adj["budget_adj_2024_usd"], bins=bins, labels=labels, right=False)
    tier_summary = adj.groupby("budget_tier_2024", observed=True).agg(
        films=("film_qid", "count"),
        median_budget_2024_m=("budget_adj_2024_usd", lambda s: round(s.median() / 1e6, 2)),
        median_box_office_2024_m=("box_office_adj_2024_usd", lambda s: round(s.median() / 1e6, 2)),
        median_return=("return_ratio", lambda s: round(s.median(), 2)),
        mean_return=("return_ratio", lambda s: round(s.mean(), 2)),
        pct_at_least_2x=("return_ratio", lambda s: round((s >= 2.0).mean() * 100, 1)),
    )

    # ------------------------------------------------------------------
    # Q1 CSV (n = 705 films with inflation-adjusted 2024 USD)
    # ------------------------------------------------------------------
    q1 = adj[
        [
            "film_qid",
            "filmLabel",
            "year",
            "budget_usd",
            "box_office_usd",
            "budget_adj_2024_usd",
            "box_office_adj_2024_usd",
            "return_ratio",
            "follows_another_film",
            "budget_tier_2024",
            "flag_low_budget_under_100k",
            "flag_extreme_high_return_gt_50x",
            "flag_extreme_low_return_lt_0_05x",
        ]
    ].sort_values(["budget_adj_2024_usd", "year"])
    q1.to_csv(OUT_DIR / "q1.csv", index=False)

    # ------------------------------------------------------------------
    # Q2 CSV: Genres (exploded multi-label; genres with >= 30 films)
    # ------------------------------------------------------------------
    g_all = df.assign(genre=df["genres"].str.split("|")).explode("genre")
    g_adj = adj.assign(genre=adj["genres"].str.split("|")).explode("genre")

    q2_all = g_all.groupby("genre").agg(
        films=("film_qid", "count"),
        median_return=("return_ratio", "median"),
        mean_return=("return_ratio", "mean"),
        median_budget_nominal_m=("budget_usd", lambda s: s.median() / 1e6),
        median_box_office_nominal_m=("box_office_usd", lambda s: s.median() / 1e6),
    )
    q2_adj = g_adj.groupby("genre").agg(
        films_adj=("film_qid", "count"),
        median_budget_2024_m=("budget_adj_2024_usd", lambda s: s.median() / 1e6),
        median_box_office_2024_m=("box_office_adj_2024_usd", lambda s: s.median() / 1e6),
        median_return_adj_sample=("return_ratio", "median"),
    )
    q2 = q2_all.join(q2_adj, how="left")
    q2 = q2[q2["films"] >= 30].sort_values("median_return", ascending=False).round(2)
    q2.reset_index().to_csv(OUT_DIR / "q2.csv", index=False)

    # ------------------------------------------------------------------
    # Q3 CSV: Yearly trends 2000-2025 (keep 2025 row with NaN for adj!)
    # ------------------------------------------------------------------
    q3_nom = df.groupby("year").agg(
        films=("film_qid", "count"),
        median_budget_nominal_m=("budget_usd", lambda s: s.median() / 1e6),
        mean_budget_nominal_m=("budget_usd", lambda s: s.mean() / 1e6),
        median_box_office_nominal_m=("box_office_usd", lambda s: s.median() / 1e6),
        median_return=("return_ratio", "median"),
        mean_return=("return_ratio", "mean"),
    )
    q3_adj = adj.groupby("year").agg(
        median_budget_2024_m=("budget_adj_2024_usd", lambda s: s.median() / 1e6),
        mean_budget_2024_m=("budget_adj_2024_usd", lambda s: s.mean() / 1e6),
        median_box_office_2024_m=("box_office_adj_2024_usd", lambda s: s.median() / 1e6),
        mean_box_office_2024_m=("box_office_adj_2024_usd", lambda s: s.mean() / 1e6),
    )
    q3 = q3_nom.join(q3_adj, how="left").round(2)
    q3["low_sample_lt_15"] = q3["films"] < 15
    q3["missing_cpi"] = q3["median_budget_2024_m"].isna()
    q3.reset_index().to_csv(OUT_DIR / "q3.csv", index=False)

    # Decade summary (excluding 2025 only for constant-USD metrics)
    adj_dec = adj.copy()
    adj_dec["period"] = pd.cut(
        adj_dec["year"], bins=[1999, 2009, 2019, 2024], labels=["2000–2009", "2010–2019", "2020–2024"]
    )
    dec_summary = adj_dec.groupby("period", observed=True).agg(
        films=("film_qid", "count"),
        median_budget_2024_m=("budget_adj_2024_usd", lambda s: round(s.median() / 1e6, 2)),
        median_box_office_2024_m=("box_office_adj_2024_usd", lambda s: round(s.median() / 1e6, 2)),
        median_return=("return_ratio", lambda s: round(s.median(), 2)),
        mean_return=("return_ratio", lambda s: round(s.mean(), 2)),
    )

    # ------------------------------------------------------------------
    # Q4 CSV: Sequels / follow-ups (wdt:P155) vs. other films
    # ------------------------------------------------------------------
    df["group"] = df["follows_another_film"].map({0: "Other films", 1: "Follows another film (P155)"})
    adj["group"] = adj["follows_another_film"].map({0: "Other films", 1: "Follows another film (P155)"})

    q4_nom = df.groupby("group").agg(
        films=("film_qid", "count"),
        median_budget_nominal_m=("budget_usd", lambda s: s.median() / 1e6),
        median_box_office_nominal_m=("box_office_usd", lambda s: s.median() / 1e6),
        median_return=("return_ratio", "median"),
        mean_return=("return_ratio", "mean"),
        pct_at_least_2x=("return_ratio", lambda s: (s >= 2.0).mean() * 100),
    )
    q4_adj = adj.groupby("group").agg(
        films_adj=("film_qid", "count"),
        median_budget_2024_m=("budget_adj_2024_usd", lambda s: s.median() / 1e6),
        mean_budget_2024_m=("budget_adj_2024_usd", lambda s: s.mean() / 1e6),
        median_box_office_2024_m=("box_office_adj_2024_usd", lambda s: s.median() / 1e6),
        mean_box_office_2024_m=("box_office_adj_2024_usd", lambda s: s.mean() / 1e6),
        median_return_adj_sample=("return_ratio", "median"),
    )
    q4 = q4_nom.join(q4_adj).round(2)
    # Reorder so Other films comes first
    q4 = q4.reindex(["Other films", "Follows another film (P155)"])
    q4.reset_index().to_csv(OUT_DIR / "q4.csv", index=False)

    # Mann-Whitney U test (non-parametric, skewed returns) for Q4
    r_other = df.loc[df["follows_another_film"] == 0, "return_ratio"]
    r_seq = df.loc[df["follows_another_film"] == 1, "return_ratio"]
    u_stat, u_p = stats.mannwhitneyu(r_seq, r_other, alternative="two-sided")

    # Summary CSV of key scalar metrics for full traceability
    summary_rows = [
        ("n_films_clean_2000_2025", n_all),
        ("n_films_cpi_adjusted_2000_2024", n_adj),
        ("n_films_missing_cpi_2025", n_all - n_adj),
        ("median_budget_nominal_usd", round(df["budget_usd"].median(), 2)),
        ("mean_budget_nominal_usd", round(df["budget_usd"].mean(), 2)),
        ("median_budget_2024_usd", round(adj["budget_adj_2024_usd"].median(), 2)),
        ("mean_budget_2024_usd", round(adj["budget_adj_2024_usd"].mean(), 2)),
        ("median_box_office_nominal_usd", round(df["box_office_usd"].median(), 2)),
        ("median_box_office_2024_usd", round(adj["box_office_adj_2024_usd"].median(), 2)),
        ("median_return_all_709", round(df["return_ratio"].median(), 4)),
        ("mean_return_all_709", round(df["return_ratio"].mean(), 4)),
        ("median_return_adj_705", round(adj["return_ratio"].median(), 4)),
        ("mean_return_adj_705", round(adj["return_ratio"].mean(), 4)),
        ("pct_return_ge_1x_709", round(n_profitable / n_all * 100, 2)),
        ("pct_return_ge_2x_709", round(n_profitable_2x / n_all * 100, 2)),
        ("pct_return_ge_1x_705", round(n_profitable_adj / n_adj * 100, 2)),
        ("q1_spearman_adj_budget_vs_return", round(spearman_br, 4)),
        ("q1_spearman_adj_budget_vs_return_p", round(spearman_br_p, 4)),
        ("q1_pearson_adj_budget_vs_return", round(pearson_br, 4)),
        ("q1_pearson_log_budget_vs_log_return", round(pearson_log_br, 4)),
        ("q1_spearman_adj_budget_vs_adj_bo", round(spearman_bbo, 4)),
        ("q1_pearson_log_budget_vs_log_bo", round(pearson_log_bbo, 4)),
        ("q1_spearman_excl_low_budget_n702", round(sp_no_low_b, 4)),
        ("q1_spearman_excl_extreme_outliers_n699", round(sp_no_out, 4)),
        ("q4_mannwhitney_u", round(u_stat, 1)),
        ("q4_mannwhitney_p", float(f"{u_p:.4e}")),
        ("q4_median_return_ratio_seq_vs_other", round(r_seq.median() / r_other.median(), 4)),
        ("q4_n_follows_all", int(df["follows_another_film"].sum())),
        ("q4_n_other_all", int((df["follows_another_film"] == 0).sum())),
    ]
    pd.DataFrame(summary_rows, columns=["metric", "value"]).to_csv(OUT_DIR / "q_summary.csv", index=False)

    # ------------------------------------------------------------------
    # Print full reproducible report
    # ------------------------------------------------------------------
    print("=== PHASE 3 ANALYSIS REPORT ===")
    print(f"All clean films (2000-2025): {n_all} | CPI-adjusted (2000-2024): {n_adj} | Missing CPI (2025): {n_all - n_adj}")
    print(f"Nominal return ratio: median = {df['return_ratio'].median():.2f}x | mean = {df['return_ratio'].mean():.2f}x (skewed by outliers!)")
    print(f"  >= 1x gross/budget: {n_profitable}/{n_all} ({n_profitable/n_all*100:.1f}%)")
    print(f"  >= 2x gross/budget: {n_profitable_2x}/{n_all} ({n_profitable_2x/n_all*100:.1f}%)")
    print(f"2024-USD budget (n={n_adj}): median = ${adj['budget_adj_2024_usd'].median()/1e6:.2f}M | mean = ${adj['budget_adj_2024_usd'].mean()/1e6:.2f}M")
    print(f"2024-USD box office (n={n_adj}): median = ${adj['box_office_adj_2024_usd'].median()/1e6:.2f}M | mean = ${adj['box_office_adj_2024_usd'].mean()/1e6:.2f}M")
    print(f"Return ratio range (n={n_all}): min = {df['return_ratio'].min():.4f}x | max = {df['return_ratio'].max():.2f}x")
    print(f"Return ratio without Super Size Me (n={n_all-1}): median = {df[df['film_qid']!='Q738662']['return_ratio'].median():.2f}x | mean = {df[df['film_qid']!='Q738662']['return_ratio'].mean():.2f}x")

    print("\n--- Q1: BUDGET (2024 USD) VS RETURN & BOX OFFICE (n=705) ---")
    print(f"Spearman rho (budget vs return ratio): {spearman_br:.4f} (p = {spearman_br_p:.4f})")
    print(f"Pearson r (raw budget vs return):      {pearson_br:.4f} (p = {pearson_br_p:.4f})")
    print(f"Pearson r (log10 budget vs log10 ret): {pearson_log_br:.4f} (p = {pearson_log_br_p:.4f})")
    print(f"Spearman rho (budget vs box office):   {spearman_bbo:.4f} (p = {spearman_bbo_p:.2e})")
    print(f"Pearson r (log10 budget vs log10 BO):  {pearson_log_bbo:.4f} (p = {pearson_log_bbo_p:.2e})")
    print(f"Sensitivity excl. <$100k (n={len(no_low_b)}): rho = {sp_no_low_b:.4f}")
    print(f"Sensitivity excl. >50x & <0.05x (n={len(no_outliers)}): rho = {sp_no_out:.4f}")
    print("\nBudget tiers (2024 USD):")
    print(tier_summary.to_string())

    print("\n--- Q2: GENRES (>= 30 films, n_total=709; multi-label) ---")
    print(q2.to_string())

    print("\n--- Q3: YEARLY TRENDS (2000-2025) ---")
    print(q3.to_string())
    print("\nPeriod summary (2024 USD, 2000-2024):")
    print(dec_summary.to_string())

    print("\n--- Q4: FOLLOW-UPS (wdt:P155) VS OTHER FILMS ---")
    print(q4.to_string())
    print(f"Mann-Whitney U = {u_stat:.1f}, p = {u_p:.4e}")
    print(f"Ratio of medians (P155 / Other): {r_seq.median()/r_other.median():.2f}x (+{(r_seq.median()-r_other.median())/r_other.median()*100:.1f}%)")


if __name__ == "__main__":
    main()
