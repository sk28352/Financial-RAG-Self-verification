"""
Visual data audit for the XBRL trend scan.

Reads results/exploration/trend_scan.csv (made by scan_trend_breaks.py) and produces:
  1. A coverage heatmap: which company-quarters are reported, derived (Q4), or missing.
  2. Trend panels per sector: revenue and net income over time, with derived Q4
     values and flagged trend breaks marked.
  3. A printed data-quality report: gaps, derived values, and undefined YoY growth.

Run from the repo root:
    python scripts/plot_trend_scan.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save figures to files without opening windows
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

IN_PATH = Path("results/exploration/trend_scan.csv")
FIG_DIR = Path("results/figures")
HISTORY_START = "2019Q1"  # earliest calendar quarter shown in plots (pre-COVID baseline)
WINDOW_START = pd.Timestamp("2025-01-01")  # same window as the scan script


def load():
    df = pd.read_csv(IN_PATH, parse_dates=["start", "end"])
    # Companies have different fiscal calendars, so map each quarter to a calendar
    # quarter for side-by-side comparison. Using the period's midpoint (not its end
    # date) avoids mislabeling quarters that end a few days into the next month.
    midpoint = df["start"] + (df["end"] - df["start"]) / 2
    df["cal_q"] = midpoint.dt.to_period("Q")
    return df


def plot_coverage(df):
    """Heatmap: 2 = reported, 1 = derived Q4, 0 = missing."""
    df = df[df["cal_q"] >= pd.Period(HISTORY_START, "Q")]
    quarters = pd.period_range(HISTORY_START, df["cal_q"].max(), freq="Q")
    rows = df[["ticker", "metric"]].drop_duplicates().sort_values(["metric", "ticker"])

    grid = np.zeros((len(rows), len(quarters)))
    for i, (ticker, metric) in enumerate(rows.itertuples(index=False)):
        sub = df[(df["ticker"] == ticker) & (df["metric"] == metric)]
        for _, r in sub.iterrows():
            j = quarters.get_loc(r["cal_q"])
            grid[i, j] = 1 if r["derived_q4"] else 2

    fig, ax = plt.subplots(figsize=(16, 0.35 * len(rows) + 1.5))
    cmap = ListedColormap(["#f2c6c2", "#9ecae1", "#3182bd"])
    ax.imshow(grid, cmap=cmap, vmin=0, vmax=2, aspect="auto")
    ax.set_xticks(range(len(quarters)))
    ax.set_xticklabels([str(q) for q in quarters], rotation=45, ha="right", fontsize=8)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([f"{t}  {m}" for t, m in rows.itertuples(index=False)], fontsize=8)
    ax.set_title("XBRL coverage by calendar quarter")
    ax.legend(
        handles=[
            Patch(color="#3182bd", label="Reported in filing"),
            Patch(color="#9ecae1", label="Derived Q4 (annual minus 9 months)"),
            Patch(color="#f2c6c2", label="Missing"),
        ],
        loc="upper left",
        bbox_to_anchor=(1.01, 1),
        fontsize=8,
    )
    fig.tight_layout()
    out = FIG_DIR / "coverage_heatmap.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


def plot_sector_trends(df, sector):
    """One row per company: revenue (left) and net income (right), in $ billions."""
    sub = df[df["sector"] == sector]
    tickers = sorted(sub["ticker"].unique())
    fig, axes = plt.subplots(len(tickers), 2, figsize=(14, 2.4 * len(tickers)), squeeze=False)

    for i, ticker in enumerate(tickers):
        for j, metric in enumerate(["revenue", "net_income"]):
            ax = axes[i, j]
            s = sub[(sub["ticker"] == ticker) & (sub["metric"] == metric)].sort_values("end")
            s = s[s["cal_q"] >= pd.Period(HISTORY_START, "Q")]
            vals = s["val"] / 1e9

            ax.axvspan(WINDOW_START, s["end"].max() + pd.Timedelta(days=30), color="#fff4d6")
            ax.axhline(0, color="grey", linewidth=0.6)
            ax.plot(s["end"], vals, color="#3182bd", linewidth=1.2)

            reported = ~s["derived_q4"]
            ax.scatter(s["end"][reported], vals[reported], color="#3182bd", s=14, zorder=3)
            ax.scatter(
                s["end"][~reported], vals[~reported],
                facecolors="white", edgecolors="#3182bd", s=22, zorder=3,
            )
            if "restated" in s.columns:
                restated = s["restated"].astype(bool)
                ax.scatter(
                    s["end"][restated], vals[restated],
                    facecolors="none", edgecolors="#ff7f0e", marker="s", s=60, zorder=4,
                )
            flagged = s["is_break"] & (s["end"] >= WINDOW_START)
            ax.scatter(
                s["end"][flagged], vals[flagged],
                color="#d62728", marker="x", s=45, zorder=4,
            )

            label = "Revenue" if metric == "revenue" else "Net income"
            ax.set_title(f"{ticker} — {label} ($B)", fontsize=9)
            ax.tick_params(labelsize=7)

    fig.legend(
        handles=[
            plt.Line2D([], [], color="#3182bd", marker="o", linestyle="", label="Reported"),
            plt.Line2D([], [], markerfacecolor="white", markeredgecolor="#3182bd",
                       marker="o", linestyle="", label="Derived Q4"),
            plt.Line2D([], [], color="#d62728", marker="x", linestyle="", label="Flagged break"),
            plt.Line2D([], [], markerfacecolor="none", markeredgecolor="#ff7f0e",
                       marker="s", linestyle="", label="Later restated"),
            Patch(color="#fff4d6", label="Question window (2025+)"),
        ],
        loc="upper center", ncol=5, fontsize=8, bbox_to_anchor=(0.5, 1.0),
    )
    fig.suptitle(f"{sector.capitalize()}: quarterly results", y=1.02, fontsize=11)
    fig.tight_layout()
    out = FIG_DIR / f"trends_{sector}.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return out


def quality_report(df):
    """Print gaps, derived values, and undefined YoY growth per company and metric."""
    print(f"=== Data-quality report ({HISTORY_START} onward) ===")
    df = df[df["cal_q"] >= pd.Period(HISTORY_START, "Q")]
    last_q = df["cal_q"].max()
    expected = pd.period_range(HISTORY_START, last_q, freq="Q")
    for (ticker, metric), s in df.groupby(["ticker", "metric"]):
        present = set(s["cal_q"])
        # Allow the most recent quarter to be missing: some companies haven't filed it yet.
        missing = [str(q) for q in expected if q not in present and q != last_q]
        undefined_yoy = s[s["yoy_pct"].isna() & (s["end"] >= WINDOW_START)]
        restated_window = int(s.loc[s["end"] >= WINDOW_START, "restated"].sum()) if "restated" in s.columns else 0
        print(
            f"{ticker:5} {metric:10}  quarters={len(s):2}  derived_q4={int(s['derived_q4'].sum())}  "
            f"missing={missing if missing else 'none'}  "
            f"undefined YoY in window={len(undefined_yoy)}  restated in window={restated_window}"
        )
        if "tag" in s.columns and s["tag"].nunique() > 1:
            spans = s.groupby("tag")["cal_q"].agg(["min", "max"])
            for tag, row in spans.iterrows():
                print(f"      tag {tag}: {row['min']} to {row['max']}")
    print(
        "\nNote: undefined YoY means last year's value was zero or negative, so a "
        "percentage change isn't meaningful. That is a property of the data, not a gap."
    )


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    df = load()
    quality_report(df)
    paths = [plot_coverage(df)]
    for sector in sorted(df["sector"].unique()):
        paths.append(plot_sector_trends(df, sector))
    print("\nFigures saved:")
    for p in paths:
        print(" ", p)


if __name__ == "__main__":
    main()