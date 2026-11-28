"""
Ask the index a question and see what comes back (a quick retrieval check).

Run from the repo root:
    python scripts/query_index.py "What was Merck's net income in the first quarter of 2026?" --ticker MRK
    python scripts/query_index.py "What was Merck's net income in the first quarter of 2026?" --ticker MRK --period 2026-03-31

--period restricts the search to the filing whose reporting period ends on that date
(the 10-Q for a quarter, the 10-K for a fiscal year): "filing-scoped retrieval".
"""

import argparse

import chromadb
import ollama

QUERY_PREFIX = "search_query: "


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("question")
    ap.add_argument("--ticker", default=None, help="only search this company's filings")
    ap.add_argument("--period", default=None, help="filing period end date, e.g. 2026-03-31")
    ap.add_argument("--k", type=int, default=5)
    args = ap.parse_args()

    collection = chromadb.PersistentClient(path="chroma_db").get_collection("filings")
    vector = ollama.embed(model="nomic-embed-text", input=[QUERY_PREFIX + args.question])["embeddings"][0]
    filters = []
    if args.ticker:
        filters.append({"ticker": args.ticker})
    if args.period:
        filters.append({"report_date": args.period})
    where = filters[0] if len(filters) == 1 else ({"$and": filters} if filters else None)
    result = collection.query(query_embeddings=[vector], n_results=args.k, where=where)

    for rank, (doc, meta, dist) in enumerate(
        zip(result["documents"][0], result["metadatas"][0], result["distances"][0]), 1
    ):
        print(f"\n#{rank}  distance={dist:.3f}  {meta['ticker']} {meta['form']} {meta['report_date']} "
              f"({meta['chunk_type']})")
        print(doc[:600])


if __name__ == "__main__":
    main()