"""
Parse ONE filing and write a readable preview, so you can check the parser by eye.

Run from the repo root (defaults to Merck's Q1 2026 10-Q):
    python scripts/preview_parse.py
    python scripts/preview_parse.py --ticker CVS --form 10-K --period 2025-12-31 --search "attributable to CVS"
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make "src" importable
from src.ingest.parse_filing import parse_filing  # noqa: E402

MANIFEST = Path("data/raw/filings/manifest.csv")
OUT_DIR = Path("results/exploration")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ticker", default="MRK")
    ap.add_argument("--form", default="10-Q")
    ap.add_argument("--period", default="2026-03-31")
    ap.add_argument("--search", default="attributable to Merck")
    args = ap.parse_args()

    manifest = pd.read_csv(MANIFEST)
    match = manifest[
        (manifest["ticker"] == args.ticker)
        & (manifest["form"] == args.form)
        & (manifest["report_date"] == args.period)
    ]
    if match.empty:
        raise SystemExit("No matching filing in the manifest. Check ticker, form, and period.")
    path = match.iloc[0]["local_path"]

    blocks = parse_filing(path, args.ticker, args.form, args.period)
    counts = Counter(b["type"] for b in blocks)
    tables = len({b["table_id"] for b in blocks if b["type"] == "table_row"})
    print(f"Parsed {path}")
    print(f"  text blocks: {counts['text']}   table rows: {counts['table_row']}   tables: {tables}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"parse_preview_{args.ticker}_{args.form}_{args.period}.md"
    with out.open("w", encoding="utf-8") as f:
        current = None
        for b in blocks:
            if b["section"] != current:
                current = b["section"]
                f.write(f"\n## {current or '(before first section)'}\n\n")
            prefix = "ROW  " if b["type"] == "table_row" else "TEXT "
            f.write(f"{prefix}{b['text']}\n\n")
    print(f"  full preview written to {out}")

    hits = [b for b in blocks if args.search.lower() in b["text"].lower() and b["type"] == "table_row"]
    print(f"\nTable rows containing '{args.search}': {len(hits)}")
    for b in hits[:8]:
        print(f"\n  {b['text']}")


if __name__ == "__main__":
    main()