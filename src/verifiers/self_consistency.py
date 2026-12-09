"""
Self-consistency verifier: ask the same question several more times at a higher
temperature and check whether the samples agree with the draft answer.

Agreement suggests the model is confident; disagreement suggests a shaky answer.
Unlike NLI, it never looks at the evidence on its own, so comparing the two shows
whether checking against evidence matters more than checking for stability.
"""

from src.evaluation.scoring import parse_answer
from src.llm import chat

N_SAMPLES = 5
TEMPERATURE = 0.7


def same_answer(question_type, a, b, tolerance_frac=0.005):
    if a is None or b is None:
        return False
    if question_type == "direction":
        return a == b
    return abs(a - b) <= max(1.0, tolerance_frac * abs(b))


class SelfConsistencyVerifier:
    def __init__(self, threshold=0.6, n=N_SAMPLES):
        self.threshold = threshold
        self.n = n

    def verify(self, model, messages, question, draft_parsed):
        votes, tokens = [], 0
        for i in range(1, self.n + 1):
            r = chat(model, messages, temperature=TEMPERATURE, sample=i)
            tokens += (r["prompt_tokens"] or 0) + (r["completion_tokens"] or 0)
            kind, parsed = parse_answer(r["text"], question["question_type"])
            votes.append(parsed if kind in ("value", "direction") else None)
        agree = sum(same_answer(question["question_type"], v, draft_parsed) for v in votes) / self.n
        return {"supported": agree >= self.threshold, "agreement": round(agree, 2), "tokens": tokens}
