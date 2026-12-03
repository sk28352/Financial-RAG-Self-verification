"""
Step 6a: sanity-check the NLI verifier on hand-made cases before building the agent.

Each case pairs a real evidence row with a claim that is true, uses the wrong year's
column, has the wrong sign, or is unrelated. A useful verifier should give high
entailment only to the true claims. Also measures speed on CPU.

Run from the repo root:
    python scripts/test_nli.py            # large model
    python scripts/test_nli.py --base     # smaller, faster model
"""

import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make "src" importable
from src.verifiers.nli import BASE, LARGE, NLIVerifier  # noqa: E402

MERCK = ("Merck & Co. | 10-Q for the quarter ended 2026-03-31 | Table: CONDENSED CONSOLIDATED STATEMENT OF "
         "OPERATIONS (Unaudited, $ in millions except per share amounts) | Units: USD millions (except per-share "
         "amounts) | Net (Loss) Income Attributable to Merck & Co., Inc. | Three Months Ended March 31, 2026: -4,240 | "
         "Three Months Ended March 31, 2025: 5,079")
CVS = ("CVS Health | 10-Q for the quarter ended 2026-03-31 | Table: Summary of Consolidated Financial Results | "
       "Units: USD millions | Total revenues | Three Months Ended March 31, 2026: 100,426 | "
       "Three Months Ended March 31, 2025: 94,588")
TEXT = ("Merck & Co. | 10-Q for the quarter ended 2026-03-31 | Section: Item 2. Management's Discussion and Analysis\n"
        "Dividends paid to stockholders were $2.1 billion in both the first three months of 2026 and 2025.")

M_CLAIM = "Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2026 was {} million USD."
CASES = [
    ("true value", MERCK, M_CLAIM.format("-4,240"), True),
    ("prior-year column (trap)", MERCK, M_CLAIM.format("5,079"), False),
    ("wrong sign", MERCK, M_CLAIM.format("4,240"), False),
    ("made-up number", MERCK, M_CLAIM.format("3,912"), False),
    ("true direction", MERCK, "Merck's net income attributable to Merck for the quarter ended March 31, 2026 "
                              "decreased compared with the same quarter a year earlier.", True),
    ("wrong direction", MERCK, "Merck's net income attributable to Merck for the quarter ended March 31, 2026 "
                               "increased compared with the same quarter a year earlier.", False),
    ("true value, other company", CVS, "CVS Health's total revenue for the quarter ended March 31, 2026 "
                                       "was 100,426 million USD.", True),
    ("unrelated evidence", TEXT, M_CLAIM.format("-4,240"), False),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", action="store_true", help="use the smaller base model")
    args = ap.parse_args()
    name = BASE if args.base else LARGE

    started = time.time()
    verifier = NLIVerifier(name)
    print(f"Loaded {name} in {time.time() - started:.0f}s\n")

    correct = 0
    for label, premise, claim, should_support in CASES:
        r = verifier.verify(claim, [premise])
        ok = r["supported"] == should_support
        correct += ok
        print(f"{'OK ' if ok else 'XX '} {label:28} entailment={r['best_entailment']:.3f} "
              f"contradiction={r['max_contradiction']:.3f}  ({r['seconds']:.2f}s)")
    print(f"\n{correct}/{len(CASES)} cases judged as expected at threshold {verifier.threshold}")

    started = time.time()
    verifier.verify(M_CLAIM.format("-4,240"), [MERCK, CVS, TEXT] * 4)  # 12 chunks, a realistic batch
    print(f"Speed: 12 chunks verified in {time.time() - started:.1f}s on CPU")


if __name__ == "__main__":
    main()