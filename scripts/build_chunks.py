"""
Turn parsed blocks into retrieval chunks.

Two kinds of chunks:
  - Table rows: each row is already self-contained (company, filing, table, units,
    label, values), so each row becomes one chunk as-is.
  - Narrative text: consecutive paragraphs from the same section are merged into
    chunks of roughly MIN_WORDS-MAX_WORDS words, and each chunk is prefixed with its
    company, filing, and section so it can be understood on its own.

Output: data/processed/chunks.jsonl (one chunk per line, with metadata for filtering).

Run from the repo root:
    python scripts/build_chunks.py
"""

import json
import random
import re
from collections import Counter
from pathlib import Path

import pandas as pd

BLOCKS_DIR = Path("data/processed/blocks")
OUT_PATH = Path("data/processed/chunks.jsonl")
STATS_PATH = Path("results/exploration/chunk_stats.csv")
MIN_WORDS, MAX_WORDS = 150, 300  # target size for merged narrative chunks
MIN_FRAGMENT_WORDS = 12  # narrative chunks shorter than this are dropped


def split_long(text, max_words):
    """Split one very long paragraph into pieces at sentence boundaries."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    pieces, current = [], []
    for s in sentences:
        if current and len(" ".join(current + [s]).split()) > max_words:
            pieces.append(" ".join(current))
            current = []
        current.append(s)
    if current:
        pieces.append(" ".join(current))
    return pieces


def text_chunks(blocks):
    """Merge consecutive text blocks of one section into ~MIN-MAX word chunks."""
    chunks, buffer, buffer_section = [], [], None

    def flush():
        if buffer:
            chunks.append((buffer_section, " ".join(buffer)))
            buffer.clear()

    for b in blocks:
        if b["type"] != "text":
            continue  # table rows become their own chunks; the narrative continues around them
        if b["section"] != buffer_section:
            flush()
            buffer_section = b["section"]
        for piece in split_long(b["text"], MAX_WORDS):
            words = len(piece.split())
            current = len(" ".join(buffer).split())
            if buffer and current + words > MAX_WORDS:
                flush()
            buffer.append(piece)
            if len(" ".join(buffer).split()) >= MIN_WORDS:
                flush()
    flush()
    # Drop fragments too short to be useful on their own (e.g., a lone section title).
    return [(sec, body) for sec, body in chunks if len(body.split()) >= MIN_FRAGMENT_WORDS]


def main():
    records = []
    for path in sorted(BLOCKS_DIR.glob("*/*.jsonl")):
        blocks = [json.loads(line) for line in path.open(encoding="utf-8")]
        if not blocks:
            continue
        meta = {k: blocks[0][k] for k in ["ticker", "form", "report_date", "accession", "source"]}
        n = 0
        for b in blocks:
            if b["type"] == "table_row":
                records.append(dict(meta, id=f"{path.stem}_{n}", chunk_type="table_row",
                                    section=b["section"], text=b["text"]))
                n += 1
        for section, body in text_chunks(blocks):
            header = f"{meta['source']} | Section: {section or 'front matter'}"
            records.append(dict(meta, id=f"{path.stem}_{n}", chunk_type="text",
                                section=section, text=f"{header}\n{body}"))
            n += 1

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")

    df = pd.DataFrame(records)
    df["words"] = df["text"].str.split().str.len()
    stats = df.groupby(["ticker", "chunk_type"])["words"].describe(percentiles=[0.5, 0.95])
    STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
    stats.round(1).to_csv(STATS_PATH)

    print(f"Total chunks: {len(df):,}")
    print(df["chunk_type"].value_counts().to_string())
    print("\nChunks per company:")
    print(df.groupby(["ticker", "chunk_type"]).size().unstack().to_string())
    print("\nWords per chunk:")
    print(df.groupby("chunk_type")["words"].describe(percentiles=[0.05, 0.5, 0.95]).round(0).to_string())
    print(f"\nLongest chunk: {df['words'].max()} words")

    rng = random.Random(1)
    for kind in ["text", "table_row"]:
        print(f"\n--- Two random {kind} chunks ---")
        pool = [r for r in records if r["chunk_type"] == kind]
        for r in rng.sample(pool, min(2, len(pool))):
            print(f"\n{r['text'][:700]}")
    print(f"\nChunks saved to {OUT_PATH}; stats saved to {STATS_PATH}")


if __name__ == "__main__":
    main()