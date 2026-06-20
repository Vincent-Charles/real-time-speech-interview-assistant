"""Coaching orchestration."""

from dataclasses import dataclass

from src.llm_client import get_llm_client
from src.prompt_templates import (
    COACHING_PROMPT,
    FOLLOW_UP_PROMPT,
    STAR_PROMPT,
    TECHNICAL_EXPLANATION_PROMPT,
    build_prompt,
)


@dataclass
class CoachingOutput:
    transcript: str
    retrieved_context: list
    suggested_answer: str
    star_answer: str
    technical_explanation: str
    follow_up_questions: str
    llm_provider: str
    llm_model: str


def project_ready() -> bool:
    return True


class CoachingEngine:
    def __init__(self, retriever, llm_client=None, top_k: int = 4):
        self.retriever = retriever
        self.llm_client = llm_client or get_llm_client()
        self.top_k = top_k

    def generate(self, transcript: str) -> CoachingOutput:
        retrieved_context = self.retriever.retrieve(transcript, top_k=self.top_k) if self.retriever else []
        suggested_answer = self.llm_client.generate(build_prompt(COACHING_PROMPT, transcript, retrieved_context))
        star_answer = self.llm_client.generate(build_prompt(STAR_PROMPT, transcript, retrieved_context))
        technical_explanation = self.llm_client.generate(
            build_prompt(TECHNICAL_EXPLANATION_PROMPT, transcript, retrieved_context)
        )
        follow_up_questions = self.llm_client.generate(build_prompt(FOLLOW_UP_PROMPT, transcript, retrieved_context))
        return CoachingOutput(
            transcript=transcript,
            retrieved_context=retrieved_context,
            suggested_answer=suggested_answer,
            star_answer=star_answer,
            technical_explanation=technical_explanation,
            follow_up_questions=follow_up_questions,
            llm_provider=getattr(self.llm_client, "provider", "unknown"),
            llm_model=getattr(self.llm_client, "model", "unknown"),
        )
