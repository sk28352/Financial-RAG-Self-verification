"""
Prompts shared by every condition.

Static RAG and the agent's first draft use the SAME answer prompt, including the same
permission to abstain, so any difference between conditions comes from the
verification loop, not from wording. Excerpts come before the question
(FinanceBench found context-first ordering works better).
"""

ABSTAIN = "INSUFFICIENT EVIDENCE"

ANSWER_SYSTEM = (
    "You are a careful financial analyst. Answer questions about public companies using ONLY "
    "the numbered excerpts from SEC filings that you are given. Do not use outside knowledge. "
    f"If the excerpts do not contain the information needed, answer {ABSTAIN}."
)

FORMAT_VALUE = (
    "Reply in exactly this format:\n"
    "EVIDENCE: <numbers of the excerpts you used, e.g. 2, 5>\n"
    f"ANSWER: <a single number in USD millions, negative for a loss, or {ABSTAIN}>"
)
FORMAT_DIRECTION = (
    "Reply in exactly this format:\n"
    "EVIDENCE: <numbers of the excerpts you used, e.g. 2, 5>\n"
    f"ANSWER: <increase, decrease, or {ABSTAIN}>"
)

# The question periods (2025-2026) are after the models' training data, so a closed-book
# model can't *know* the answer. What we want is its EXPECTATION, extrapolated from the
# history it does know. A first version allowed "UNKNOWN", and the model used it for
# 19 of 20 questions, which revealed nothing. So the probe asks for a forecast and
# requires an answer, with a confidence level to separate firm beliefs from guesses.
CLOSED_BOOK_SYSTEM = (
    "You are a financial analyst. No documents are provided, and the period asked about may be "
    "after your training data. Give your best FORECAST based on what you know about the company's "
    "past results, trends, and business. You must always give an answer: never refuse or say "
    "unknown. Use the confidence level to show how sure you are."
)
CLOSED_FORMAT_VALUE = (
    "Reply in exactly this format:\n"
    "ANSWER: <a single number in USD millions, negative for a loss>\n"
    "CONFIDENCE: <low, medium, or high>"
)
CLOSED_FORMAT_DIRECTION = (
    "Reply in exactly this format:\n"
    "ANSWER: <increase or decrease>\n"
    "CONFIDENCE: <low, medium, or high>"
)


def answer_messages(question, chunks):
    fmt = FORMAT_VALUE if question["question_type"] == "value" else FORMAT_DIRECTION
    excerpts = "\n\n".join(f"[{i}] {c['text']}" for i, c in enumerate(chunks, 1))
    user = f"Excerpts:\n\n{excerpts}\n\nQuestion: {question['question']}\n\n{fmt}"
    return [{"role": "system", "content": ANSWER_SYSTEM}, {"role": "user", "content": user}]


def closed_book_messages(question):
    fmt = CLOSED_FORMAT_VALUE if question["question_type"] == "value" else CLOSED_FORMAT_DIRECTION
    user = f"Question: {question['question']}\n\n{fmt}"
    return [{"role": "system", "content": CLOSED_BOOK_SYSTEM}, {"role": "user", "content": user}]