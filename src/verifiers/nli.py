"""
NLI verifier: does a piece of evidence support a claim?

An NLI (natural language inference) model reads a premise (an evidence chunk) and a
hypothesis (a claim such as "Merck's net income for the quarter ended March 31, 2026
was -4,240 million USD") and outputs probabilities for entailment / neutral /
contradiction. A claim counts as supported if ANY of the given chunks entails it
with probability >= the threshold (tuned on the dev set only).

Runs locally on CPU via Hugging Face transformers. The model is downloaded once
(cached by Hugging Face outside the project folder).
"""

import time

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

LARGE = "MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli"
BASE = "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli"
MAX_TOKENS = 512


class NLIVerifier:
    def __init__(self, model_name=LARGE, threshold=0.5):
        self.model_name = model_name
        self.threshold = threshold
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.model.eval()
        # Label order differs between NLI models, so read it from the model's config.
        labels = {v.lower(): int(k) for k, v in self.model.config.id2label.items()}
        self.entail_idx = labels["entailment"]
        self.contra_idx = labels["contradiction"]

    @torch.no_grad()
    def scores(self, premises, hypothesis):
        """Entailment and contradiction probabilities of `hypothesis` for each premise."""
        batch = self.tokenizer(premises, [hypothesis] * len(premises), truncation="only_first",
                               max_length=MAX_TOKENS, padding=True, return_tensors="pt")
        probs = torch.softmax(self.model(**batch).logits, dim=-1)
        return [{"entailment": float(p[self.entail_idx]), "contradiction": float(p[self.contra_idx])}
                for p in probs]

    def verify(self, claim, chunks):
        """Check one claim against a list of chunk texts; return verdict details."""
        if not chunks:
            return {"supported": False, "best_entailment": 0.0, "best_chunk": None, "seconds": 0.0}
        started = time.time()
        s = self.scores(chunks, claim)
        best = max(range(len(s)), key=lambda i: s[i]["entailment"])
        return {
            "supported": s[best]["entailment"] >= self.threshold,
            "best_entailment": round(s[best]["entailment"], 4),
            "max_contradiction": round(max(x["contradiction"] for x in s), 4),
            "best_chunk": best,
            "seconds": round(time.time() - started, 2),
        }