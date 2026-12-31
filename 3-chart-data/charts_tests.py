"""
Phase 4 (Exercise 7): Generate documented design sketch & dropped exploratory chart tests.

Outputs to 3-chart-data/tests/:
  - 01-layout-sketch.svg          (initial wireframe plan before coding final charts)
  - 02-test-q1-linear-scatter.png (matplotlib — DROPPED: extreme skew compresses data)
  - 03-test-q2-pie-chart.png      (Plotly — DROPPED: 18 overlapping genres fail pie rules)
  - 04-test-q3-dual-axis.png      (matplotlib — DROPPED: dual y-axis violates M8.01 rules)

Run from repository root:
  python3 3-chart-data/charts_tests.py
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "3-chart-data"
TESTS_DIR = DATA_DIR / "tests"
TESTS_DIR.mkdir(parents=True, exist_ok=True)


def make_sketch_svg() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520">
  <rect width="900" height="520" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
  <text x="30" y="38" font-family="DejaVu Sans, sans-serif" font-size="16" font-weight="bold" fill="#14213D">Initial Layout Sketch — Film Budgets vs. Box Office Visual Story (Exercise 7)</text>
  <line x1="30" y1="52" x2="870" y2="52" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Box 1: Q1 Scatter -->
  <rect x="30" y="74" width="265" height="190" fill="#F8FAFC" stroke="#1E5AA8" stroke-width="2" rx="6"/>
  <text x="45" y="98" font-family="DejaVu Sans, sans-serif" font-size="12" font-weight="bold" fill="#1E5AA8">1. Q1 Scatter (matplotlib)</text>
  <line x1="65" y1="225" x2="270" y2="225" stroke="#5F6C7B" stroke-width="1.5"/>
  <line x1="65" y1="115" x2="65" y2="225" stroke="#5F6C7B" stroke-width="1.5"/>
  <line x1="65" y1="175" x2="270" y2="175" stroke="#5F6C7B" stroke-dasharray="4 3" stroke-width="1"/>
  <circle cx="95" cy="180" r="3" fill="#1E5AA8"/><circle cx="130" cy="160" r="3" fill="#1E5AA8"/>
  <circle cx="165" cy="195" r="3" fill="#1E5AA8"/><circle cx="205" cy="155" r="3" fill="#1E5AA8"/>
  <circle cx="240" cy="168" r="3" fill="#1E5AA8"/><polygon points="88,125 94,131 88,137 82,131" fill="#8A5A08"/>
  <text x="45" y="250" font-family="DejaVu Sans, sans-serif" font-size="10.5" fill="#3D4C63">Log-log axes + 1x ref + outlier shapes</text>

  <!-- Box 2: Q1 Tiers -->
  <rect x="318" y="74" width="265" height="190" fill="#F8FAFC" stroke="#1E5AA8" stroke-width="2" rx="6"/>
  <text x="333" y="98" font-family="DejaVu Sans, sans-serif" font-size="12" font-weight="bold" fill="#1E5AA8">2. Q1 Tiers (Plotly, 2 panels)</text>
  <rect x="345" y="185" width="16" height="40" fill="#1E5AA8"/><rect x="364" y="130" width="16" height="95" fill="#8A5A08"/>
  <rect x="395" y="175" width="16" height="50" fill="#1E5AA8"/><rect x="414" y="160" width="16" height="65" fill="#8A5A08"/>
  <line x1="455" y1="115" x2="455" y2="230" stroke="#CBD5E1" stroke-width="1"/>
  <rect x="475" y="168" width="18" height="57" fill="#5F6C7B"/><rect x="505" y="145" width="18" height="80" fill="#1E5AA8"/>
  <text x="333" y="250" font-family="DejaVu Sans, sans-serif" font-size="10.5" fill="#3D4C63">Left: Median vs Mean | Right: &gt;=2x hit %</text>

  <!-- Box 3: Q2 Genres -->
  <rect x="606" y="74" width="264" height="190" fill="#F8FAFC" stroke="#1E5AA8" stroke-width="2" rx="6"/>
  <text x="621" y="98" font-family="DejaVu Sans, sans-serif" font-size="12" font-weight="bold" fill="#1E5AA8">3. Q2 Genres (Plotly, h-bars)</text>
  <rect x="680" y="118" width="165" height="14" fill="#1E5AA8"/>
  <rect x="680" y="138" width="145" height="14" fill="#1E5AA8"/>
  <rect x="680" y="158" width="130" height="14" fill="#1E5AA8"/>
  <rect x="680" y="178" width="118" height="14" fill="#5F6C7B"/>
  <rect x="680" y="198" width="102" height="14" fill="#5F6C7B"/>
  <line x1="790" y1="112" x2="790" y2="222" stroke="#8A5A08" stroke-dasharray="4 2" stroke-width="1.5"/>
  <text x="621" y="250" font-family="DejaVu Sans, sans-serif" font-size="10.5" fill="#3D4C63">Sorted bars from 0 + overall median line</text>

  <!-- Box 4: Q3 Budgets -->
  <rect x="30" y="290" width="265" height="190" fill="#F8FAFC" stroke="#1E5AA8" stroke-width="2" rx="6"/>
  <text x="45" y="314" font-family="DejaVu Sans, sans-serif" font-size="12" font-weight="bold" fill="#1E5AA8">4. Q3 Budgets 2024$ (matplotlib)</text>
  <rect x="235" y="330" width="38" height="110" fill="#EDF2F7"/>
  <polyline points="55,405 90,375 125,392 160,348 195,382 225,360" fill="none" stroke="#1E5AA8" stroke-width="2"/>
  <circle cx="225" cy="360" r="4" fill="#FFFFFF" stroke="#1E5AA8" stroke-width="1.5"/>
  <text x="238" y="390" font-family="DejaVu Sans, sans-serif" font-size="9" fill="#3D4C63">2025</text>
  <text x="45" y="466" font-family="DejaVu Sans, sans-serif" font-size="10.5" fill="#3D4C63">Hollow n&lt;15 + shaded missing 2025 CPI</text>

  <!-- Box 5: Q3 Returns -->
  <rect x="318" y="290" width="265" height="190" fill="#F8FAFC" stroke="#1E5AA8" stroke-width="2" rx="6"/>
  <text x="333" y="314" font-family="DejaVu Sans, sans-serif" font-size="12" font-weight="bold" fill="#1E5AA8">5. Q3 Returns (matplotlib)</text>
  <polyline points="345,400 385,385 425,355 465,368 505,425 545,390" fill="none" stroke="#1E5AA8" stroke-width="2"/>
  <circle cx="505" cy="425" r="4" fill="#FFFFFF" stroke="#1E5AA8" stroke-width="1.5"/>
  <text x="333" y="466" font-family="DejaVu Sans, sans-serif" font-size="10.5" fill="#3D4C63">Separate panel (no dual axis!) + 2025 OK</text>

  <!-- Box 6: Q4 Follow-ups -->
  <rect x="606" y="290" width="264" height="190" fill="#F8FAFC" stroke="#1E5AA8" stroke-width="2" rx="6"/>
  <text x="621" y="314" font-family="DejaVu Sans, sans-serif" font-size="12" font-weight="bold" fill="#1E5AA8">6. Q4 Follow-ups (Plotly, 2p)</text>
  <rect x="640" y="390" width="24" height="50" fill="#1E5AA8"/><rect x="668" y="355" width="24" height="85" fill="#8A5A08"/>
  <rect x="710" y="370" width="24" height="70" fill="#1E5AA8"/><rect x="738" y="362" width="24" height="78" fill="#8A5A08"/>
  <rect x="795" y="380" width="22" height="60" fill="#5F6C7B"/><rect x="825" y="352" width="22" height="88" fill="#1E5AA8"/>
  <text x="621" y="466" font-family="DejaVu Sans, sans-serif" font-size="10.5" fill="#3D4C63">Shows mean/median reversal + hit %</text>

  <text x="30" y="504" font-family="DejaVu Sans, sans-serif" font-size="10" fill="#5F6C7B">Palette rule: Navy Blue (#1E5AA8) + Ochre (#8A5A08) + Slate Grey (#5F6C7B) on white — no red/green. Kept consistent across all 6 slides.</text>
</svg>"""
    out = TESTS_DIR / "01-layout-sketch.svg"
    out.write_text(svg, encoding="utf-8")
    print("Saved", out)


def make_dropped_linear_scatter() -> None:
    q1 = pd.read_csv(DATA_DIR / "q1.csv")
    plt.figure(figsize=(8.5, 5.0))
    plt.scatter(q1["budget_adj_2024_usd"] / 1e6, q1["return_ratio"], s=14, alpha=0.5, color="#1E5AA8")
    plt.title("TEST (DROPPED): Q1 linear axes — skewed outlier crushes main distribution")
    plt.xlabel("Budget (million 2024 USD, linear)")
    plt.ylabel("Return multiple (linear)")
    plt.tight_layout()
    out = TESTS_DIR / "02-test-q1-linear-scatter.png"
    plt.savefig(out, dpi=150)
    plt.close()
    print("Saved", out)


def make_dropped_pie_genres() -> None:
    q2 = pd.read_csv(DATA_DIR / "q2.csv")
    fig = px.pie(
        q2,
        values="films",
        names="genre",
        title="TEST (DROPPED): Q2 pie chart — 18 overlapping genres do not form a 100% whole",
    )
    out = TESTS_DIR / "03-test-q2-pie-chart.png"
    fig.write_image(str(out), width=850, height=520, scale=1.5)
    print("Saved", out)


def make_dropped_dual_axis() -> None:
    q3 = pd.read_csv(DATA_DIR / "q3.csv").dropna(subset=["median_budget_2024_m"])
    fig, ax1 = plt.subplots(figsize=(8.5, 5.0))
    ax2 = ax1.twinx()
    ax1.plot(q3["year"], q3["median_budget_2024_m"], color="#1E5AA8", marker="o", label="Budget (2024$)")
    ax2.plot(q3["year"], q3["median_return"], color="#8A5A08", marker="s", label="Return ratio")
    ax1.set_xlabel("Release year")
    ax1.set_ylabel("Median budget (M 2024 USD)", color="#1E5AA8")
    ax2.set_ylabel("Median return multiple", color="#8A5A08")
    plt.title("TEST (DROPPED): Q3 dual y-axis — violates Module 8.01 honest-axes rule")
    fig.tight_layout()
    out = TESTS_DIR / "04-test-q3-dual-axis.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_sketch_svg()
    make_dropped_linear_scatter()
    make_dropped_pie_genres()
    make_dropped_dual_axis()
