"""
Extra prompts used only by the verification agent.

The agent's FIRST draft uses src/prompts.answer_messages unchanged, so the draft is
identical to the static RAG answer (same prompt, same chunks, same cache entry).
These two prompts are used only after verification fails.
"""

from src.prompts import ABSTAIN, answer_messages

REWRITE_SYSTEM = (
    "You write search queries for a vector index of SEC filing excerpts. Each excerpt is "
    "either a table row (company | filing | table title | units | row label | column: value) "
    "or a short passage of text."
)


def rewrite_messages(question, previous_query):
    user = (
        f"Question: {question['question']}\n"
        f"The search query \"{previous_query}\" did not retrieve evidence that supports an answer.\n"
        "Write ONE new search query that would match the financial statement row holding the answer. "
        "Use the wording a filing would use, such as the statement name (for example Consolidated "
        "Statements of Operations), the row label, and the period. Reply with the query only."
    )
    return [{"role": "system", "content": REWRITE_SYSTEM}, {"role": "user", "content": user}]


def revise_messages(question, chunks, previous_answer, reason):
    """The shared answer prompt, plus feedback that the previous answer was not supported."""
    messages = answer_messages(question, chunks)
    if reason == "unsupported":
        note = (f"A previous answer, {previous_answer}, was checked against the excerpts it cited "
                "and was NOT supported by them.")
    else:
        note = "A previous attempt could not find the answer in other excerpts."
    feedback = (f"\n\nNote: {note} Read these excerpts carefully, checking the company, the exact "
                "period, the sign (a loss is negative) and the units. If they do not contain the "
                f"answer, reply {ABSTAIN}.")
    messages[1] = {"role": "user", "content": messages[1]["content"] + feedback}
    return messages
