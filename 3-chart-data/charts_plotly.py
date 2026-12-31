"""
Phase 4: Publication-ready Plotly charts (Q1 budget tiers, Q2 genres, Q4 sequels/follow-ups).

Exports high-resolution PNG images via kaleido using the same WCAG-checked,
colour-blind-safe palette as charts_matplotlib.py.

Run from repository root:
  python3 3-chart-data/charts_plotly.py
"""

from pathlib import Path
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "3-chart-data"

INK = "#14213D"
SLATE = "#3D4C63"
BLUE = "#1E5AA8"
OCHRE = "#8A5A08"
GREY_BAR = "#5F6C7B"
GRID = "#E2E8F0"
FONT = "DejaVu Sans, Arial, sans-serif"


def apply_base_layout(fig, title: str, subtitle: str, footer: str, width=1100, height=620, bottom_margin=100, left_margin=75, right_margin=45, top_margin=118):
    fig.update_layout(
        template="plotly_white",
        width=width,
        height=height,
        font=dict(family=FONT, size=12, color=INK),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=left_margin, r=right_margin, t=top_margin, b=bottom_margin),
        title=dict(
            text=f"<b>{title}</b><br><span style='font-size:12.5px;color:{SLATE};font-weight:normal'>{subtitle}</span>",
            x=0.04,
            xanchor="left",
            y=0.95,
            yanchor="top",
            font=dict(size=18.5, color=INK),
        ),
    )
    fig.add_annotation(
        text=footer,
        xref="paper",
        yref="paper",
        x=0.0,
        y=-0.165,
        showarrow=False,
        xanchor="left",
        yanchor="top",
        font=dict(size=10.2, color=SLATE),
    )


def make_q1_tiers() -> None:
    q1 = pd.read_csv(DATA_DIR / "q1.csv")
    tier_order = ["Under $15M", "$15M–$50M", "$50M–$120M", "Over $120M"]
    t = q1.groupby("budget_tier_2024", observed=True).agg(
        films=("film_qid", "count"),
        median_return=("return_ratio", "median"),
        mean_return=("return_ratio", "mean"),
        pct_2x=("return_ratio", lambda s: (s >= 2.0).mean() * 100),
    ).reindex(tier_order).reset_index()
    t["label"] = [f"{lbl}<br>(n={n})" for lbl, n in zip(t["budget_tier_2024"], t["films"])]

    fig = make_subplots(
        rows=1,
        cols=2,
        horizontal_spacing=0.14,
        subplot_titles=("Return multiple: median vs. mean (skew)", "Hit rate: share reaching ≥ 2× gross/budget"),
    )

    fig.add_trace(
        go.Bar(
            name="Median return",
            x=t["label"],
            y=t["median_return"],
            marker_color=BLUE,
            text=[f"{v:.2f}×" for v in t["median_return"]],
            textposition="outside",
            textfont=dict(size=11.5, color=INK),
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            name="Mean return (outlier-sensitive)",
            x=t["label"],
            y=t["mean_return"],
            marker_color=OCHRE,
            text=[f"{v:.2f}×" for v in t["mean_return"]],
            textposition="outside",
            textfont=dict(size=11.5, color=INK),
        ),
        row=1,
        col=1,
    )

    bar_colors = [GREY_BAR, GREY_BAR, GREY_BAR, BLUE]
    fig.add_trace(
        go.Bar(
            name="Share ≥ 2×",
            x=t["label"],
            y=t["pct_2x"],
            marker_color=bar_colors,
            showlegend=False,
            text=[f"{v:.1f}%" for v in t["pct_2x"]],
            textposition="outside",
            textfont=dict(size=12, color=INK),
        ),
        row=1,
        col=2,
    )

    fig.update_layout(
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.07, xanchor="left", x=0.0, font=dict(size=11.5)),
    )
    fig.update_yaxes(range=[0, 11.4], ticksuffix="×", gridcolor=GRID, title_text="Box office ÷ budget", row=1, col=1)
    fig.update_yaxes(range=[0, 96], ticksuffix="%", gridcolor=GRID, title_text="Films reaching ≥ 2× (%)", row=1, col=2)
    fig.update_xaxes(showgrid=False, tickfont=dict(size=11, color=SLATE))
    fig.update_annotations(font=dict(size=13, color=INK))

    apply_base_layout(
        fig,
        "Low-budget films chase rare hits; $120M+ films clear 2× most often",
        "Constant 2024 USD budget tiers (n = 705 films, 2000–2024). Separate y-axes start at zero; no dual-axis overlay.",
        "Data: Wikidata (CC0 1.0); World Bank US CPI FP.CPI.TOTL (CC BY 4.0), own calculation. Tool: Plotly 6.7.0. Note: 4 films from 2025 excluded (missing CPI).",
        height=640,
        top_margin=145,
        bottom_margin=115,
    )
    out = DATA_DIR / "q1_tiers.png"
    fig.write_image(str(out), scale=2)
    print("Saved", out)


def make_q2_genres() -> None:
    q2 = pd.read_csv(DATA_DIR / "q2.csv")
    overall_median = pd.read_csv(DATA_DIR / "q_summary.csv").set_index("metric")["value"]["median_return_all_709"]
    q2["label"] = [f"{g} (n={int(n)})" for g, n in zip(q2["genre"], q2["films"])]

    colors = [BLUE if i == 0 else (OCHRE if i in (1, 2, 3) else GREY_BAR) for i in range(len(q2))]
    # Simpler single-purpose highlight: top 3 highlighted in blue, rest neutral slate grey
    colors = [BLUE if i < 3 else GREY_BAR for i in range(len(q2))]

    fig = go.Figure(
        go.Bar(
            x=q2["median_return"],
            y=q2["label"],
            orientation="h",
            marker_color=colors,
            text=[f"{v:.2f}×" for v in q2["median_return"]],
            textposition="outside",
            textfont=dict(size=11.5, color=INK),
        )
    )
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(size=11.5, color=INK))
    fig.update_xaxes(range=[0, 5.1], ticksuffix="×", gridcolor=GRID, title_text="Median box office ÷ budget")

    # Vertical dashed reference line at overall median (drawn BELOW text/bars)
    fig.add_vline(x=overall_median, line_width=1.4, line_dash="dash", line_color=OCHRE, layer="below")
    fig.add_annotation(
        x=overall_median,
        y=1.015,
        yref="paper",
        text=f"All films median: {overall_median:.2f}×",
        showarrow=False,
        font=dict(size=11, color=OCHRE),
        xanchor="center",
        yanchor="bottom",
    )

    apply_base_layout(
        fig,
        "Romance, mystery, and crime thriller lead median returns per dollar",
        "18 Wikidata genres with ≥ 30 films (n = 709 total; 657/709 films belong to multiple genres). Top 3 highlighted in blue.",
        "Data: Wikidata (CC0 1.0). Tool: Plotly 6.7.0. Note: genres overlap (multi-label); a single film counts in each listed genre.",
        width=1100,
        height=690,
        left_margin=215,
        right_margin=55,
        top_margin=128,
        bottom_margin=105,
    )
    # Adjust footer x so it aligns nicely with left edge of paper rather than plot
    fig.layout.annotations[-1].update(xref="paper", x=-0.22, y=-0.135)
    out = DATA_DIR / "q2_genres.png"
    fig.write_image(str(out), scale=2)
    print("Saved", out)


def make_q4_sequels() -> None:
    q4 = pd.read_csv(DATA_DIR / "q4.csv")
    summary = pd.read_csv(DATA_DIR / "q_summary.csv").set_index("metric")["value"]
    u_p = summary["q4_mannwhitney_p"]
    labels = [
        f"Other films<br>(n={int(r['films'])}, med. ${r['median_budget_2024_m']:.0f}M*)"
        if "Other" in r["group"]
        else f"Follows another film (P155)<br>(n={int(r['films'])}, med. ${r['median_budget_2024_m']:.0f}M*)"
        for _, r in q4.iterrows()
    ]

    fig = make_subplots(
        rows=1,
        cols=2,
        horizontal_spacing=0.14,
        subplot_titles=("Median vs. mean return multiple", "Share reaching ≥ 2× gross/budget"),
    )

    fig.add_trace(
        go.Bar(
            name="Median return",
            x=labels,
            y=q4["median_return"],
            marker_color=BLUE,
            text=[f"{v:.2f}×" for v in q4["median_return"]],
            textposition="outside",
            textfont=dict(size=12.5, color=INK),
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            name="Mean return (outlier-sensitive)",
            x=labels,
            y=q4["mean_return"],
            marker_color=OCHRE,
            text=[f"{v:.2f}×" for v in q4["mean_return"]],
            textposition="outside",
            textfont=dict(size=12.5, color=INK),
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            name="Share ≥ 2×",
            x=labels,
            y=q4["pct_at_least_2x"],
            marker_color=[GREY_BAR, BLUE],
            showlegend=False,
            text=[f"{v:.1f}%" for v in q4["pct_at_least_2x"]],
            textposition="outside",
            textfont=dict(size=12.5, color=INK),
        ),
        row=1,
        col=2,
    )

    fig.update_layout(
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.07, xanchor="left", x=0.0, font=dict(size=11.5)),
    )
    fig.update_yaxes(range=[0, 5.9], ticksuffix="×", gridcolor=GRID, title_text="Box office ÷ budget", row=1, col=1)
    fig.update_yaxes(range=[0, 100], ticksuffix="%", gridcolor=GRID, title_text="Films reaching ≥ 2× (%)", row=1, col=2)
    fig.update_xaxes(showgrid=False, tickfont=dict(size=11.2, color=INK))
    fig.update_annotations(font=dict(size=13, color=INK))

    apply_base_layout(
        fig,
        "Follow-ups beat other films on median return — outliers invert the mean",
        f"Wikidata wdt:P155 proxy (n = 709 films, 2000–2025). Median gap +39% (Mann–Whitney U, p = {u_p:.2e}). *2024-USD median budgets (n = 705).",
        "Data: Wikidata (CC0 1.0); World Bank US CPI FP.CPI.TOTL (CC BY 4.0) for budgets only. Tool: Plotly 6.7.0. Note: P155 omits unlinked sequels/remakes.",
        height=620,
        top_margin=145,
        bottom_margin=118,
    )
    out = DATA_DIR / "q4_sequels.png"
    fig.write_image(str(out), scale=2)
    print("Saved", out)


if __name__ == "__main__":
    make_q1_tiers()
    make_q2_genres()
    make_q4_sequels()
