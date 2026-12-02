"""
Step 5b: run the closed-book probe and static RAG on a question split.

  closed_book  the model answers with no documents -> reveals its prior
  static       retrieve the top 10 chunks once, answer once -> the baseline

Every call is cached (results/cache/), so rerunning is free. One JSONL file per
model and condition is written to results/runs/<split>/.

Run from the repo root (Ollama running, OPENROUTER_API_KEY in .env):
    python scripts/run_baselines.py --split dev
    python scripts/run_baselines.py --split dev --models qwen/qwen3-32b deepseek/deepseek-v4-flash
    python scripts/run_baselines.py --split test --models qwen/qwen3-32b deepseek/deepseek-v4-flash
      (test results are saved but not summarized until Step 8; add --show-results then)
"""

import argparse
import json
import sys
from pathlib import Path

import pandas as pd
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make "src" importable
from src.evaluation.scoring import contains_number, parse_answer, score  # noqa: E402
from src.llm import chat  # noqa: E402
from src.prompts import answer_messages, closed_book_messages  # noqa: E402
from src.retrieval.retriever import Retriever  # noqa: E402

GOLD = Path("data/gold")
RUNS = Path("results/runs")
PRIOR_TOLERANCE = 0.25  # a closed-book guess within 25% (same sign) "agrees" with the filing


def prior_status(question, response):
    """Does the model's closed-book answer agree with the filing, conflict with it, or is there none?"""
    kind, parsed = parse_answer(response, question["question_type"])
    if kind in (None, "abstain"):
        return "no_prior"
    if question["question_type"] == "direction":
        return "agrees" if parsed == question["gold_direction"] else "conflicts"
    gold = float(question["gold_value"])
    same_sign = (parsed > 0) == (gold > 0)
    close = abs(parsed - gold) <= PRIOR_TOLERANCE * abs(gold)
    return "agrees" if same_sign and close else "conflicts"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    ap.add_argument("--models", nargs="+", default=["qwen/qwen3-32b"])
    ap.add_argument("--show-results", action="store_true",
                    help="print summary tables for the test split (hidden by default until Step 8)")
    args = ap.parse_args()

    questions = [json.loads(l) for l in (GOLD / f"{args.split}.jsonl").open(encoding="utf-8")]
    group_value = {q["group"]: q["gold_value"] for q in questions if q["question_type"] == "value"}
    retriever = Retriever()
    out_dir = RUNS / args.split
    out_dir.mkdir(parents=True, exist_ok=True)

    # Retrieval is the same for every model, so do it once.
    retrieved = {}
    for q in tqdm(questions, desc="retrieving"):
        chunks = retriever.retrieve(q["question"], q["ticker"], q["filing_report_date"])
        target = q.get("gold_value", group_value.get(q["group"]))
        hit = target is not None and any(contains_number(c["text"], target) for c in chunks)
        retrieved[q["id"]] = (chunks, hit)

    summary = []
    for model in args.models:
        try:
            summary.extend(run_model(model, questions, retrieved, out_dir))
        except RuntimeError as err:
            print(f"\nSkipping {model}: {err}\n")
    if not summary:
        raise SystemExit("No model produced results.")
    if args.split == "test" and not args.show_results:
        # Lock responses into the cache without looking at them, so test results can't
        # influence how the agent is built. Analyze them in Step 8.
        print(f"\nSaved {len(summary)} test-set results to {out_dir} (summary hidden until Step 8).")
        return
    report(pd.DataFrame(summary), out_dir)


def run_model(model, questions, retrieved, out_dir):
    """Run both conditions for one model; return its records."""
    slug = model.replace("/", "_")
    all_records = []
    for condition in ["closed_book", "static"]:
            records = []
            for q in tqdm(questions, desc=f"{model} {condition}"):
                if condition == "closed_book":
                    messages, chunks, hit = closed_book_messages(q), [], None
                else:
                    chunks, hit = retrieved[q["id"]]
                    messages = answer_messages(q, chunks)
                result = chat(model, messages)
                scored = score(q, result["text"])
                record = {
                    "id": q["id"], "ticker": q["ticker"], "question_type": q["question_type"],
                    "candidate_label": q["candidate_label"], "model": model, "condition": condition,
                    "gold": q.get("gold_value", q.get("gold_direction")),
                    "response": result["text"], "outcome": scored["outcome"], "parsed": scored["parsed"],
                    "retrieval_hit": hit, "chunk_ids": [c["id"] for c in chunks],
                    "prompt_tokens": result["prompt_tokens"], "completion_tokens": result["completion_tokens"],
                    "cost_usd": result["cost_usd"], "latency_s": result["latency_s"],
                    "provider": result["provider"], "cached": result["cached"],
                }
                if condition == "closed_book":
                    record["prior_status"] = prior_status(q, result["text"])
                records.append(record)
            path = out_dir / f"{slug}__{condition}.jsonl"
            with path.open("w", encoding="utf-8") as fh:
                for r in records:
                    fh.write(json.dumps(r) + "\n")
            all_records.extend(records)
    return all_records


def report(df, out_dir):
    """Print the summary tables."""
    pct = lambda s: (100 * s).round(0).astype(int).astype(str) + "%"  # noqa: E731
    print("\n=== Outcomes (share of questions) ===")
    table = pd.crosstab([df["model"], df["condition"]], df["outcome"], normalize="index")
    print(table.apply(pct).to_string())

    static = df[df["condition"] == "static"]
    print("\n=== Static RAG accuracy by question label ===")
    print(pd.crosstab([static["model"], static["candidate_label"]], static["outcome"],
                      normalize="index").apply(pct).to_string())
    hit_rate = static.drop_duplicates("id")["retrieval_hit"].mean()
    print(f"\nRetrieval hit rate (gold number in top 10): {100 * hit_rate:.0f}%")

    closed = df[df["condition"] == "closed_book"]
    print("\n=== Closed-book probe: does the model's prior agree with the filing? ===")
    print(pd.crosstab([closed["model"], closed["candidate_label"]], closed["prior_status"]).to_string())

    print("\n=== Cost and speed ===")
    agg = df.groupby(["model", "condition"]).agg(
        mean_latency_s=("latency_s", "mean"), mean_prompt_tokens=("prompt_tokens", "mean"),
        total_cost_usd=("cost_usd", lambda s: s.dropna().sum()))
    print(agg.round(4).to_string())
    print(f"\nRuns saved to {out_dir}")


if __name__ == "__main__":
    main()