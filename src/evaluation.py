"""Transparent evaluation heuristics.

These functions intentionally avoid pretending to measure model quality. They
compute simple overlap-based signals and mark missing measurements explicitly.
"""

from collections import Counter
from dataclasses import dataclass, asdict

from src.embeddings import tokenize


def measured_or_not(value: float | None) -> str | float:
    return value if value is not None else "not measured"


def word_error_rate(reference: str | None, hypothesis: str | None) -> str | float:
    if not reference or not hypothesis:
        return "not measured"
    ref_words = reference.split()
    hyp_words = hypothesis.split()
    rows = len(ref_words) + 1
    cols = len(hyp_words) + 1
    distances = [[0] * cols for _ in range(rows)]
    for row in range(rows):
        distances[row][0] = row
    for col in range(cols):
        distances[0][col] = col
    for row in range(1, rows):
        for col in range(1, cols):
            substitution = 0 if ref_words[row - 1] == hyp_words[col - 1] else 1
            distances[row][col] = min(
                distances[row - 1][col] + 1,
                distances[row][col - 1] + 1,
                distances[row - 1][col - 1] + substitution,
            )
    return distances[-1][-1] / max(len(ref_words), 1)


def keyword_overlap_score(left: str, right: str) -> float:
    left_terms = {term for term in tokenize(left) if len(term) > 2}
    right_terms = {term for term in tokenize(right) if len(term) > 2}
    if not left_terms:
        return 0.0
    return round(len(left_terms & right_terms) / len(left_terms), 3)


def context_text(retrieved_context: list) -> str:
    parts: list[str] = []
    for item in retrieved_context:
        parts.append(getattr(item, "text", None) if not isinstance(item, dict) else item.get("text", ""))
    return " ".join(part for part in parts if part)


def answer_relevance(question_or_transcript: str, response: str, retrieved_context: list) -> float:
    support = f"{response} {context_text(retrieved_context)}"
    return keyword_overlap_score(question_or_transcript, support)


def context_faithfulness(response: str, retrieved_context: list) -> float | str:
    context = context_text(retrieved_context)
    if not context.strip():
        return "not measured"
    response_terms = {term for term in tokenize(response) if len(term) > 4}
    context_terms = {term for term in tokenize(context) if len(term) > 4}
    if not response_terms:
        return 0.0
    return round(len(response_terms & context_terms) / len(response_terms), 3)


def unsupported_specific_claims(response: str, retrieved_context: list) -> list[str]:
    context = context_text(retrieved_context).lower()
    claims: list[str] = []
    for token, count in Counter(tokenize(response)).items():
        is_specific = token.isdigit() or any(char.isdigit() for char in token) or token in {"percent", "million", "billion"}
        if is_specific and token not in context:
            claims.append(token)
    return sorted(claims)


def hallucination_risk(response: str, retrieved_context: list) -> dict:
    unsupported = unsupported_specific_claims(response, retrieved_context)
    if not retrieved_context:
        level = "medium"
    elif unsupported:
        level = "high"
    else:
        level = "low"
    return {"level": level, "unsupported_specific_claims": unsupported}


@dataclass
class EvaluationSummary:
    transcription_latency_seconds: str | float
    wer: str | float
    answer_relevance: float
    context_faithfulness: str | float
    hallucination_risk: dict

    def to_dict(self) -> dict:
        return asdict(self)


def evaluate_output(
    transcript: str,
    response: str,
    retrieved_context: list,
    transcription_latency_seconds: float | None = None,
    reference_transcript: str | None = None,
) -> EvaluationSummary:
    return EvaluationSummary(
        transcription_latency_seconds=measured_or_not(transcription_latency_seconds),
        wer=word_error_rate(reference_transcript, transcript),
        answer_relevance=answer_relevance(transcript, response, retrieved_context),
        context_faithfulness=context_faithfulness(response, retrieved_context),
        hallucination_risk=hallucination_risk(response, retrieved_context),
    )
