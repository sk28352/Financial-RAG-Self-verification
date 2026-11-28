"""
Embed every chunk with nomic-embed-text (via Ollama) and store it in ChromaDB.

- Resumable: chunks already in the index are skipped, so you can stop with Ctrl+C
  and rerun to continue where you left off.
- nomic-embed-text expects a task prefix: "search_document: " for chunks
  (questions will later use "search_query: ").
- Each chunk keeps its metadata (ticker, form, period, type, section) so retrieval
  can filter, e.g., only Merck's filings.

Run from the repo root (Ollama must be running):
    python scripts/build_index.py --limit 500     # quick speed test
    python scripts/build_index.py                 # everything
"""

import argparse
import json
import sys
import time
from pathlib import Path

import chromadb
import ollama
from tqdm import tqdm

CHUNKS_PATH = Path("data/processed/chunks.jsonl")
DB_PATH = "chroma_db"
COLLECTION = "filings"
EMBED_MODEL = "nomic-embed-text"
DOC_PREFIX = "search_document: "
BATCH_SIZE = 64
META_KEYS = ["ticker", "form", "report_date", "accession", "chunk_type", "section"]


def embed(texts):
    response = ollama.embed(model=EMBED_MODEL, input=[DOC_PREFIX + t for t in texts])
    return response["embeddings"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None, help="only index this many new chunks")
    args = ap.parse_args()

    try:
        embed(["connection test"])
    except Exception as err:
        sys.exit(f"Could not reach Ollama / {EMBED_MODEL}. Is Ollama running? ({err})")

    client = chromadb.PersistentClient(path=DB_PATH)
    collection = client.get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})
    done = set(collection.get(include=[])["ids"])

    chunks = [json.loads(line) for line in CHUNKS_PATH.open(encoding="utf-8")]
    todo = [c for c in chunks if c["id"] not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"Chunks total: {len(chunks):,}   already indexed: {len(done):,}   to index now: {len(todo):,}")

    started = time.time()
    for i in tqdm(range(0, len(todo), BATCH_SIZE), unit="batch"):
        batch = todo[i : i + BATCH_SIZE]
        collection.add(
            ids=[c["id"] for c in batch],
            embeddings=embed([c["text"] for c in batch]),
            documents=[c["text"] for c in batch],
            metadatas=[{k: str(c.get(k) or "") for k in META_KEYS} for c in batch],
        )

    elapsed = time.time() - started
    rate = len(todo) / elapsed if elapsed else 0
    remaining = len(chunks) - collection.count()
    print(f"\nIndexed {len(todo):,} chunks in {elapsed / 60:.1f} min ({rate:.0f} chunks/s)")
    print(f"Collection now holds {collection.count():,} chunks; {remaining:,} remaining")
    if remaining and rate:
        print(f"Estimated time for the rest: {remaining / rate / 60:.0f} min")


if __name__ == "__main__":
    main()