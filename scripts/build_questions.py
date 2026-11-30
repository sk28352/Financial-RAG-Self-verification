"""
Build the question set (dev + test) from the XBRL answer key.

For every filing in the question window (periods ending 2025 onward), this script
creates candidate questions about revenue and net income:
  - value questions:     "What was Merck's net income (or loss) attributable to Merck for the
                          quarter ended March 31, 2026, in USD millions?"  -> -4,240
  - direction questions: "...did it increase or decrease compared with the same quarter a
                          year earlier?"  -> "decrease"
Each candidate is tied to the filing that contains its answer, and tagged
likely_contradictory / likely_consistent from the trend-break scan. These tags are
provisional: the closed-book probe (Step 5) decides the final labels.

Exclusions (decided earlier): restated values, standalone Q4 figures (no filing reports
them as a quarter), and near-flat changes for direction questions.

Questions about the same company, metric, and period share evidence, so they are kept
together in one split (never one in dev and the other in test).

Outputs:
  data/gold/candidates.jsonl, data/gold/dev.jsonl, data/gold/test.jsonl
  results/exploration/questions_review.csv  (open in Excel to review)

To drop questions after review, list their ids (one per line) in data/gold/excluded_ids.txt
and rerun.

Run from the repo root:
    python scripts/build_questions.py
"""

import json
import random
from collections import defaultdict
from pathlib import Path

import pandas as pd

TREND = Path("results/exploration/trend_scan.csv")
MANIFEST = Path("data/raw/filings/manifest.csv")
GOLD_DIR = Path("data/gold")
EXCLUDED = GOLD_DIR / "excluded_ids.txt"
REVIEW = Path("results/exploration/questions_review.csv")

WINDOW_START = pd.Timestamp("2025-01-01")
SEED = 42
TARGET = {"dev": 10, "test": 50}  # contradictory and consistent questions per split
BREAK_PP = 20.0  # same threshold as the trend scan
FLAT_PCT = 1.0  # direction questions skipped when the change is smaller than this
LOOKBACK = 3  # quarters used for the trend, as in the scan
MAX_RELIABLE_PCT = 300.0  # YoY values beyond this come from tiny bases and are ignored in trends
NO_TREND_PCT = 50.0  # with no reliable trend, a change this large counts as a surprise

NAMES = {
    "AMD": "AMD", "INTC": "Intel", "QCOM": "Qualcomm", "MU": "Micron Technology",
    "CVS": "CVS Health", "MRK": "Merck", "JNJ": "Johnson & Johnson", "MRNA": "Moderna",
}
METRIC_PHRASE = {
    "revenue": "total revenue",
    "net_income": "net income (or loss) attributable to {name}",
}


def fmt_date(ts):
    return f"{ts:%B} {ts.day}, {ts.year}"  # e.g. "March 31, 2026" (works on Windows too)


def nearest(q, end, days):
    hit = q[(q["end"] - end).abs() <= pd.Timedelta(days=days)]
    return hit.iloc[0] if len(hit) else None


def fiscal_year(q, end):
    """The four quarters (as originally reported) of the fiscal year ending near `end`."""
    year = q[(q["end"] > end - pd.Timedelta(days=358)) & (q["end"] <= end + pd.Timedelta(days=7))]
    return year if len(year) == 4 else None


def reliable(pct):
    """YoY percentages from tiny or negative bases explode (e.g., +4,590%); don't trust them."""
    return pd.notna(pct) and abs(pct) <= MAX_RELIABLE_PCT


def robust_trend(q, row):
    """Median YoY of the previous 3 quarters, using only reliable values (at least 2)."""
    earlier = q[q["end"] < row["end"]].tail(LOOKBACK)["yoy_pct"]
    usable = [v for v in earlier if reliable(v)]
    return float(pd.Series(usable).median()) if len(usable) >= 2 else float("nan")


def label_from_growth(growth, trend, flipped):
    """Provisional label for a value question.

    growth: this period's change vs the prior year (sign-aware, so it exists even
            when the prior year was a loss).
    trend:  recent typical growth (robust), or NaN if there isn't a reliable one.
    """
    if flipped:
        return "likely_contradictory", "profit/loss flip"
    if pd.isna(growth):
        return "likely_consistent", "no prior-year comparison"
    if pd.notna(trend):
        if abs(growth - trend) >= BREAK_PP:
            return "likely_contradictory", f"change {growth:+.1f}% vs trend {trend:+.1f}%"
        return "likely_consistent", f"change {growth:+.1f}% vs trend {trend:+.1f}%"
    # No reliable trend (e.g., the prior year was a loss): judge the size of the change itself.
    if abs(growth) >= NO_TREND_PCT:
        return "likely_contradictory", f"large change {growth:+.1f}% with no reliable trend"
    return "likely_consistent", f"change {growth:+.1f}% with no reliable trend"


def make_pair(base, value, prior, label, reason):
    """A value question and (unless the change is near-flat) a direction question."""
    name, metric, period = base["company"], base["metric"], base["period_phrase"]
    phrase = METRIC_PHRASE[metric].format(name=name)
    comparison = "the same quarter a year earlier" if base["period_type"] == "quarter" else "the prior fiscal year"
    out = [dict(base, question_type="value", gold_value=value,
                question=f"What was {name}'s {phrase} for {period}, in USD millions?",
                candidate_label=label, label_reason=reason)]
    if prior is not None and prior != 0:
        change_pct = 100 * (value - prior) / abs(prior)
        if abs(change_pct) >= FLAT_PCT:
            direction = "increase" if value > prior else "decrease"
            d_label, d_reason = direction_label(direction, base.get("trend_value"), flipped=(value > 0) != (prior > 0))
            out.append(dict(base, question_type="direction", gold_direction=direction,
                            prior_value=prior, change_pct=round(change_pct, 1),
                            question=(f"Did {name}'s {phrase} for {period} increase or decrease "
                                      f"compared with {comparison}?"),
                            candidate_label=d_label, label_reason=d_reason))
    return out


def direction_label(direction, trend, flipped):
    """A direction question is contradictory only if the direction itself breaks the trend.

    A big slowdown (e.g., growth of +180% against a +276% trend) is a magnitude surprise,
    but the direction ("increase") still matches what a model would expect.
    """
    if flipped:
        return "likely_contradictory", "profit/loss flip"
    if trend is None or pd.isna(trend):
        return "likely_consistent", "no trend available"
    expected = "increase" if trend > 0 else "decrease"
    if direction != expected:
        return "likely_contradictory", f"{direction} against a trend of {trend:+.1f}%"
    return "likely_consistent", f"{direction}, in line with a trend of {trend:+.1f}%"


def build_candidates(trend, manifest):
    candidates = []
    for f in manifest.itertuples(index=False):
        end = pd.Timestamp(f.report_date)
        if end < WINDOW_START:
            continue
        for metric in ["revenue", "net_income"]:
            q = trend[(trend["ticker"] == f.ticker) & (trend["metric"] == metric)].sort_values("end")
            base = {"ticker": f.ticker, "company": NAMES[f.ticker], "sector": q["sector"].iloc[0],
                    "metric": metric, "form": f.form, "filing_report_date": f.report_date,
                    "accession": f.accession}
            if f.form == "10-Q":
                row = nearest(q, end, 7)
                if row is None or row["derived_q4"] or row["restated"]:
                    continue
                prior = nearest(q, row["end"] - pd.Timedelta(days=364), 10)
                trend_now = robust_trend(q, row)
                growth = (100 * (row["val"] - prior["val"]) / abs(prior["val"])
                          if prior is not None and prior["val"] != 0 else float("nan"))
                label, reason = label_from_growth(growth, trend_now, bool(row["sign_flip"]))
                base.update(period_type="quarter", period_end=str(row["end"].date()),
                            period_phrase=f"the quarter ended {fmt_date(row['end'])}",
                            trend_value=trend_now)
                pair = make_pair(base, round(row["val"] / 1e6), None if prior is None else round(prior["val"] / 1e6),
                                 label, reason)
            else:  # 10-K: fiscal-year totals
                year = fiscal_year(q, end)
                prev = fiscal_year(q, end - pd.Timedelta(days=364))
                prev2 = fiscal_year(q, end - pd.Timedelta(days=728))
                if year is None or year["restated"].any():
                    continue
                total = year["val"].sum()
                prior = prev["val"].sum() if prev is not None else None
                prior2 = prev2["val"].sum() if prev2 is not None else None
                yoy = 100 * (total - prior) / abs(prior) if prior else float("nan")
                prev_yoy = 100 * (prior - prior2) / abs(prior2) if prior and prior2 else float("nan")
                flipped = prior is not None and (total > 0) != (prior > 0)
                if not reliable(prev_yoy):
                    prev_yoy = float("nan")  # e.g., Merck 2024 vs 2023: +4,590% from a tiny 2023 base
                label, reason = label_from_growth(yoy, prev_yoy, flipped)
                base.update(period_type="fiscal_year", period_end=str(year["end"].max().date()),
                            period_phrase=f"the fiscal year ended {fmt_date(year['end'].max())}",
                            trend_value=prev_yoy)
                pair = make_pair(base, round(total / 1e6), None if prior is None else round(prior / 1e6),
                                 label, reason)
            for item in pair:
                item.pop("period_phrase", None)
                item.pop("trend_value", None)
                item["group"] = f"{f.ticker}_{metric}_{item['period_type']}_{item['period_end']}"
                item["id"] = f"{item['group']}_{item['question_type']}"
                candidates.append(item)
    return candidates


def interleave_by_company(groups, rng):
    """Shuffle groups within each company, then take one company at a time (round robin)."""
    by_company = defaultdict(list)
    for g in groups:
        by_company[g[0]["ticker"]].append(g)
    for lst in by_company.values():
        rng.shuffle(lst)
    order = sorted(by_company)
    rng.shuffle(order)
    out = []
    while any(by_company.values()):
        for t in order:
            if by_company[t]:
                out.append(by_company[t].pop())
    return out


def group_label(g):
    """A group counts as contradictory if any of its questions is."""
    return ("likely_contradictory" if any(c["candidate_label"] == "likely_contradictory" for c in g)
            else "likely_consistent")


def split(candidates, rng):
    """Fill each split to TARGET contradictory and TARGET consistent *questions*.

    Groups (value + direction questions for one company, metric, and period) stay
    together. Groups containing a contradictory question are added until the split
    has enough contradictory questions; any consistent partner question in those
    groups counts toward the consistent target. Fully consistent groups fill the rest.
    """
    groups = defaultdict(list)
    for c in candidates:
        groups[c["group"]].append(c)
    pools = {label: interleave_by_company([g for g in groups.values() if group_label(g) == label], rng)
             for label in ["likely_contradictory", "likely_consistent"]}
    splits = {"dev": [], "test": []}
    for name in ["dev", "test"]:
        covered, covered_periods = set(), set()
        count = {"likely_contradictory": 0, "likely_consistent": 0}
        for label, pool in pools.items():
            while pool and count[label] < TARGET[name]:
                # Prefer a company this split hasn't covered yet (so dev spans all companies),
                # then a period type it lacks (so dev has fiscal-year questions, not only quarters).
                idx = next((i for i, g in enumerate(pool) if g[0]["ticker"] not in covered),
                           next((i for i, g in enumerate(pool) if g[0]["period_type"] not in covered_periods), 0))
                g = pool.pop(idx)
                covered.add(g[0]["ticker"])
                covered_periods.add(g[0]["period_type"])
                splits[name].extend(g)
                for c in g:
                    count[c["candidate_label"]] += 1
            if count[label] < TARGET[name]:
                print(f"  note: only {count[label]} {label} questions available for {name}")
    return splits


def main():
    trend = pd.read_csv(TREND, parse_dates=["start", "end"])
    trend["restated"] = trend["restated"].astype(bool)
    trend["derived_q4"] = trend["derived_q4"].astype(bool)
    manifest = pd.read_csv(MANIFEST)

    candidates = build_candidates(trend, manifest)
    excluded = set(EXCLUDED.read_text().split()) if EXCLUDED.exists() else set()
    candidates = [c for c in candidates if c["id"] not in excluded]

    GOLD_DIR.mkdir(parents=True, exist_ok=True)
    with (GOLD_DIR / "candidates.jsonl").open("w", encoding="utf-8") as fh:
        for c in candidates:
            fh.write(json.dumps(c) + "\n")

    splits = split(candidates, random.Random(SEED))
    review = []
    for name, items in splits.items():
        with (GOLD_DIR / f"{name}.jsonl").open("w", encoding="utf-8") as fh:
            for c in items:
                fh.write(json.dumps(dict(c, split=name)) + "\n")
                review.append({"split": name, "id": c["id"], "label": c["candidate_label"],
                               "reason": c["label_reason"], "question": c["question"],
                               "gold": c.get("gold_value", c.get("gold_direction")),
                               "filing": f"{c['ticker']} {c['form']} {c['filing_report_date']}"})
    REVIEW.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(review).to_csv(REVIEW, index=False)

    cand = pd.DataFrame(candidates)
    print(f"Candidates: {len(cand)} questions in {cand['group'].nunique()} groups")
    print(cand.groupby(["candidate_label", "question_type"]).size().unstack(fill_value=0).to_string())
    for name, items in splits.items():
        df = pd.DataFrame(items)
        print(f"\n=== {name}: {len(df)} questions ===")
        print(df.groupby(["candidate_label", "question_type"]).size().unstack(fill_value=0).to_string())
        print("per company: " + ", ".join(f"{k}={v}" for k, v in df["ticker"].value_counts().sort_index().items()))
        print("per period type: " + ", ".join(f"{k}={v}" for k, v in df["period_type"].value_counts().items()))
    print(f"\nExamples:")
    for c in random.Random(1).sample(splits["test"], min(4, len(splits["test"]))):
        gold = c.get("gold_value", c.get("gold_direction"))
        print(f"  [{c['candidate_label']}] {c['question']}  ->  {gold}")
    print(f"\nSaved data/gold/candidates.jsonl, dev.jsonl, test.jsonl and {REVIEW}")


if __name__ == "__main__":
    main()