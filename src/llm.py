"""
OpenRouter LLM client with caching and logging.

- Every call is cached on disk (results/cache/), keyed by model + messages + settings,
  so rerunning an experiment is free and gives identical results.
- Each result records tokens, latency, cost (when OpenRouter reports it) and which
  provider served the request, for the methodology section.
- Temperature 0 and "thinking" disabled by default, so runs are as deterministic as possible.
- `sample` distinguishes repeated draws at temperature > 0 (self-consistency), so each
  draw gets its own cache entry.
"""

import hashlib
import json
import os
import re
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

CACHE_DIR = Path("results/cache")
_client = None


def client():
    global _client
    if _client is None:
        load_dotenv()
        key = os.getenv("OPENROUTER_API_KEY")
        if not key:
            raise SystemExit("OPENROUTER_API_KEY is missing from your .env file.")
        _client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=key)
    return _client


def chat(model, messages, temperature=0.0, max_tokens=400, use_cache=True, sample=0):
    """Send a chat request; return a dict with text, tokens, latency, cost, provider."""
    settings = {"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens}
    if sample:
        settings["sample"] = sample  # sample 0 keeps the same cache key as before
    key = hashlib.sha256(json.dumps(settings, sort_keys=True).encode()).hexdigest()
    path = CACHE_DIR / f"{key}.json"
    if use_cache and path.exists():
        return dict(json.loads(path.read_text(encoding="utf-8")), cached=True)

    last_error = None
    for attempt in range(4):
        try:
            started = time.time()
            resp = client().chat.completions.create(
                model=model, messages=messages, temperature=temperature, max_tokens=max_tokens,
                extra_body={"reasoning": {"enabled": False}, "usage": {"include": True}},
            )
            latency = time.time() - started
            break
        except Exception as err:
            # Errors like "model not found" or "bad key" won't fix themselves; stop right away.
            if getattr(err, "status_code", None) in (400, 401, 403, 404):
                raise RuntimeError(f"LLM call rejected ({err.status_code}): {err}") from err
            last_error = err  # network hiccups, rate limits: wait and retry
            time.sleep(2 ** attempt)
    else:
        raise RuntimeError(f"LLM call failed after retries: {last_error}")

    text = resp.choices[0].message.content or ""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()  # just in case
    usage = resp.usage
    result = {
        "text": text,
        "model": model,
        "provider": getattr(resp, "provider", None),
        "prompt_tokens": getattr(usage, "prompt_tokens", None),
        "completion_tokens": getattr(usage, "completion_tokens", None),
        "cost_usd": getattr(usage, "cost", None),
        "latency_s": round(latency, 2),
    }
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result), encoding="utf-8")
    return dict(result, cached=False)
