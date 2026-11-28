"""
Parse an SEC filing (HTML) into ordered text blocks and context-rich table rows.

Financial tables are the hard part. This parser handles the traps found while
inspecting real filings:
  - negatives shown in parentheses, often split across cells: "(4,240" + ")"
  - dollar signs in their own cells
  - dashes ("—") meaning zero
  - units stated once ("in millions"), with per-share rows in plain dollars
  - multi-row headers that span columns ("Three Months Ended March 31," over "2026 | 2025")
  - extra change columns ($ change, % change)
  - unlabeled subtotal rows
  - hidden inline-XBRL data embedded in the HTML

Each table row becomes one self-contained line that carries company, filing,
table title, units, and column headers, so a single retrieved row is never ambiguous.
"""

import re
import warnings
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning

# Filings are XHTML with inline XBRL; the HTML parser reads them fine, so silence the notice.
warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

COMPANY_NAMES = {
    "AMD": "Advanced Micro Devices (AMD)",
    "INTC": "Intel",
    "QCOM": "Qualcomm",
    "MU": "Micron Technology",
    "CVS": "CVS Health",
    "MRK": "Merck & Co.",
    "JNJ": "Johnson & Johnson",
    "MRNA": "Moderna",
}

BLOCK_TAGS = ["p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "table"]
DASHES = {"—", "–", "-", "—%", "–%"}
SECTION_RE = re.compile(r"^(PART\s+[IV]+\b|Item\s+\d+[A-C]?\.)", re.IGNORECASE)
UNIT_RE = re.compile(r"in\s+(millions|thousands|billions)", re.IGNORECASE)
PER_SHARE_RE = re.compile(r"per\s+(common\s+)?share", re.IGNORECASE)
EQUITY_RE = re.compile(r"equity", re.IGNORECASE)
NON_FINANCIAL_RE = re.compile(r"incorporated by reference|exhibit (number|index|no)|exhibits?\b.{0,40}description")
JUNK_LABEL_RE = re.compile(r"^(19|20)\d\d annual report$|^page\b", re.IGNORECASE)
SHARE_TABLE_RE = re.compile(
    r"\bRSUs?\b|restricted stock|stock units|stock options|options outstanding|shares withheld",
    re.IGNORECASE,
)
RATE_LABEL_RE = re.compile(r"\brate\b|margin|percent|yield|\bratio\b", re.IGNORECASE)
RUNNING_HEADERS = {"index to consolidated financial statements"}
PAGE_NUMBER_RE = re.compile(r"^-?\s*\d{1,3}\s*-?$")  # page footers like "- 3 -"
PERIOD_WORDS_RE = re.compile(
    r"(19|20)\d\d|months|ended|quarter|january|february|march|april|may|june|july|"
    r"august|september|october|november|december",
    re.IGNORECASE,
)


# ---------------------------------------------------------------- small helpers
def clean(text):
    text = text.replace("\xa0", " ").replace("\u200b", "")
    return re.sub(r"\s+", " ", text).strip()


def parse_number(cell, next_cell=""):
    """Return (value, display) for a numeric cell, or None if it isn't a number."""
    t = cell.replace("$", "").replace(" ", "").replace("\u2212", "-")
    if t in DASHES:
        return 0.0, "0"
    if not re.fullmatch(r"\(?-?[\d,]*\d(\.\d+)?\)?%?\)?%?", t):
        return None
    negative = t.startswith("(") or t.startswith("-")
    digits = re.sub(r"[^\d.]", "", t)
    value = float(digits)
    is_pct = "%" in t or next_cell.strip().startswith(")%") or next_cell.strip() == "%"
    value = -value if negative else value
    display = f"{'-' if negative else ''}{digits}{'%' if is_pct else ''}"
    # Restore thousands separators for readability.
    if not is_pct and "." not in digits:
        display = f"{'-' if negative else ''}{int(digits):,}"
    return value, display


def find_units(text):
    """All dollar-unit mentions ("in millions") in text, skipping ones about share counts
    such as "shares in thousands" or "in millions of shares"."""
    found = []
    for m in UNIT_RE.finditer(text):
        before = text[max(0, m.start() - 15):m.start()].lower()
        after = text[m.end():m.end() + 12].lower()
        if "share" in before or after.lstrip().startswith(("of shares", "shares")):
            continue
        found.append(m.group(1).lower())
    return found


def is_year(cell):
    return bool(re.fullmatch(r"(19|20)\d\d", cell.replace(" ", "")))


def expand_row(tr, repeat):
    """Turn a <tr> into a list of slot texts, expanding colspan.

    Header rows repeat a spanning cell's text in every slot it covers, so a value's
    slot can be matched to all the headers above it. Data rows put text in the
    first slot only, so each value sits at exactly one position.
    """
    slots = []
    for cell in tr.find_all(["td", "th"]):
        text = clean(cell.get_text(" "))
        span = int(cell.get("colspan", 1) or 1)
        slots.extend([text] * span if repeat else [text] + [""] * (span - 1))
    return slots


# ---------------------------------------------------------------- tables
def parse_table(table, context_text, fallback_unit=None):
    """Return a list of row dicts, or None if the table holds no numeric data."""
    rows = table.find_all("tr")
    headers, records = [], []
    data_started = False
    section_prefix = ""
    table_text = clean(table.get_text(" "))
    stated_units = find_units(table_text[:400]) or find_units(context_text)
    unit_match = bool(stated_units)
    if unit_match:
        unit = f"USD {stated_units[0]}"
    elif fallback_unit:
        unit = f"{fallback_unit} (inferred: the unit this filing uses most)"
    else:
        unit = "units not stated"
    if unit_match and "per share" in (table_text + context_text).lower():
        unit += " (except per-share amounts)"

    header_text = table_text[:400].lower()
    if re.search(r"\bpage\b", header_text) or "employer identification" in header_text:
        return "skip"  # table of contents or cover page
    if NON_FINANCIAL_RE.search(header_text + " " + context_text.lower()[-300:]):
        return None  # exhibit index and similar lists: keep as plain text
    if not unit_match and not PERIOD_WORDS_RE.search(header_text):
        return None  # no units and no periods: a layout or list table, keep as text
    if "retained earnings" in table_text[:800].lower() and "treasury" in table_text[:800].lower():
        return None  # equity statement: uneven stacked headers, keep as plain text

    for tr in rows:
        plain = expand_row(tr, repeat=False)
        if not any(plain):
            continue
        # Find numeric values and their slot positions.
        values = []
        for i, cell in enumerate(plain):
            if not cell:
                continue
            nxt = next((c for c in plain[i + 1 : i + 3] if c), "")
            parsed = parse_number(cell, nxt)
            if parsed is not None and not (cell in DASHES and i == 0):
                values.append((i, parsed))
        label_cells = [c for c in plain if c and parse_number(c) is None and c not in {")", "%", ")%", "$"}]
        label = label_cells[0] if label_cells else ""
        # Maturity schedules use a year as the row label ("2026 | 1,152"); don't treat it as a value.
        if not label and len(values) > 1 and is_year(plain[values[0][0]]):
            label = plain[values[0][0]]
            values = values[1:]
        if JUNK_LABEL_RE.search(label):
            continue  # page footers that live inside tables, e.g. "2025 Annual Report | 61"

        only_years = values and all(is_year(plain[i]) for i, _ in values)
        if not values or only_years:
            if not data_started or only_years:
                if data_started:  # a new header block mid-table
                    headers, data_started = [], False
                headers.append(expand_row(tr, repeat=True))
            else:
                section_prefix = label.rstrip(":")
            continue

        data_started = True
        cols = []
        for slot, (value, display) in values:
            parts = []
            for h in headers:
                if slot < len(h) and h[slot] and h[slot] not in parts and not UNIT_RE.search(h[slot]):
                    parts.append(h[slot])
            if not parts and re.fullmatch(r"\(\d\)", plain[slot]):
                continue  # a footnote marker like "(1)" under no column header, not a value
            col = " ".join(parts) if parts else f"column {len(cols) + 1}"
            cols.append((col, value, display))
        if not cols:
            continue
        if len(cols) == 1 and cols[0][0] == "column 1":
            cols = [("amount", cols[0][1], cols[0][2])]  # single unlabeled value column
        if len(cols) > 4:
            # Wide tables (equity statements, fair-value grids) are full of dashes; drop those zeros.
            kept = [c for c in cols if c[2] != "0" or c[1] != 0]
            cols = kept or cols

        # A percentage column often repeats the year header ("2024: 38,962 | 2024: 100%").
        seen = Counter(c[0] for c in cols)
        cols = [((f"{c} (%)" if seen[c] > 1 and d.endswith("%") else c), v, d) for c, v, d in cols]
        full_label = label or "[unlabeled subtotal]"
        if section_prefix and label:
            full_label = f"{section_prefix} > {label}"
        # Check the full label: per-share rows are often "Basic"/"Diluted" under a
        # "Net income per share" heading row.
        small = all(abs(v) <= 100 for _, v, _ in cols)
        if all(d.endswith("%") for _, _, d in cols) or (small and any(d.endswith("%") for _, _, d in cols)):
            row_unit = "percent"
        elif small and not unit_match and RATE_LABEL_RE.search(full_label):
            row_unit = "percent (likely; rate shown without % sign)"
        elif PER_SHARE_RE.search(full_label):
            row_unit = "USD per share"
        elif SHARE_TABLE_RE.search(context_text[-300:]):
            scale = re.search(r"millions|thousands|billions", unit)
            row_unit = (f"{scale.group(0)} of shares or units (dollar amounts are per share or unit)"
                        if scale else unit)
        else:
            row_unit = unit
        records.append({"label": full_label, "unit": row_unit, "cols": cols})
        if not label or label.lower().startswith("total"):
            section_prefix = ""

    if records and EQUITY_RE.search(context_text[-200:]) and max(len(r["cols"]) for r in records) > 4:
        # Equity statements stack headers unevenly, so column labels can attach to the
        # wrong values. Keep them as plain text rather than risk mislabeled numbers.
        return None
    return records or None


def is_heading(text):
    """Short standalone lines like "QCT Segment" or "CONSOLIDATED BALANCE SHEETS"."""
    return (
        2 < len(text) <= 100
        and not text.endswith((".", ":", ";", ","))
        and text[0] not in "+-•–·*("
        and sum(ch.isalpha() for ch in text) >= 3
        and not PAGE_NUMBER_RE.match(text)
    )


def make_title(recent_text, heading):
    """Build a table title from the nearest heading plus the text just above the table.

    Statements often have a name line followed by a subtitle such as
    "(Unaudited, $ in millions)", so short lines are combined. Long prose or bullet
    points right above a table make poor titles, so the heading is used instead.
    """
    title = ""
    if recent_text:
        title = recent_text[-1]
        if len(recent_text) >= 2 and len(title) < 90 and len(recent_text[-2]) < 120:
            title = f"{recent_text[-2]} {title}"
        if len(title) > 150 or recent_text[-1][0] in "+-•–·*":
            title = ""
    if heading and heading.lower() not in title.lower():
        title = f"{heading} — {title}" if title else heading
    return clean(title)[:200] or "untitled table"


# ---------------------------------------------------------------- whole filing
def parse_filing(path, ticker, form, report_date):
    """Parse one filing into a list of blocks (dicts) in document order."""
    html = Path(path).read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "lxml")

    # Drop hidden inline-XBRL data, scripts, and anything not displayed.
    for tag in soup.find_all(lambda t: t.name and t.name.lower() in ("ix:header", "script", "style")):
        tag.decompose()
    for tag in soup.find_all(style=re.compile(r"display\s*:\s*none", re.IGNORECASE)):
        tag.decompose()

    company = COMPANY_NAMES.get(ticker, ticker)
    period = "quarter" if form == "10-Q" else "fiscal year"
    source = f"{company} | {form} for the {period} ended {report_date}"

    blocks, section = [], ""
    recent_text = []  # text blocks seen since the previous table (title and unit context)
    heading, heading_age = "", 0  # most recent heading-like line, and text blocks since it
    # Default unit for tables that don't state one: the dollar unit this filing mentions
    # most often. (Taking the last "in thousands" mentioned anywhere was unreliable:
    # phrases like "shares in thousands" made millions tables look like thousands.)
    stated = Counter(find_units(clean(soup.get_text(" "))))
    filing_unit = f"USD {stated.most_common(1)[0][0]}" if stated else None
    table_id = 0
    for el in soup.find_all(BLOCK_TAGS):
        if el.find_parent("table"):
            continue  # handled as part of its table
        if el.name == "table":
            context = " ".join(recent_text[-2:])
            records = parse_table(el, context, filing_unit)
            if records == "skip":
                recent_text = []
                continue
            # Only trust a heading seen recently; older ones may belong to another topic.
            title = make_title(recent_text, heading if heading_age <= 6 else "")
            recent_text = []
            if records is None:
                text = clean(el.get_text(" "))
                if len(text) > 3:
                    blocks.append({"type": "text", "section": section, "text": text, "source": source})
                continue
            table_id += 1
            for r in records:
                values = " | ".join(f"{c}: {d}" for c, _, d in r["cols"])
                line = f"{source} | Table: {title} | Units: {r['unit']} | {r['label']} | {values}"
                blocks.append({"type": "table_row", "section": section, "table_id": table_id,
                               "text": line, "source": source})
            continue
        # Text: only leaf blocks, so nested divs aren't duplicated.
        if el.find(BLOCK_TAGS):
            continue
        text = clean(el.get_text(" "))
        if (len(text) < 3 or PAGE_NUMBER_RE.match(text) or text.lower() == "table of contents"
                or text.lower() in RUNNING_HEADERS
                or text.lower().startswith("see accompanying notes")):
            continue
        if SECTION_RE.match(text) and len(text) < 200:
            section, heading = text, ""
        heading_age += 1
        if is_heading(text):
            heading, heading_age = text, 0
        recent_text.append(text)
        blocks.append({"type": "text", "section": section, "text": text, "source": source})
    return blocks