"""
Deterministic scoring: parse the model's ANSWER line and compare it with the gold answer.

Outcomes for value questions:
  correct    within tolerance: max(1, 0.5% of |gold|) USD millions (covers rounding)
  partial    right magnitude, wrong sign (e.g., 4,240 instead of -4,240)
  incorrect  any other number
  abstained  the model said INSUFFICIENT EVIDENCE (or UNKNOWN in closed-book)
  unparseable no usable ANSWER line
Direction questions: correct / incorrect / abstained / unparseable.
"""

import re

ABSTAIN_WORDS = ("insufficient evidence", "unknown")


def parse_number(text):
    """'-4,240' / '(4,240)' / '$4.24 billion' / '4240' -> float in USD millions."""
    t = text.lower().replace("$", "").replace("usd", "").replace("\u2212", "-").strip()
    m = re.search(r"\(?-?\d[\d,]*(\.\d+)?\)?", t)
    if not m:
        return None
    raw = m.group(0)
    value = float(raw.strip("()").replace(",", ""))
    if raw.startswith("(") or raw.startswith("-") or raw.startswith("(-"):
        value = -abs(value)
    after = t[m.end():m.end() + 12]
    if "billion" in after:
        value *= 1000
    elif "thousand" in after:
        value /= 1000
    return value


def parse_answer(response, question_type):
    """Return ('abstain', None), ('value', x), ('direction', 'increase'|'decrease') or (None, None)."""
    match = re.search(r"ANSWER:\s*(.+)", response, flags=re.IGNORECASE)
    if not match:
        return None, None
    ans = match.group(1).strip().lower()
    if any(w in ans for w in ABSTAIN_WORDS):
        return "abstain", None
    if question_type == "direction":
        has_inc, has_dec = "increase" in ans, "decrease" in ans
        if has_inc != has_dec:
            return "direction", "increase" if has_inc else "decrease"
        return None, None
    value = parse_number(ans)
    return ("value", value) if value is not None else (None, None)


def score(question, response):
    kind, parsed = parse_answer(response, question["question_type"])
    if kind is None:
        return {"outcome": "unparseable", "parsed": None}
    if kind == "abstain":
        return {"outcome": "abstained", "parsed": None}
    if question["question_type"] == "direction":
        outcome = "correct" if parsed == question["gold_direction"] else "incorrect"
        return {"outcome": outcome, "parsed": parsed}
    gold = float(question["gold_value"])
    tolerance = max(1.0, 0.005 * abs(gold))
    if abs(parsed - gold) <= tolerance:
        outcome = "correct"
    elif abs(abs(parsed) - abs(gold)) <= tolerance and parsed != 0:
        outcome = "partial"  # right magnitude, wrong sign
    else:
        outcome = "incorrect"
    return {"outcome": outcome, "parsed": parsed}


def contains_number(text, value):
    """Does a chunk show this number as filings print it (±1 for annual rounding)?"""
    for v in {abs(int(value)), abs(int(value)) + 1, abs(int(value)) - 1}:
        if re.search(rf"(?<![\d,.]){re.escape(f'{v:,}')}(?![\d,]|\.\d)", text):
            return True
    return False