"""
Step 9: write every interesting case to a readable file for the error analysis.

For each agent variant and model, lists:
  - BROKE:        static RAG was correct, the agent was not
  - FIXED:        static RAG was wrong or abstained, the agent was correct
  - HALLUCINATED: the agent's final answer is a wrong number or direction
with the question, gold answer, draft and final responses, and every verification step
(claim, entailment score, extracted values, retries).

Run from the repo root:
    python scripts/error_cases.py              # test split
Writes results/analysis/error_cases_<split>.md
"""

import argparse
import json
from pathlib import Path

RUNS, GOLD, OUT = Path("results/runs"), Path("data/gold"), Path("results/analysis")


def verify_lines(steps):
    lines = []
    for s in steps:
        if s["node"] == "rewrite":
            lines.append(f"  - rewrite query: `{s['query']}`")
        elif s["node"] == "verify":
            if s.get("skipped"):
                lines.append(f"  - verify skipped ({s['skipped']})")
                continue
            bits = [f"supported={s.get('supported')}"]
            for k in ("best_entailment", "agreement", "values", "direction_matches", "prior_grounded"):
                if k in s:
                    bits.append(f"{k}={s[k]}")
            lines.append(f"  - verify: {', '.join(bits)}")
            if s.get("claim"):
                lines.append(f"    claim: {s['claim']}")
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="test", choices=["dev", "test"])
    args = ap.parse_args()
    questions = {q["id"]: q for q in map(json.loads, (GOLD / f"{args.split}.jsonl").open(encoding="utf-8"))}
    labels, static = {}, {}
    for path in (RUNS / args.split).glob("*__closed_book.jsonl"):
        for r in map(json.loads, path.open(encoding="utf-8")):
            labels[(r["model"], r["id"])] = {"agrees": "consistent", "conflicts": "contradictory"}.get(r.get("prior_status"), "?")
    for path in (RUNS / args.split).glob("*__static.jsonl"):
        for r in map(json.loads, path.open(encoding="utf-8")):
            static[(r["model"], r["id"])] = r

    out = [f"# Error cases ({args.split} set)\n"]
    counts = []
    for path in sorted((RUNS / args.split).glob("*__agent_*.jsonl")):
        condition = path.stem.split("__", 1)[1]
        recs = [json.loads(l) for l in path.open(encoding="utf-8")]
        groups = {"BROKE": [], "FIXED": [], "HALLUCINATED": []}
        for r in recs:
            s = static.get((r["model"], r["id"]), {})
            if s.get("outcome") == "correct" and r["outcome"] != "correct":
                groups["BROKE"].append(r)
            if s.get("outcome") != "correct" and r["outcome"] == "correct":
                groups["FIXED"].append(r)
            if r["outcome"] in ("incorrect", "partial"):
                groups["HALLUCINATED"].append(r)
        model = recs[0]["model"] if recs else path.stem
        counts.append((model, condition, {k: len(v) for k, v in groups.items()}))
        out.append(f"\n## {model}, {condition}\n")
        for kind, items in groups.items():
            out.append(f"\n### {kind} ({len(items)})\n")
            for r in items:
                q = questions.get(r["id"], {})
                s = static.get((r["model"], r["id"]), {})
                out.append(f"- **{r['id']}** ({labels.get((r['model'], r['id']), '?')}; static retrieval hit: "
                           f"{s.get('retrieval_hit')}; retries: {r.get('retries')})")
                out.append(f"  - question: {q.get('question', '?')}")
                out.append(f"  - gold: {r['gold']} | static: {s.get('outcome')} | final: {r['outcome']}")
                out.append(f"  - draft: `{r['draft_response'].strip().replace(chr(10), ' / ')[:200]}`")
                out.append(f"  - final: `{r['final_response'].strip().replace(chr(10), ' / ')[:200]}`")
                out.extend(verify_lines(r.get("steps", [])))
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"error_cases_{args.split}.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{'model':28} {'condition':30} broke fixed hallucinated")
    for model, condition, c in counts:
        print(f"{model:28} {condition:30} {c['BROKE']:5} {c['FIXED']:5} {c['HALLUCINATED']:12}")
    print(f"\nAll cases written to {path}")


if __name__ == "__main__":
    main()
