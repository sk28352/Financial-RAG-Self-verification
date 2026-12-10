"""
The self-verification agent, built as a LangGraph state machine.

    retrieve -> answer -> verify --supported--> END (accept)
                   ^         |
                   |         +--not supported, retries left--> rewrite query -> retrieve
                   |         |
                   |         +--not supported, no retries left--> END (abstain)

Design choices (kept fixed for every model):
- The first draft uses the SAME prompt and the SAME retriever as static RAG, so the
  draft is exactly the static answer and every flip (draft -> final) is measured exactly.
- k = 10 on every retrieval, including retries.
- A draft that abstains or cannot be parsed also triggers a retry: re-retrieval is how
  the agent can recover evidence that the first search missed.
- At most 2 retries; if nothing is supported by then, the agent abstains.
- Every step is logged in state["steps"].

This is a controlled loop, not a free-form ReAct agent: the model never decides which
tool to call, which keeps runs reproducible and the comparison fair.
"""

import operator
import re
import time
from typing import Annotated, Any, Optional, TypedDict

from langgraph.graph import END, START, StateGraph

from src.evaluation.scoring import contains_number, parse_answer, parse_number
from src.llm import chat
from src.prompts import ABSTAIN, answer_messages
from src.prompts_agent import extract_values_messages, revise_messages, rewrite_messages

MAX_RETRIES = 2
FALLBACK_CHUNKS = 3  # verify against the top 3 when the model cites nothing usable


class AgentState(TypedDict, total=False):
    question: dict
    query: str
    chunks: list
    messages: list
    response: str
    parsed: Any
    kind: Optional[str]
    draft_response: str
    claim: Optional[str]
    verdict: dict
    retries: int
    reason: str
    final_response: str
    decision: str
    steps: Annotated[list, operator.add]
    tokens: Annotated[int, operator.add]
    llm_seconds: Annotated[float, operator.add]
    verify_seconds: Annotated[float, operator.add]


def build_claim(question, parsed):
    """Turn a parsed answer into a sentence the NLI model can check."""
    q = question["question"].strip()
    if question["question_type"] == "value":
        subject = re.sub(r"^What was\s+", "", q)
        subject = re.sub(r",?\s*in USD millions\?$", "", subject).rstrip("?")
        number = f"{parsed:,.0f}" if float(parsed).is_integer() else f"{parsed:,.2f}"
        return f"{subject} was {number} million USD."
    body = re.sub(r"^Did\s+", "", q).rstrip("?")
    verb = "increased" if parsed == "increase" else "decreased"
    return body.replace(" increase or decrease ", f" {verb} ", 1) + "."


def value_claim_for_direction(question, value):
    """'Did X for the quarter ended Y increase or decrease ...?' -> 'X for the quarter ended Y was V million USD.'"""
    body = re.sub(r"^Did\s+", "", question["question"].strip())
    subject = body.split(" increase or decrease ", 1)[0]
    number = f"{value:,.0f}" if float(value).is_integer() else f"{value:,.2f}"
    return f"{subject} was {number} million USD."


def parse_values(response):
    """Read CURRENT and PRIOR from an extraction reply; None if either is missing."""
    found = {}
    for key in ("CURRENT", "PRIOR"):
        m = re.search(rf"{key}:\s*(.+)", response or "", flags=re.IGNORECASE)
        found[key] = parse_number(m.group(1)) if m else None
    return found["CURRENT"], found["PRIOR"]


def cited_chunks(response, chunks):
    """Chunks the model listed on its EVIDENCE line (1-based); fall back to the top 3."""
    m = re.search(r"EVIDENCE:\s*(.+)", response or "", flags=re.IGNORECASE)
    idx = []
    if m:
        for n in re.findall(r"\d+", m.group(1)):
            i = int(n) - 1
            if 0 <= i < len(chunks) and i not in idx:
                idx.append(i)
    if not idx:
        idx = list(range(min(FALLBACK_CHUNKS, len(chunks))))
    return idx


def build_agent(model, retriever, verifier, verifier_kind="nli"):
    """Return a compiled LangGraph app for one model and one verifier."""

    def retrieve(state):
        q = state["question"]
        query = state.get("query") or q["question"]
        chunks = retriever.retrieve(query, q["ticker"], q["filing_report_date"])
        return {"chunks": chunks, "query": query,
                "steps": [{"node": "retrieve", "query": query, "chunk_ids": [c["id"] for c in chunks]}]}

    def answer(state):
        q, retries = state["question"], state.get("retries", 0)
        if retries == 0:
            messages = answer_messages(q, state["chunks"])  # identical to static RAG
        else:
            prev = parse_answer(state["response"], q["question_type"])[1]
            messages = revise_messages(q, state["chunks"], prev, state["reason"])
        r = chat(model, messages)
        kind, parsed = parse_answer(r["text"], q["question_type"])
        update = {"messages": messages, "response": r["text"], "kind": kind, "parsed": parsed,
                  "tokens": (r["prompt_tokens"] or 0) + (r["completion_tokens"] or 0),
                  "llm_seconds": r["latency_s"] or 0.0,
                  "steps": [{"node": "answer", "attempt": retries, "response": r["text"], "cached": r["cached"]}]}
        if retries == 0:
            update["draft_response"] = r["text"]
        return update

    def verify(state):
        q, kind = state["question"], state.get("kind")
        if kind in (None, "abstain"):
            reason = "abstained" if kind == "abstain" else "unparseable"
            return {"verdict": {"supported": False}, "reason": reason, "claim": None,
                    "steps": [{"node": "verify", "skipped": reason}]}
        started = time.time()
        extra_tokens, extra_seconds = 0, 0.0
        if verifier_kind == "nli_decomp" and q["question_type"] == "direction":
            # Decomposed check: NLI cannot compare two numbers, so verify the parts it can check.
            r = chat(model, extract_values_messages(q, state["chunks"]))
            extra_tokens = (r["prompt_tokens"] or 0) + (r["completion_tokens"] or 0)
            extra_seconds = r["latency_s"] or 0.0
            current, prior = parse_values(r["text"])
            idx = cited_chunks(r["text"], state["chunks"])
            texts = [state["chunks"][i]["text"] for i in idx]
            if current is None or prior is None or current == prior:
                v = {"supported": False, "best_entailment": 0.0, "values": [current, prior], "why": "values missing"}
                claim = None
            else:
                claim = value_claim_for_direction(q, current)
                v = verifier.verify(claim, texts)
                implied = "increase" if current > prior else "decrease"
                v["values"] = [current, prior]
                v["direction_matches"] = implied == state["parsed"]
                v["prior_grounded"] = any(contains_number(t, prior) for t in texts)
                v["supported"] = bool(v["supported"] and v["direction_matches"] and v["prior_grounded"])
            v["checked_chunks"] = idx
            v["extract_response"] = r["text"]
        elif verifier_kind == "retry_only":
            # Ablation: no verification at all. Any parsed answer is accepted; only abstentions
            # and unparseable drafts trigger re-retrieval. Isolates the effect of retrying.
            claim, v = None, {"supported": True, "why": "no verification"}
        elif verifier_kind in ("nli", "nli_decomp"):
            claim = build_claim(q, state["parsed"])
            idx = cited_chunks(state["response"], state["chunks"])
            v = verifier.verify(claim, [state["chunks"][i]["text"] for i in idx])
            v["checked_chunks"] = idx
        else:
            claim = None
            v = verifier.verify(model, state["messages"], q, state["parsed"])
        seconds = round(time.time() - started - extra_seconds, 2)
        return {"verdict": v, "claim": claim, "reason": "supported" if v["supported"] else "unsupported",
                "verify_seconds": max(seconds, 0.0), "tokens": v.get("tokens", 0) + extra_tokens,
                "llm_seconds": extra_seconds,
                "steps": [{"node": "verify", "claim": claim, **v}]}

    def route(state):
        if state["verdict"].get("supported"):
            return "accept"
        return "retry" if state.get("retries", 0) < MAX_RETRIES else "abstain"

    def rewrite(state):
        q = state["question"]
        r = chat(model, rewrite_messages(q, state.get("query") or q["question"]), max_tokens=80)
        new_query = r["text"].strip().strip('"').splitlines()[0][:300] or q["question"]
        return {"query": new_query, "retries": state.get("retries", 0) + 1,
                "tokens": (r["prompt_tokens"] or 0) + (r["completion_tokens"] or 0),
                "llm_seconds": r["latency_s"] or 0.0,
                "steps": [{"node": "rewrite", "query": new_query}]}

    def accept(state):
        return {"final_response": state["response"], "decision": "accept", "steps": [{"node": "accept"}]}

    def abstain(state):
        text = f"EVIDENCE: none\nANSWER: {ABSTAIN}"
        return {"final_response": text, "decision": "abstain", "steps": [{"node": "abstain"}]}

    g = StateGraph(AgentState)
    for name, fn in [("retrieve", retrieve), ("answer", answer), ("verify", verify),
                     ("rewrite", rewrite), ("accept", accept), ("abstain", abstain)]:
        g.add_node(name, fn)
    g.add_edge(START, "retrieve")
    g.add_edge("retrieve", "answer")
    g.add_edge("answer", "verify")
    g.add_conditional_edges("verify", route, {"accept": "accept", "retry": "rewrite", "abstain": "abstain"})
    g.add_edge("rewrite", "retrieve")
    g.add_edge("accept", END)
    g.add_edge("abstain", END)
    return g.compile()


def run_question(app, question):
    """Run one question through the agent; return the final state."""
    return app.invoke({"question": question, "retries": 0, "steps": [], "tokens": 0,
                       "llm_seconds": 0.0, "verify_seconds": 0.0})
