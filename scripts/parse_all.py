"""
Parse every filing in the manifest and check the results against the XBRL answer key.

For each filing, this script:
  1. Parses it into text blocks and table rows (src/ingest/parse_filing.py).
  2. Saves the blocks to data/processed/blocks/<TICKER>/<filing>.jsonl.
  3. Runs automatic quality checks:
       - does the filing's revenue and net income (from XBRL) appear in a parsed table row?
       - how many rows have generic "column N" labels or no stated units?
  4. Writes a per-filing summary to results/exploration/parse_summary.csv.

Run from the repo root:
    python scripts/parse_all.py
"""

import json
import sys
import time
from collections import Counter
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make "src" importable
from src.ingest.parse_filing import parse_filing  # noqa: E402

MANIFEST = Path("data/raw/filings/manifest.csv")
TREND_SCAN = Path("results/exploration/trend_scan.csv")
BLOCKS_DIR = Path("data/processed/blocks")
SUMMARY_PATH = Path("results/exploration/parse_summary.csv")
AUDIT_PATH = Path("results/exploration/parse_audit_samples.md")


def expected_values(trend, ticker, form, report_date):
    """Revenue and net income (USD millions) that this filing should contain.

    10-Q: the quarter ending on the report date.
    10-K: the fiscal year, i.e., the sum of the four quarters ending on the report date
    (as originally reported, so it matches the filing's own annual figure).
    """
    end = pd.Timestamp(report_date)
    out = {}
    for metric in ["revenue", "net_income"]:
        q = trend[(trend["ticker"] == ticker) & (trend["metric"] == metric)]
        if form == "10-Q":
            hit = q[(q["end"] - end).abs() <= pd.Timedelta(days=7)]
            value = hit.iloc[0]["val"] if len(hit) else None
        else:
            year = q[(q["end"] > end - pd.Timedelta(days=358)) & (q["end"] <= end + pd.Timedelta(days=7))]
            value = year["val"].sum() if len(year) == 4 else None
        out[metric] = None if value is None else int(round(value / 1e6))
    return out


def appears_in_rows(value, rows_text):
    """Exact match, or off by 1 (annual figures summed from rounded quarters)."""
    if value is None:
        return "no XBRL value"
    if f": {value:,}" in rows_text:
        return "yes"
    if f": {value - 1:,}" in rows_text or f": {value + 1:,}" in rows_text:
        return "yes (±1 rounding)"
    return "NOT FOUND"


def main():
    manifest = pd.read_csv(MANIFEST)
    trend = pd.read_csv(TREND_SCAN, parse_dates=["start", "end"])
    summary = []
    started = time.time()

    for i, f in enumerate(manifest.itertuples(index=False), 1):
        try:
            blocks = parse_filing(f.local_path, f.ticker, f.form, f.report_date)
            error = ""
        except Exception as err:  # keep going; report failures at the end
            blocks, error = [], repr(err)

        out_dir = BLOCKS_DIR / f.ticker
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / f"{Path(f.local_path).stem}.jsonl"
        with out_path.open("w", encoding="utf-8") as fh:
            for b in blocks:
                record = dict(b, ticker=f.ticker, form=f.form, report_date=f.report_date,
                              accession=f.accession)
                fh.write(json.dumps(record) + "\n")

        rows = [b["text"] for b in blocks if b["type"] == "table_row"]
        rows_text = "\n".join(rows)
        counts = Counter(b["type"] for b in blocks)
        expected = expected_values(trend, f.ticker, f.form, f.report_date)
        summary.append({
            "ticker": f.ticker,
            "form": f.form,
            "report_date": f.report_date,
            "text_blocks": counts["text"],
            "table_rows": counts["table_row"],
            "generic_column_rows": sum("| column " in r for r in rows),
            "no_unit_rows": sum("units not stated" in r for r in rows),
            "inferred_unit_rows": sum("(inferred" in r for r in rows),
            "revenue_musd": expected["revenue"],
            "revenue_found": appears_in_rows(expected["revenue"], rows_text),
            "net_income_musd": expected["net_income"],
            "net_income_found": appears_in_rows(expected["net_income"], rows_text),
            "error": error,
        })
        print(f"[{i:2}/{len(manifest)}] {f.ticker:5} {f.form} {f.report_date}  "
              f"rows={counts['table_row']:4}  rev={summary[-1]['revenue_found']:13} "
              f"ni={summary[-1]['net_income_found']}")

    df = pd.DataFrame(summary)
    SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(SUMMARY_PATH, index=False)

    print(f"\nParsed {len(df)} filings in {time.time() - started:.0f}s")
    print(f"Errors: {(df['error'] != '').sum()}")
    for col in ["revenue_found", "net_income_found"]:
        print(f"{col}: " + ", ".join(f"{k}={v}" for k, v in df[col].value_counts().items()))
    print(f"Rows with generic column labels: {df['generic_column_rows'].sum()}")
    print(f"Rows with no stated units: {df['no_unit_rows'].sum()}")
    print(f"Rows with inferred units: {df['inferred_unit_rows'].sum()}")
    misses = df[(df["revenue_found"] == "NOT FOUND") | (df["net_income_found"] == "NOT FOUND")]
    if len(misses):
        print("\nFilings where an XBRL value was not found in any table row:")
        print(misses[["ticker", "form", "report_date", "revenue_musd", "revenue_found",
                      "net_income_musd", "net_income_found"]].to_string(index=False))
    write_audit_samples()
    print(f"\nSummary saved to {SUMMARY_PATH}")
    print(f"Audit samples saved to {AUDIT_PATH}")


def write_audit_samples(per_company=6, seed=0):
    """Save random examples of rows with warning signs, per company, for manual review."""
    import random
    rng = random.Random(seed)
    with AUDIT_PATH.open("w", encoding="utf-8") as out:
        for company_dir in sorted(BLOCKS_DIR.iterdir()):
            rows = []
            for path in company_dir.glob("*.jsonl"):
                for line in path.open(encoding="utf-8"):
                    b = json.loads(line)
                    if b["type"] == "table_row":
                        rows.append(b["text"])
            out.write(f"\n# {company_dir.name}\n")
            for name, test in [("units not stated", lambda r: "units not stated" in r),
                               ("inferred units", lambda r: "(inferred" in r),
                               ("generic column labels", lambda r: "| column " in r)]:
                hits = [r for r in rows if test(r)]
                out.write(f"\n## {name}: {len(hits)} of {len(rows)} rows\n\n")
                for r in rng.sample(hits, min(per_company, len(hits))):
                    out.write(f"- {r}\n")


if __name__ == "__main__":
    main()