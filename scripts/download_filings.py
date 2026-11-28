"""
Download 10-K and 10-Q filings for the study companies from SEC EDGAR.

For each company, this script:
  1. Reads its filing history from SEC's "submissions" API.
  2. Keeps original 10-K and 10-Q filings (no amendments) whose reporting
     period ends on or after PERIOD_START.
  3. Downloads each filing's main HTML document into data/raw/filings/<TICKER>/.
  4. Writes a manifest (data/raw/filings/manifest.csv) describing every file.

Files already on disk are skipped, so the script is safe to rerun.

Run from the repo root:
    python scripts/download_filings.py
"""

import json
import os
import time
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

# ---------------------------------------------------------------- Settings
COMPANIES = {
    "semiconductors": ["AMD", "INTC", "QCOM", "MU"],
    "healthcare": ["CVS", "MRK", "JNJ", "MRNA"],
}
FORMS = {"10-K", "10-Q"}  # amendments (10-K/A, 10-Q/A) are excluded on purpose
PERIOD_START = "2024-01-01"  # keep filings whose reporting period ends on/after this date

RAW_DIR = Path("data/raw")
FILINGS_DIR = RAW_DIR / "filings"
TICKER_CACHE = RAW_DIR / "xbrl" / "company_tickers.json"
REQUEST_PAUSE = 0.2  # seconds between requests; SEC allows at most 10 per second


# ---------------------------------------------------------------- Helpers
def get_headers():
    load_dotenv()
    user_agent = os.getenv("SEC_USER_AGENT")
    if not user_agent:
        raise SystemExit("SEC_USER_AGENT is missing from your .env file.")
    return {"User-Agent": user_agent}


def get_json(url, headers):
    response = requests.get(url, headers=headers, timeout=60)
    response.raise_for_status()
    time.sleep(REQUEST_PAUSE)
    return response.json()


def load_ticker_map(headers):
    """Reuse the ticker list downloaded by scan_trend_breaks.py, or fetch it."""
    if not TICKER_CACHE.exists():
        TICKER_CACHE.parent.mkdir(parents=True, exist_ok=True)
        data = get_json("https://www.sec.gov/files/company_tickers.json", headers)
        TICKER_CACHE.write_text(json.dumps(data), encoding="utf-8")
    data = json.loads(TICKER_CACHE.read_text(encoding="utf-8"))
    return {row["ticker"]: str(row["cik_str"]).zfill(10) for row in data.values()}


def filings_table(block):
    """SEC stores filings as parallel lists; turn them into a DataFrame."""
    keys = ["accessionNumber", "filingDate", "reportDate", "form", "primaryDocument"]
    return pd.DataFrame({k: block.get(k, []) for k in keys})


def list_filings(cik, headers):
    """Collect a company's filing history, paging into older files if needed.

    The main submissions file holds only the most recent filings. Large companies
    file many small forms (e.g., insider trades), so older 10-Ks and 10-Qs may sit
    in extra "page" files, which are loaded until the history reaches PERIOD_START.
    """
    data = get_json(f"https://data.sec.gov/submissions/CIK{cik}.json", headers)
    tables = [filings_table(data["filings"]["recent"])]
    for page in data["filings"].get("files", []):
        if tables[-1]["filingDate"].min() <= PERIOD_START:
            break
        older = get_json(f"https://data.sec.gov/submissions/{page['name']}", headers)
        tables.append(filings_table(older))
    return pd.concat(tables, ignore_index=True)


def download(url, path, headers):
    response = requests.get(url, headers=headers, timeout=120)
    response.raise_for_status()
    path.write_bytes(response.content)
    time.sleep(REQUEST_PAUSE)


# ---------------------------------------------------------------- Main
def main():
    headers = get_headers()
    ticker_map = load_ticker_map(headers)
    rows = []

    for sector, tickers in COMPANIES.items():
        for ticker in tickers:
            cik = ticker_map.get(ticker)
            if cik is None:
                print(f"{ticker}: not found in SEC ticker list, skipping")
                continue

            filings = list_filings(cik, headers)
            keep = filings[
                filings["form"].isin(FORMS) & (filings["reportDate"] >= PERIOD_START)
            ].sort_values("reportDate")

            out_dir = FILINGS_DIR / ticker
            out_dir.mkdir(parents=True, exist_ok=True)
            for _, f in keep.iterrows():
                accession = f["accessionNumber"].replace("-", "")
                url = (
                    f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/"
                    f"{accession}/{f['primaryDocument']}"
                )
                path = out_dir / f"{f['form']}_{f['reportDate']}_{accession}.htm"
                status = "cached"
                if not path.exists():
                    try:
                        download(url, path, headers)
                        status = "downloaded"
                    except requests.HTTPError as err:
                        status = f"failed ({err})"
                rows.append(
                    {
                        "sector": sector,
                        "ticker": ticker,
                        "cik": cik,
                        "form": f["form"],
                        "report_date": f["reportDate"],
                        "filing_date": f["filingDate"],
                        "accession": f["accessionNumber"],
                        "url": url,
                        "local_path": str(path),
                        "size_mb": round(path.stat().st_size / 1e6, 2) if path.exists() else None,
                        "status": status,
                    }
                )
            print(f"{ticker}: {len(keep)} filings ({(keep['form'] == '10-K').sum()} 10-K, "
                  f"{(keep['form'] == '10-Q').sum()} 10-Q)")

    manifest = pd.DataFrame(rows)
    manifest.to_csv(FILINGS_DIR / "manifest.csv", index=False)

    print("\n=== Summary ===")
    print(manifest.groupby(["ticker", "form"]).size().unstack(fill_value=0).to_string())
    failed = manifest[manifest["status"].str.startswith("failed")]
    print(f"\nTotal filings: {len(manifest)}   Total size: {manifest['size_mb'].sum():,.0f} MB")
    print(f"Failed downloads: {len(failed)}")
    for _, f in failed.iterrows():
        print(f"  {f['ticker']} {f['form']} {f['report_date']}: {f['status']}")
    print(f"\nManifest saved to {FILINGS_DIR / 'manifest.csv'}")


if __name__ == "__main__":
    main()