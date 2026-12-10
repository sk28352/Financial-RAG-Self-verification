"""
Step 6: run the self-verification agent on a question split.

For every model, each question goes through the LangGraph agent (src/agent/graph.py).
Its first draft is identical to the static RAG answer, so the output records both the
draft outcome and the final outcome; a change between them is a "flip".

Labels used in the summary come from each model's own closed-book probe
(results/runs/<split>/<model>__closed_book.jsonl): a forecast that agrees with the filing
makes the question consistent FOR THAT MODEL, one that conflicts makes it contradictory.

Every LLM call and NLI score is cached, so reruns and threshold changes are cheap.

Run from the repo root (Ollama running, OPENROUTER_API_KEY in .env):
    python scripts/run_agent.py --split dev --models qwen/qwen3-32b
    python scripts/run_agent.py --split dev --thresholds 0.3 0.5 0.7     # tune on dev only
    python scripts/run_agent.py --split dev --verifier nli               # first version, NLI on every claim
    python scripts/run_agent.py --split dev --verifier selfconsistency
    python scripts/run_agent.py --split test --threshold 0.5 --models <all four>   # summary hidden
"""

import argparse
import json
import sys
import time
from pathlib import Path

import pandas as pd
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make "src" importable
from src.agent.graph import build_agent, run_question  # noqa: E402
from src.evaluation.scoring import contains_number, score  # noqa: E402
from src.retrieval.retriever import Retriever  # noqa: E402

GOLD = Path("data/gold")
RUNS = Path("results/runs")
MODELS = ["qwen/qwen3-32b", "deepseek/deepseek-v4-flash", "openai/gpt-4o-mini", "anthropic/claude-haiku-5.5"]


def probe_labels(split, slug):
    """id -> 'consistent' | 'contradictory' | None, from the model's own closed-book run."""
    path = RUNS / split / f"{slug}__closed_book.jsonl"
    if not path.exists():
        return {}
    out = {}
    for line in path.open(encoding="utf-8"):
        r = json.loads(line)
        out[r["id"]] = {"agrees": "consistent", "conflicts": "contradictory"}.get(r.get("prior_status"))
    return out


def make_verifier(kind, threshold):
    if kind == "retry_only":
        return None
    if kind in ("nli", "nli_decomp"):
        from src.verifiers.nli import NLIVerifier
        return NLIVerifier(threshold=threshold)
    from src.verifiers.self_consistency import SelfConsistencyVerifier
    return SelfConsistencyVerifier(threshold=threshold)


def run(split, model, verifier_kind, threshold, questions, retriever, verifier):
    slug = model.replace("/", "_")
    labels = probe_labels(split, slug)
    group_value = {q["group"]: q["gold_value"] for q in questions if q["question_type"] == "value"}
    app = build_agent(model, retriever, verifier, verifier_kind)
    records = []
    for q in tqdm(questions, desc=f"{model} agent[{verifier_kind} {threshold}]"):
        started = time.time()
        state = run_question(app, q)
        target = q.get("gold_value", group_value.get(q["group"]))
        draft, final = score(q, state["draft_response"]), score(q, state["final_response"])
        any_hit = any(contains_number(c["text"], target) for c in state["chunks"]) if target is not None else None
        records.append({
            "id": q["id"], "ticker": q["ticker"], "question_type": q["question_type"], "model": model,
            "condition": f"agent_{verifier_kind}", "threshold": threshold,
            "candidate_label": q["candidate_label"], "probe_label": labels.get(q["id"]),
            "gold": q.get("gold_value", q.get("gold_direction")),
            "draft_response": state["draft_response"], "draft_outcome": draft["outcome"],
            "final_response": state["final_response"], "outcome": final["outcome"], "parsed": final["parsed"],
            "decision": state["decision"], "retries": state.get("retries", 0),
            "final_chunks_hit": any_hit, "tokens": state.get("tokens", 0),
            "llm_seconds": round(state.get("llm_seconds", 0.0), 2),
            "verify_seconds": round(state.get("verify_seconds", 0.0), 2),
            "wall_seconds": round(time.time() - started, 2), "steps": state["steps"],
        })
    out = RUNS / split / f"{slug}__agent_{verifier_kind}_t{threshold}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r, default=str) + "\n")
    return records


def report(df):
    pct = lambda s: (100 * s).round(0).astype(int).astype(str) + "%"  # noqa: E731
    keys = ["model", "threshold"]
    print("\n=== Draft (= static RAG) vs final (agent): share correct ===")
    t = df.groupby(keys).agg(draft_correct=("draft_outcome", lambda s: (s == "correct").mean()),
                             final_correct=("outcome", lambda s: (s == "correct").mean()),
                             final_abstained=("outcome", lambda s: (s == "abstained").mean()),
                             final_wrong=("outcome", lambda s: s.isin(["incorrect", "partial"]).mean()),
                             mean_retries=("retries", "mean"))
    for c in ["draft_correct", "final_correct", "final_abstained", "final_wrong"]:
        t[c] = pct(t[c])
    print(t.round(2).to_string())

    print("\n=== Flips: draft outcome -> final outcome (counts) ===")
    print(pd.crosstab([df["model"], df["threshold"], df["draft_outcome"]], df["outcome"]).to_string())

    lab = df[df["probe_label"].notna()]
    if len(lab):
        print("\n=== Right -> wrong and wrong -> right by the model's own label ===")
        f = lab.assign(fixed=(lab["draft_outcome"] != "correct") & (lab["outcome"] == "correct"),
                       broke=(lab["draft_outcome"] == "correct") & (lab["outcome"] != "correct"))
        print(f.groupby(keys + ["probe_label"]).agg(n=("id", "count"), fixed=("fixed", "sum"),
                                                    broke=("broke", "sum")).to_string())

    print("\n=== Cost and speed per question ===")
    print(df.groupby(keys).agg(tokens=("tokens", "mean"), llm_s=("llm_seconds", "mean"),
                               verify_s=("verify_seconds", "mean"), wall_s=("wall_seconds", "mean")).round(2).to_string())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    ap.add_argument("--models", nargs="+", default=MODELS)
    ap.add_argument("--verifier", default="nli_decomp", choices=["nli_decomp", "nli", "selfconsistency", "retry_only"],
                    help="nli_decomp (default): NLI with decomposed checks for direction answers; "
                         "nli: the first version, NLI on every claim directly; selfconsistency: sampling; "
                         "retry_only: no verification, re-retrieve only when the model abstains (ablation)")
    ap.add_argument("--threshold", type=float, default=None)
    ap.add_argument("--thresholds", type=float, nargs="+", default=None, help="several thresholds (dev only)")
    ap.add_argument("--show-results", action="store_true", help="print summaries for the test split")
    args = ap.parse_args()

    default = {"selfconsistency": 0.6, "retry_only": 0.0}.get(args.verifier, 0.5)
    thresholds = args.thresholds or [args.threshold if args.threshold is not None else default]
    if args.split == "test" and len(thresholds) > 1:
        raise SystemExit("Tune thresholds on dev only; pass a single --threshold for test.")

    questions = [json.loads(l) for l in (GOLD / f"{args.split}.jsonl").open(encoding="utf-8")]
    retriever = Retriever()
    all_records = []
    for threshold in thresholds:
        verifier = make_verifier(args.verifier, threshold)
        for model in args.models:
            try:
                all_records += run(args.split, model, args.verifier, threshold, questions, retriever, verifier)
            except RuntimeError as err:
                print(f"\nSkipping {model}: {err}\n")
    if not all_records:
        raise SystemExit("No results.")
    if args.split == "test" and not args.show_results:
        print(f"\nSaved {len(all_records)} test-set agent results (summary hidden until analysis).")
        return
    report(pd.DataFrame(all_records))
    print(f"\nRuns saved to {RUNS / args.split}")


if __name__ == "__main__":
    main()
