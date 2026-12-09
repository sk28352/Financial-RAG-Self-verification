"""
NLI verifier: does a piece of evidence support a claim?

An NLI (natural language inference) model reads a premise (an evidence chunk) and a
hypothesis (a claim such as "Merck's net income ... was -4,240 million USD") and
outputs probabilities for entailment / neutral / contradiction. A claim counts as
supported if ANY of the given chunks entails it with probability >= the threshold
(tuned on the dev set only).

Runs locally on CPU via Hugging Face transformers. Scores are cached on disk
(results/cache/nli/), so reruns with a different threshold cost almost nothing.
"""

import hashlib
import json
import time
from pathlib import Path

LARGE = "MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli"
BASE = "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli"
MAX_TOKENS = 512
CACHE_DIR = Path("results/cache/nli")


class NLIVerifier:
    def __init__(self, model_name=BASE, threshold=0.5):
        self.model_name = model_name
        self.threshold = threshold
        self._model = None  # loaded on first use, so cached runs never load it

    def _load(self):
        if self._model is None:
            import torch  # noqa: F401
            from transformers import AutoModelForSequenceClassification, AutoTokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self._model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
            self._model.eval()
            labels = {v.lower(): int(k) for k, v in self._model.config.id2label.items()}
            self.entail_idx, self.contra_idx = labels["entailment"], labels["contradiction"]

    def _score_uncached(self, premises, hypothesis):
        import torch
        self._load()
        with torch.no_grad():
            batch = self.tokenizer(premises, [hypothesis] * len(premises), truncation="only_first",
                                   max_length=MAX_TOKENS, padding=True, return_tensors="pt")
            probs = torch.softmax(self._model(**batch).logits, dim=-1)
        return [{"entailment": float(p[self.entail_idx]), "contradiction": float(p[self.contra_idx])}
                for p in probs]

    def scores(self, premises, hypothesis):
        """Entailment and contradiction probabilities of `hypothesis` for each premise (cached)."""
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        keys = [hashlib.sha256(json.dumps([self.model_name, p, hypothesis]).encode()).hexdigest() for p in premises]
        out, missing = [None] * len(premises), []
        for i, key in enumerate(keys):
            path = CACHE_DIR / f"{key}.json"
            if path.exists():
                out[i] = json.loads(path.read_text(encoding="utf-8"))
            else:
                missing.append(i)
        if missing:
            fresh = self._score_uncached([premises[i] for i in missing], hypothesis)
            for i, s in zip(missing, fresh):
                (CACHE_DIR / f"{keys[i]}.json").write_text(json.dumps(s), encoding="utf-8")
                out[i] = s
        return out

    def verify(self, claim, chunks):
        """Check one claim against a list of chunk texts; return verdict details."""
        if not chunks:
            return {"supported": False, "best_entailment": 0.0, "max_contradiction": 0.0, "best_chunk": None, "seconds": 0.0}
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
