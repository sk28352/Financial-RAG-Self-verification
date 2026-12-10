"""
Step 8: analyze the test-set runs.

Compares static RAG with each agent variant, per model, on the same questions:
  - outcome rates (correct / hallucinated / abstained) with 95% bootstrap CIs
  - paired significance: exact McNemar test on correct vs not correct, and on hallucinated vs not
  - flips: wrong -> right (fixed) and right -> wrong (broke), split by each model's OWN
    closed-book label (consistent vs contradictory), the core of the research question
  - whether fixes came from re-retrieval (gold evidence missed by static RAG, found by the agent)
  - cost and latency per question

Inputs:  results/runs/<split>/<model>__{closed_book,static,agent_*}.jsonl
Outputs: results/analysis/*.csv and results/figures/main_*.png

Run from the repo root:
    python scripts/analyze_results.py                 # test split
    python scripts/analyze_results.py --split dev
"""

import argparse
import json
import math
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RUNS, OUT, FIG = Path("results/runs"), Path("results/analysis"), Path("results/figures")
HALLUCINATED = ("incorrect", "partial")
SEED, N_BOOT = 42, 2000
CONDITION_NAMES = {"static": "Static RAG", "agent_nli_decomp": "Agent: decomposed NLI",
                   "agent_nli": "Agent: naive NLI", "agent_selfconsistency": "Agent: self-consistency",
                   "agent_retry_only": "Agent: retry only (no verifier)"}


def load(split):
    rows, labels = [], {}
    for path in sorted((RUNS / split).glob("*.jsonl")):
        name = path.stem.split("__", 1)[1]
        recs = [json.loads(l) for l in path.open(encoding="utf-8")]
        if name == "closed_book":
            for r in recs:
                labels[(r["model"], r["id"])] = {"agrees": "consistent", "conflicts": "contradictory"}.get(r.get("prior_status"))
            continue
        condition = "static" if name == "static" else re.sub(r"_t[\d.]+$", "", name)
        for r in recs:
            rows.append({"model": r["model"], "id": r["id"], "condition": condition,
                         "question_type": r["question_type"], "outcome": r["outcome"],
                         "draft_outcome": r.get("draft_outcome"), "retrieval_hit": r.get("retrieval_hit"),
                         "tokens": r.get("tokens") if "tokens" in r else (r.get("prompt_tokens") or 0) + (r.get("completion_tokens") or 0),
                         "seconds": r.get("wall_seconds") if "wall_seconds" in r else r.get("latency_s"),
                         "retries": r.get("retries", 0)})
    df = pd.DataFrame(rows)
    if df.empty:
        raise SystemExit(f"No runs found in {RUNS / split}")
    df["label"] = [labels.get((m, i)) for m, i in zip(df["model"], df["id"])]
    df["correct"] = df["outcome"].eq("correct")
    df["hallucinated"] = df["outcome"].isin(HALLUCINATED)
    df["abstained"] = df["outcome"].eq("abstained")
    return df


def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value from the discordant counts b and c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def boot_ci(values, rng):
    values = np.asarray(values, dtype=float)
    if len(values) == 0:
        return (np.nan, np.nan)
    means = rng.choice(values, size=(N_BOOT, len(values)), replace=True).mean(axis=1)
    return tuple(np.percentile(means, [2.5, 97.5]))


def paired(df, condition):
    """Static vs one condition on the same (model, id) pairs."""
    s = df[df["condition"] == "static"].set_index(["model", "id"])
    a = df[df["condition"] == condition].set_index(["model", "id"])
    both = s.add_suffix("_s").join(a.add_suffix("_a"), how="inner")
    return both.reset_index()


def summarize(df, rng):
    rows = []
    for (model, condition), g in df.groupby(["model", "condition"]):
        lo, hi = boot_ci(g["correct"], rng)
        hlo, hhi = boot_ci(g["hallucinated"], rng)
        rows.append({"model": model, "condition": condition, "n": len(g),
                     "correct": g["correct"].mean(), "correct_ci": f"[{lo:.0%}, {hi:.0%}]",
                     "hallucinated": g["hallucinated"].mean(), "hallucinated_ci": f"[{hlo:.0%}, {hhi:.0%}]",
                     "abstained": g["abstained"].mean(),
                     "tokens_per_q": g["tokens"].mean(), "seconds_per_q": g["seconds"].mean()})
    return pd.DataFrame(rows)


def tests(df):
    rows = []
    for condition in [c for c in df["condition"].unique() if c != "static"]:
        p = paired(df, condition)
        for model, g in list(p.groupby("model")) + [("ALL (pooled)", p)]:
            for metric in ["correct", "hallucinated"]:
                b = int((g[f"{metric}_s"] & ~g[f"{metric}_a"]).sum())   # static yes, agent no
                c = int((~g[f"{metric}_s"] & g[f"{metric}_a"]).sum())   # static no, agent yes
                rows.append({"condition": condition, "model": model, "metric": metric, "n": len(g),
                             "static_rate": g[f"{metric}_s"].mean(), "agent_rate": g[f"{metric}_a"].mean(),
                             "static_only": b, "agent_only": c, "mcnemar_p": mcnemar_exact(b, c)})
    return pd.DataFrame(rows)


def flips(df):
    rows = []
    for condition in [c for c in df["condition"].unique() if c != "static"]:
        p = paired(df, condition)
        p["fixed"] = ~p["correct_s"] & p["correct_a"]
        p["broke"] = p["correct_s"] & ~p["correct_a"]
        p["label"] = p["label_s"].fillna("no label")
        for (model, label), g in list(p.groupby(["model", "label"])) + [(("ALL", lab), g) for lab, g in p.groupby("label")]:
            rows.append({"condition": condition, "model": model, "label": label, "n": len(g),
                         "static_correct": int(g["correct_s"].sum()), "fixed": int(g["fixed"].sum()),
                         "broke": int(g["broke"].sum()),
                         "broke_rate_of_correct": g["broke"].sum() / max(1, g["correct_s"].sum()),
                         "fixed_after_static_retrieval_miss": int((g["fixed"] & (g["retrieval_hit_s"] == False)).sum())})  # noqa: E712
    return pd.DataFrame(rows)


def check_drafts(df):
    """The agent's draft must equal static RAG; count any mismatches."""
    out = []
    for condition in [c for c in df["condition"].unique() if c.startswith("agent")]:
        p = paired(df, condition)
        out.append((condition, int((p["draft_outcome_a"] != p["outcome_s"]).sum()), len(p)))
    return out


def plot_main(summary, split):
    order = [c for c in CONDITION_NAMES if c in summary["condition"].unique()]
    models = sorted(summary["model"].unique())
    x, w = np.arange(len(models)), 0.8 / len(order)
    colors = ["#9AA0A6", "#654C70", "#B49BC0", "#2A7F8C", "#D9A441"]
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.2), dpi=200)
    for ax, metric, title in [(axes[0], "correct", "Correct answers"), (axes[1], "hallucinated", "Hallucinated answers")]:
        for k, cond in enumerate(order):
            vals = [summary[(summary.model == m) & (summary.condition == cond)][metric].mean() for m in models]
            bars = ax.bar(x + (k - (len(order) - 1) / 2) * w, vals, w, label=CONDITION_NAMES[cond], color=colors[k % len(colors)])
            for b, v in zip(bars, vals):
                ax.text(b.get_x() + b.get_width() / 2, v + 0.01, f"{v:.0%}", ha="center", fontsize=7)
        ax.set_xticks(x)
        ax.set_xticklabels([m.split("/")[-1] for m in models], rotation=15, ha="right")
        ax.set_title(f"{title} ({split} set)")
        ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0%}")
        ax.spines[["top", "right"]].set_visible(False)
        top = 1.08 if metric == "correct" else max(0.2, summary[metric].max() * 1.5)
        ax.set_ylim(0, top)
        step = 0.2 if metric == "correct" else (0.05 if top <= 0.3 else 0.1)
        ax.set_yticks(np.arange(0, top + 1e-9, step))
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=len(labels), fontsize=9, frameon=False)
    plt.tight_layout(rect=(0, 0.08, 1, 1))
    path = FIG / f"main_outcomes_{split}.png"
    fig.savefig(path)
    plt.close(fig)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="test", choices=["dev", "test"])
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    pd.set_option("display.width", 200)

    df = load(args.split)
    for condition, mismatches, n in check_drafts(df):
        print(f"Sanity check, {condition}: draft differs from static RAG on {mismatches} of {n} questions")

    summary = summarize(df, rng)
    t, f = tests(df), flips(df)
    summary.to_csv(OUT / f"summary_{args.split}.csv", index=False)
    t.to_csv(OUT / f"tests_{args.split}.csv", index=False)
    f.to_csv(OUT / f"flips_{args.split}.csv", index=False)

    show = summary.copy()
    for c in ["correct", "hallucinated", "abstained"]:
        show[c] = (100 * show[c]).round(1).astype(str) + "%"
    print("\n=== Outcomes per model and condition (95% bootstrap CI) ===")
    print(show[["model", "condition", "n", "correct", "correct_ci", "hallucinated", "hallucinated_ci",
                "abstained", "tokens_per_q", "seconds_per_q"]].round(2).to_string(index=False))
    print("\n=== Paired tests vs static RAG (exact McNemar) ===")
    print(t.assign(static_rate=(100 * t.static_rate).round(1), agent_rate=(100 * t.agent_rate).round(1),
                   mcnemar_p=t.mcnemar_p.round(4)).to_string(index=False))
    print("\n=== Flips by each model's own closed-book label ===")
    print(f.assign(broke_rate_of_correct=(100 * f.broke_rate_of_correct).round(1)).to_string(index=False))
    print(f"\nFigure saved to {plot_main(summary, args.split)}")
    print(f"Tables saved to {OUT}")


if __name__ == "__main__":
    main()
