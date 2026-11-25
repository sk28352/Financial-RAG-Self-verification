"""
Scan SEC XBRL data for quarterly trend breaks.

For each candidate company, this script:
  1. Downloads its XBRL "company facts" from SEC EDGAR (cached in data/raw/xbrl/).
  2. Builds a clean quarterly series for revenue and net income,
     deriving Q4 from the annual figure minus the first nine months.
  3. Computes year-over-year (YoY) growth for each quarter and flags quarters
     where growth breaks sharply from its recent trend.

Flagged quarters are candidates for contradictory-evidence questions.
The full history (back to ~2009) is computed and saved; WINDOW_START only limits
which breaks are summarized, since questions must come from recent quarters.
YoY growth is used instead of quarter-over-quarter growth because QoQ changes
are dominated by seasonality (e.g., holiday quarters), which a model can predict.

Run from the repo root:
    python scripts/scan_trend_breaks.py
"""

import json
import os
import time
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

# ---------------------------------------------------------------- Settings
TICKERS = {
    "semiconductors": ["INTC", "AMD", "MU", "NVDA", "QCOM"],
    "healthcare": ["PFE", "MRNA", "CVS", "JNJ", "MRK"],
}
WINDOW_START = pd.Timestamp("2025-01-01")  # only flag quarters ending on/after this date
BREAK_THRESHOLD_PP = 20.0  # YoY growth swing (percentage points) that counts as a break
LOOKBACK = 3  # number of prior quarters whose YoY growth defines the "trend"

REVENUE_TAGS = [
    "Revenues",
    "RevenueFromContractWithCustomerExcludingAssessedTax",
    "RevenueFromContractWithCustomerIncludingAssessedTax",
    "SalesRevenueNet",
]
NET_INCOME_TAGS = ["NetIncomeLoss"]

RAW_DIR = Path("data/raw/xbrl")
OUT_DIR = Path("results/exploration")


# ---------------------------------------------------------------- Download
def get_headers():
    """SEC requires a User-Agent with your name and email on every request."""
    load_dotenv()
    user_agent = os.getenv("SEC_USER_AGENT")
    if not user_agent:
        raise SystemExit("SEC_USER_AGENT is missing from your .env file.")
    return {"User-Agent": user_agent}


def load_ticker_map(headers):
    """Map tickers (e.g., 'INTC') to 10-digit SEC CIK numbers."""
    cache = RAW_DIR / "company_tickers.json"
    if not cache.exists():
        response = requests.get(
            "https://www.sec.gov/files/company_tickers.json", headers=headers, timeout=30
        )
        response.raise_for_status()
        cache.write_text(response.text, encoding="utf-8")
    data = json.loads(cache.read_text(encoding="utf-8"))
    return {row["ticker"]: str(row["cik_str"]).zfill(10) for row in data.values()}


def load_company_facts(cik, headers):
    """Download (or load from cache) all XBRL facts a company has reported."""
    cache = RAW_DIR / f"CIK{cik}.json"
    if not cache.exists():
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
        response = requests.get(url, headers=headers, timeout=60)
        response.raise_for_status()
        cache.write_text(response.text, encoding="utf-8")
        time.sleep(0.2)  # stay well under SEC's rate limit
    return json.loads(cache.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- Build quarterly series
def collect_entries(facts, tags):
    """Combine every candidate tag into one table.

    Companies switch tags over time (e.g., Pfizer and Moderna changed revenue tags
    around 2022), so using a single tag leaves gaps in older years. When several tags
    report the same period, the tag the company used most recently wins. The tag
    behind every value is kept so it can be audited.
    """
    us_gaap = facts.get("facts", {}).get("us-gaap", {})
    frames = []
    for tag in tags:
        entries = us_gaap.get(tag, {}).get("units", {}).get("USD")
        if not entries:
            continue
        df = pd.DataFrame(entries)
        if "start" not in df.columns:
            continue
        df["tag"] = tag
        frames.append(df)
    if not frames:
        return None, None
    combined = pd.concat(frames, ignore_index=True)
    by_recency = combined.groupby("tag")["end"].max().sort_values(ascending=False)
    combined["tag_rank"] = combined["tag"].map({t: i for i, t in enumerate(by_recency.index)})
    return list(by_recency.index), combined


def check_tag_overlap(entries):
    """For periods reported under more than one tag, compare the values.

    If the tags agree in every overlapping period, stitching them together is safe.
    Returns (number of overlapping periods, list of periods where values differ by >0.5%).
    """
    df = entries[entries["form"].isin(["10-Q", "10-K"])].dropna(subset=["start"]).copy()
    # One value per period per tag: the most recently filed.
    df = df.sort_values("filed").drop_duplicates(subset=["start", "end", "tag"], keep="last")
    overlaps, mismatches = 0, []
    for (start, end), group in df.groupby(["start", "end"]):
        if group["tag"].nunique() < 2:
            continue
        overlaps += 1
        preferred = group.sort_values("tag_rank").iloc[0]
        for _, other in group[group["tag"] != preferred["tag"]].iterrows():
            base = abs(preferred["val"]) or 1
            diff_pct = 100 * abs(preferred["val"] - other["val"]) / base
            if diff_pct > 0.5:
                mismatches.append(
                    f"{start} to {end}: {preferred['tag']}={preferred['val'] / 1e6:,.0f}M vs "
                    f"{other['tag']}={other['val'] / 1e6:,.0f}M ({diff_pct:.1f}% apart)"
                )
    return overlaps, mismatches


def build_quarterly(df):
    """Turn raw XBRL entries into one value per fiscal quarter, deriving Q4.

    Values are taken AS ORIGINALLY REPORTED (earliest filing), not as later restated.
    Companies restate past numbers after events like spin-offs (e.g., J&J after Kenvue),
    and mixing a restated annual total with an original nine-month total produces a
    wrong Q4. Original values also match the filings our RAG system will retrieve.
    A quarter is marked `restated` when a later filing changed its value by more than 1%.
    """
    df = df[df["form"].isin(["10-Q", "10-K"])].dropna(subset=["start"]).copy()
    df["start"] = pd.to_datetime(df["start"])
    df["end"] = pd.to_datetime(df["end"])
    df["days"] = (df["end"] - df["start"]).dt.days
    df = df.sort_values(["tag_rank", "filed"], ascending=[True, True])

    # Detect restatements: compare each period's first and last reported value (same tag).
    first = df.drop_duplicates(subset=["start", "end", "tag"], keep="first")
    last = df.drop_duplicates(subset=["start", "end", "tag"], keep="last")
    merged = first.merge(last[["start", "end", "tag", "val"]], on=["start", "end", "tag"], suffixes=("", "_latest"))
    base = merged["val"].abs().where(merged["val"] != 0, 1)
    merged["restated"] = (merged["val"] - merged["val_latest"]).abs() / base > 0.01

    # One row per period: preferred tag first, then the original (earliest) filing.
    df = merged.sort_values(["tag_rank", "filed"]).drop_duplicates(subset=["start", "end"], keep="first")

    cols = ["start", "end", "val", "tag", "restated"]
    quarters = df[df["days"].between(75, 105)][cols].copy()
    quarters["derived_q4"] = False

    annual = df[df["days"].between(350, 380)]
    nine_months = df[df["days"].between(260, 290)]
    derived = []
    for _, year in annual.iterrows():
        already_have = (quarters["end"] - year["end"]).abs() <= pd.Timedelta(days=7)
        if already_have.any():
            continue
        # Only subtract figures reported under the same tag, so both parts measure the same thing.
        match = nine_months[(nine_months["start"] == year["start"]) & (nine_months["tag"] == year["tag"])]
        if match.empty:
            continue
        ytd = match.iloc[0]
        derived.append(
            {
                "start": ytd["end"] + pd.Timedelta(days=1),
                "end": year["end"],
                "val": year["val"] - ytd["val"],
                "tag": year["tag"],
                "restated": bool(year["restated"] or ytd["restated"]),
                "derived_q4": True,
            }
        )
    if derived:
        quarters = pd.concat([quarters, pd.DataFrame(derived)], ignore_index=True)

    quarters = quarters.sort_values("end").drop_duplicates(subset=["end"], keep="first")
    return quarters.reset_index(drop=True)


# ---------------------------------------------------------------- Flag trend breaks
def flag_breaks(q, metric):
    """Flag quarters whose YoY growth swings sharply away from the recent trend."""
    q = q.copy()
    yoy = []
    for _, row in q.iterrows():
        target = row["end"] - pd.Timedelta(days=364)
        prior = q[(q["end"] - target).abs() <= pd.Timedelta(days=10)]
        base = prior.iloc[0]["val"] if not prior.empty else None
        if base is not None and base > 0:
            yoy.append(100.0 * (row["val"] - base) / base)
        else:
            yoy.append(float("nan"))  # undefined when last year's value was zero or negative
    q["yoy_pct"] = yoy
    q["trend_pct"] = q["yoy_pct"].shift(1).rolling(LOOKBACK, min_periods=LOOKBACK).mean()
    q["swing_pp"] = q["yoy_pct"] - q["trend_pct"]
    big_swing = q["swing_pp"].abs() >= BREAK_THRESHOLD_PP

    if metric == "net_income":
        # A move between profit and loss is a break regardless of percentages.
        sign_flip = (q["val"] > 0) != (q["val"].shift(1) > 0)
        sign_flip.iloc[0] = False
    else:
        sign_flip = pd.Series(False, index=q.index)

    q["sign_flip"] = sign_flip
    q["is_break"] = big_swing | sign_flip
    return q


# ---------------------------------------------------------------- Main
def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    headers = get_headers()
    ticker_map = load_ticker_map(headers)

    all_quarters, summary, overlap_notes = [], [], []
    for sector, tickers in TICKERS.items():
        for ticker in tickers:
            cik = ticker_map.get(ticker)
            if cik is None:
                print(f"{ticker}: not found in SEC ticker list, skipping")
                continue
            try:
                facts = load_company_facts(cik, headers)
            except requests.HTTPError as err:
                print(f"{ticker}: download failed ({err}), skipping")
                continue

            record = {"sector": sector, "ticker": ticker}
            for metric, tags in [("revenue", REVENUE_TAGS), ("net_income", NET_INCOME_TAGS)]:
                tags_used, entries = collect_entries(facts, tags)
                if entries is None:
                    record[f"{metric}_breaks"] = "no data"
                    continue
                if len(tags_used) > 1:
                    overlaps, mismatches = check_tag_overlap(entries)
                    overlap_notes.append((ticker, metric, tags_used, overlaps, mismatches))
                q = flag_breaks(build_quarterly(entries), metric)
                q.insert(0, "metric", metric)
                q.insert(0, "ticker", ticker)
                q.insert(0, "sector", sector)
                all_quarters.append(q)

                recent = q[q["end"] >= WINDOW_START]
                record[f"{metric}_quarters"] = len(recent)
                record[f"{metric}_breaks"] = int(recent["is_break"].sum())
                record[f"{metric}_restated"] = int(recent["restated"].sum())
                record[f"{metric}_tags"] = " + ".join(tags_used)
            summary.append(record)

    if not all_quarters:
        raise SystemExit("No data collected. Check your internet connection and SEC_USER_AGENT.")

    combined = pd.concat(all_quarters, ignore_index=True)
    out_path = OUT_DIR / "trend_scan.csv"
    combined.to_csv(out_path, index=False)

    pd.set_option("display.width", 200)
    print("\n=== Summary (quarters ending on/after", WINDOW_START.date(), ") ===")
    print(pd.DataFrame(summary).to_string(index=False))

    print("\n=== Flagged trend breaks ===")
    breaks = combined[(combined["end"] >= WINDOW_START) & combined["is_break"]]
    for _, r in breaks.iterrows():
        note = " (profit/loss flip)" if r["sign_flip"] else ""
        if r["restated"]:
            note += " [value later restated]"
        print(
            f"{r['ticker']:5} {r['metric']:10} quarter ending {r['end'].date()}  "
            f"value ${r['val'] / 1e6:,.0f}M  YoY {r['yoy_pct']:+.1f}%  "
            f"trend {r['trend_pct']:+.1f}%{note}"
        )
    print("\n=== Tag overlap check (are stitched tags consistent?) ===")
    if not overlap_notes:
        print("Every company used a single tag per metric; nothing to check.")
    for ticker, metric, tags_used, overlaps, mismatches in overlap_notes:
        status = "all agree" if not mismatches else f"{len(mismatches)} differ"
        print(f"{ticker:5} {metric:10} tags={' + '.join(tags_used)}  overlapping periods={overlaps}  {status}")
        for line in mismatches[:5]:
            print(f"      {line}")
        if len(mismatches) > 5:
            print(f"      ... and {len(mismatches) - 5} more")

    print(f"\nFull quarterly data saved to {out_path}")


if __name__ == "__main__":
    main()