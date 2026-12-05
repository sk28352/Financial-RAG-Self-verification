"""
Poster-sized versions of the sector trend figures from plot_trend_scan.py.

Same style and markers (reported, derived Q4, flagged break, later restated,
question window), but only the 8 study companies and larger fonts, so they stay
readable when placed on the 40" x 27" poster.

Run from the repo root:
    python scripts/plot_poster_trends.py
Saves results/figures/poster_trends_semiconductors.png and poster_trends_healthcare.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

IN_PATH = Path("results/exploration/trend_scan.csv")
FIG_DIR = Path("results/figures")
START = pd.Timestamp("2019-01-01")
WINDOW_START = pd.Timestamp("2025-01-01")
SECTORS = {
    "semiconductors": ["AMD", "INTC", "QCOM", "MU"],
    "healthcare": ["CVS", "MRK", "JNJ", "MRNA"],
}
plt.rcParams.update({"font.size": 11})


def plot_sector(df, sector, tickers):
    fig, axes = plt.subplots(len(tickers), 2, figsize=(9, 1.8 * len(tickers) + 0.6), squeeze=False)
    for i, ticker in enumerate(tickers):
        for j, metric in enumerate(["revenue", "net_income"]):
            ax = axes[i, j]
            s = df[(df["ticker"] == ticker) & (df["metric"] == metric) & (df["end"] >= START)].sort_values("end")
            vals = s["val"] / 1e9
            ax.axvspan(WINDOW_START, s["end"].max() + pd.Timedelta(days=30), color="#fff4d6")
            ax.axhline(0, color="grey", linewidth=0.6)
            ax.plot(s["end"], vals, color="#3182bd", linewidth=1.5)
            reported = ~s["derived_q4"].astype(bool)
            ax.scatter(s["end"][reported], vals[reported], color="#3182bd", s=16, zorder=3)
            ax.scatter(s["end"][~reported], vals[~reported], facecolors="white", edgecolors="#3182bd", s=22, zorder=3)
            if "restated" in s:
                r = s["restated"].astype(bool)
                ax.scatter(s["end"][r], vals[r], facecolors="none", edgecolors="#ff7f0e", marker="s", s=50, zorder=4)
            flagged = s["is_break"].astype(bool) & (s["end"] >= WINDOW_START)
            ax.scatter(s["end"][flagged], vals[flagged], color="#d62728", marker="x", s=55, linewidths=2, zorder=5)
            label = "Revenue" if metric == "revenue" else "Net income"
            ax.set_title(f"{ticker} — {label} ($B)", fontsize=12)
            ax.tick_params(labelsize=10)
    fig.legend(
        handles=[
            plt.Line2D([], [], color="#3182bd", marker="o", linestyle="", label="Reported"),
            plt.Line2D([], [], markerfacecolor="white", markeredgecolor="#3182bd", marker="o", linestyle="", label="Derived Q4"),
            plt.Line2D([], [], color="#d62728", marker="x", linestyle="", markersize=8, mew=2, label="Flagged break"),
            plt.Line2D([], [], markerfacecolor="none", markeredgecolor="#ff7f0e", marker="s", linestyle="", label="Later restated"),
            Patch(color="#fff4d6", label="Question window (2025+)"),
        ],
        loc="upper center", ncol=5, fontsize=10, bbox_to_anchor=(0.5, 1.0), frameon=False,
    )
    fig.suptitle(f"{sector.capitalize()}: quarterly results", y=1.035, fontsize=14)
    fig.tight_layout(rect=(0, 0, 1, 0.955))
    out = FIG_DIR / f"poster_trends_{sector}.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(IN_PATH, parse_dates=["start", "end"])
    for sector, tickers in SECTORS.items():
        print("saved", plot_sector(df, sector, tickers))


if __name__ == "__main__":
    main()