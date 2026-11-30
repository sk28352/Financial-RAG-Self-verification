"""
Step 5a: choose the retrieval setup by recall@k, using tuning questions only.

Recall@k = the share of questions whose gold number appears in at least one of the
top-k retrieved chunks. No LLM is involved, so this costs nothing.

Setups compared (all retrieve from ChromaDB built in Step 3d):
  A. dense, company only            -> shows why scoping matters
  B. dense, company + filing        -> "filing-scoped retrieval"
  C. hybrid, company + filing       -> dense + BM25 keyword ranking, fused with RRF

Tuning questions = dev set + candidate questions not used in dev or test.
The test set is never touched here.

Run from the repo root (Ollama must be running):
    python scripts/eval_retrieval.py
"""

import json
import re
from pathlib import Path

import chromadb
import ollama
import pandas as pd
from rank_bm25 import BM25Okapi

GOLD = Path("data/gold")
OUT = Path("results/exploration/retrieval_eval.csv")
KS = [3, 5, 10, 15, 20]
DEPTH = 50  # candidates taken from each ranker before fusing / cutting to k
RRF_K = 60  # standard constant in reciprocal rank fusion
QUERY_PREFIX = "search_query: "


def load_tuning_questions():
    test_ids = {json.loads(l)["id"] for l in (GOLD / "test.jsonl").open(encoding="utf-8")}
    dev = [json.loads(l) for l in (GOLD / "dev.jsonl").open(encoding="utf-8")]
    dev_ids = {q["id"] for q in dev}
    extra = [q for q in map(json.loads, (GOLD / "candidates.jsonl").open(encoding="utf-8"))
             if q["id"] not in test_ids and q["id"] not in dev_ids]
    questions = dev + [dict(q, split="extra") for q in extra]
    # Direction questions have no gold number; their evidence is the value of their group.
    values = {q["group"]: q["gold_value"] for q in questions if q["question_type"] == "value"}
    for q in questions:
        q["target"] = q.get("gold_value", values.get(q["group"]))
    return [q for q in questions if q["target"] is not None]


def contains_number(text, value):
    """Does the chunk show this number (allowing ±1 for annual rounding)?"""
    for v in {abs(int(value)), abs(int(value)) + 1, abs(int(value)) - 1}:
        if re.search(rf"(?<![\d,.]){re.escape(f'{v:,}')}(?![\d,]|\.\d)", text):
            return True
    return False


def tokenize(text):
    return re.findall(r"[a-z]+|\d[\d,.]*", text.lower())


def rrf(*rankings):
    scores = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (RRF_K + rank + 1)
    return sorted(scores, key=scores.get, reverse=True)


def first_hit(ids, docs_by_id, value):
    for rank, doc_id in enumerate(ids, 1):
        if contains_number(docs_by_id[doc_id], value):
            return rank
    return None


def main():
    collection = chromadb.PersistentClient(path="chroma_db").get_collection("filings")
    questions = load_tuning_questions()
    print(f"Tuning questions: {len(questions)} "
          f"({sum(q['split'] == 'dev' for q in questions)} dev + "
          f"{sum(q['split'] == 'extra' for q in questions)} unused candidates)")

    vectors = ollama.embed(model="nomic-embed-text",
                           input=[QUERY_PREFIX + q["question"] for q in questions])["embeddings"]
    bm25_cache = {}
    rows = []
    for q, vec in zip(questions, vectors):
        company = {"ticker": q["ticker"]}
        filing = {"$and": [{"ticker": q["ticker"]}, {"report_date": q["filing_report_date"]}]}
        docs_by_id = {}

        def dense(where):
            res = collection.query(query_embeddings=[vec], n_results=DEPTH, where=where)
            docs_by_id.update(zip(res["ids"][0], res["documents"][0]))
            return res["ids"][0]

        key = (q["ticker"], q["filing_report_date"])
        if key not in bm25_cache:
            got = collection.get(where=filing, include=["documents"])
            bm25_cache[key] = (got["ids"], got["documents"], BM25Okapi([tokenize(d) for d in got["documents"]]))
        ids, docs, bm25 = bm25_cache[key]
        docs_by_id.update(zip(ids, docs))
        scores = bm25.get_scores(tokenize(q["question"]))
        keyword = [ids[i] for i in sorted(range(len(ids)), key=lambda i: -scores[i])[:DEPTH]]

        rankings = {
            "A_dense_company": dense(company),
            "B_dense_filing": dense(filing),
        }
        rankings["C_hybrid_filing"] = rrf(rankings["B_dense_filing"], keyword)
        row = {"id": q["id"], "split": q["split"], "label": q["candidate_label"], "target": q["target"]}
        for name, ranking in rankings.items():
            row[name] = first_hit(ranking, docs_by_id, q["target"])
        rows.append(row)

    df = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)

    setups = ["A_dense_company", "B_dense_filing", "C_hybrid_filing"]
    table = pd.DataFrame({s: [(df[s].notna() & (df[s] <= k)).mean() for k in KS] for s in setups},
                         index=[f"recall@{k}" for k in KS])
    print("\nRecall@k (share of questions whose gold number is in the top k):")
    print((table * 100).round(1).astype(str).add("%").to_string())
    print("\nSame, dev questions only:")
    dev = df[df["split"] == "dev"]
    print((pd.DataFrame({s: [(dev[s].notna() & (dev[s] <= k)).mean() for k in KS] for s in setups},
                        index=[f"recall@{k}" for k in KS]) * 100).round(1).astype(str).add("%").to_string())
    misses = df[df["C_hybrid_filing"].isna() | (df["C_hybrid_filing"] > 10)]
    print(f"\nQuestions the hybrid setup misses in its top 10: {len(misses)}")
    for _, r in misses.head(8).iterrows():
        print(f"  {r['id']}  target={r['target']}")
    print(f"\nPer-question ranks saved to {OUT}")


if __name__ == "__main__":
    main()