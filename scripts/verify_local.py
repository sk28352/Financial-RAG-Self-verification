"""
Check that the local project is intact and still works.

Run from the repo root (conda env "finrag" active):
    python scripts/verify_local.py          # offline checks only (free, ~1 minute)
    python scripts/verify_local.py --live   # also tests Ollama + ChromaDB retrieval, the NLI model,
                                            # and one OpenRouter call (should come from cache = free)
"""

import argparse
import glob
import hashlib
import json
import os
import py_compile
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))


def load(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh]


def offline():
    print("\n=== 1. Files present ===")
    expected = ["src/llm.py", "src/prompts.py", "src/prompts_agent.py", "src/agent/graph.py",
                "src/evaluation/scoring.py", "src/retrieval/retriever.py", "src/verifiers/nli.py",
                "src/verifiers/self_consistency.py", "src/ingest/parse_filing.py",
                "scripts/run_baselines.py", "scripts/run_agent.py", "scripts/analyze_results.py",
                "scripts/error_cases.py", "data/gold/dev.jsonl", "data/gold/test.jsonl",
                "data/processed/chunks.jsonl", "data/raw/filings/manifest.csv", ".env", ".gitignore"]
    missing = [f for f in expected if not Path(f).exists()]
    check("key files exist", not missing, f"missing: {missing}" if missing else f"{len(expected)} files")
    check("chroma_db folder exists", Path("chroma_db").is_dir())
    check("results/cache exists (cached LLM/NLI calls)", Path("results/cache").is_dir())

    print("\n=== 2. Code compiles ===")
    bad = []
    for f in glob.glob("src/**/*.py", recursive=True) + glob.glob("scripts/*.py"):
        try:
            py_compile.compile(f, doraise=True)
        except py_compile.PyCompileError as e:
            bad.append(f"{f}: {e.msg.splitlines()[0]}")
    check("all .py files compile", not bad, "; ".join(bad))

    print("\n=== 3. Imports ===")
    for mod in ["pandas", "matplotlib", "langgraph", "chromadb", "ollama", "openai", "transformers",
                "torch", "rank_bm25", "tqdm", "dotenv"]:
        try:
            __import__(mod)
            check(f"import {mod}", True)
        except Exception as e:  # noqa: BLE001
            check(f"import {mod}", False, str(e)[:80])
    try:
        from src.agent.graph import build_agent  # noqa: F401
        from src.evaluation.scoring import score  # noqa: F401
        check("import project modules (src.*)", True)
    except Exception as e:  # noqa: BLE001
        check("import project modules (src.*)", False, str(e)[:120])

    print("\n=== 4. Scoring logic ===")
    from src.evaluation.scoring import contains_number, parse_number, score
    qv = {"question_type": "value", "gold_value": -821}
    cases = [parse_number("(4,240)") == -4240, parse_number("$4.24 billion") == 4240,
             score(qv, "ANSWER: -821")["outcome"] == "correct", score(qv, "ANSWER: -887")["outcome"] == "incorrect",
             score(qv, "ANSWER: 821")["outcome"] == "partial", contains_number("Total: -887 |", -887)]
    check("scoring unit checks", all(cases), f"{sum(cases)}/{len(cases)}")

    print("\n=== 5. Data ===")
    dev, test = load("data/gold/dev.jsonl"), load("data/gold/test.jsonl")
    check("question counts", (len(dev), len(test)) == (20, 101), f"dev {len(dev)}, test {len(test)}")
    check("no dev/test overlap", not ({q["group"] for q in dev} & {q["group"] for q in test}))
    n_chunks = sum(1 for _ in open("data/processed/chunks.jsonl", encoding="utf-8"))
    check("chunk count", n_chunks == 51607, f"{n_chunks}")
    filings = [p for p in Path("data/raw/filings").rglob("*") if p.is_file() and p.name != "manifest.csv"]
    check("raw filings", len(filings) == 88, f"{len(filings)} files")

    print("\n=== 6. Runs ===")
    for split, qs in [("dev", dev), ("test", test)]:
        files = sorted(glob.glob(f"results/runs/{split}/*.jsonl"))
        want = 36 if split == "dev" else 24
        check(f"{split}: run files", len(files) == want, f"{len(files)} (expected {want})")
        ids, Q, mismatch = {q["id"] for q in qs}, {q["id"]: q for q in qs}, []
        for f in files:
            recs = load(f)
            if {r["id"] for r in recs} != ids:
                mismatch.append(os.path.basename(f) + " (ids)")
                continue
            for r in recs:
                resp = r.get("final_response", r.get("response"))
                if resp is not None and score(Q[r["id"]], resp)["outcome"] != r["outcome"]:
                    mismatch.append(os.path.basename(f) + " (rescore)")
                    break
        check(f"{split}: every run complete and re-scores identically", not mismatch, ", ".join(mismatch))

    print("\n=== 7. Analysis reproduces the saved results ===")
    saved = {f: hashlib.md5(Path(f"results/analysis/{f}").read_bytes()).hexdigest()
             for f in ["summary_test.csv", "tests_test.csv", "flips_test.csv"] if Path(f"results/analysis/{f}").exists()}
    import pandas as pd
    before = {f: pd.read_csv(f"results/analysis/{f}") for f in saved}
    out = subprocess.run([sys.executable, "scripts/analyze_results.py"], capture_output=True, text=True)
    check("analyze_results.py runs", out.returncode == 0, out.stderr.strip().splitlines()[-1] if out.returncode else "")
    for f, df in before.items():
        same = df.round(6).equals(pd.read_csv(f"results/analysis/{f}").round(6))
        check(f"{f} unchanged after re-running", same)
    s = pd.read_csv("results/analysis/summary_test.csv")
    pooled = s.groupby("condition")["correct"].mean().round(3).to_dict()
    check("headline: static 91.6%, retry-only 97.5%", abs(pooled.get("static", 0) - 0.916) < 0.002
          and abs(pooled.get("agent_retry_only", 0) - 0.975) < 0.002, str(pooled))

    print("\n=== 8. Notebooks ===")
    for nb in sorted(glob.glob("notebooks/*.ipynb")):
        j = json.load(open(nb, encoding="utf-8"))
        errs = sum(1 for c in j["cells"] if c["cell_type"] == "code"
                   for o in c.get("outputs", []) if o.get("output_type") == "error")
        check(f"{os.path.basename(nb)} has no error outputs", errs == 0)


def live():
    print("\n=== 9. Live: Ollama + ChromaDB retrieval ===")
    from src.retrieval.retriever import Retriever
    from src.evaluation.scoring import contains_number
    q = load("data/gold/test.jsonl")[0]
    try:
        chunks = Retriever().retrieve(q["question"], q["ticker"], q["filing_report_date"])
        check("retrieval returns 10 chunks from the right filing", len(chunks) == 10, q["id"])
        static = [r for r in load(sorted(glob.glob("results/runs/test/*__static.jsonl"))[0]) if r["id"] == q["id"]][0]
        check("same chunks as the saved static run", [c["id"] for c in chunks] == static["chunk_ids"])
    except Exception as e:  # noqa: BLE001
        check("retrieval", False, f"{e} -- is Ollama running? (ollama serve)")
        return

    print("\n=== 10. Live: NLI verifier ===")
    try:
        from src.verifiers.nli import NLIVerifier
        v = NLIVerifier().verify("Intel's net income for the quarter was -887 million USD.",
                                 ["Intel | 10-Q | Net income (loss) | Three Months Ended Mar 29, 2025: -887"])
        check("NLI model loads and scores", "best_entailment" in v, f"entailment {v['best_entailment']:.2f}")
    except Exception as e:  # noqa: BLE001
        check("NLI verifier", False, str(e)[:120])

    print("\n=== 11. Live: OpenRouter call (should be cached = free) ===")
    try:
        from src.llm import chat
        from src.prompts import answer_messages
        r = chat(static["model"], answer_messages(q, chunks))
        check("cached response identical to the saved static answer",
              r["cached"] and r["text"] == static["response"], f"cached={r['cached']}")
    except Exception as e:  # noqa: BLE001
        check("OpenRouter call", False, str(e)[:120])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true")
    args = ap.parse_args()
    offline()
    if args.live:
        live()
    n_fail = RESULTS.count(False)
    print(f"\n{len(RESULTS) - n_fail} passed, {n_fail} failed")
