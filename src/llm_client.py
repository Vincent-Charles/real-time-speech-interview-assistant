"""LLM client with optional OpenAI support and deterministic fallback."""

from dataclasses import dataclass

from src.config import Settings, load_settings


@dataclass(frozen=True)
class LLMResponse:
    text: str
    provider: str
    model: str


class MockLLMClient:
    provider = "mock"
    model = "deterministic-mock"

    def generate(self, prompt: str) -> str:
        normalized = " ".join(prompt.split())
        lower = normalized.lower()
        context_missing = "no retrieved context available" in lower or "context is insufficient" in lower
        caveat = (
            "Context is insufficient for specific claims; use this as a structure and add verified details."
            if context_missing
            else "This response is grounded in the retrieved context provided to the prompt."
        )
        return (
            "Suggested answer: I would answer by connecting the role requirements to the candidate's documented "
            "Python, retrieval, Streamlit, and LLM workflow experience. "
            f"{caveat}\n\n"
            "STAR answer: Situation: An interview requires a clear example. "
            "Task: Show relevant applied AI ability. "
            "Action: Describe the document ingestion, retrieval, prompting, and fallback design. "
            "Result: metric not measured.\n\n"
            "Follow-up questions: 1. How did you evaluate retrieval quality? "
            "2. What happens when the LLM API is unavailable? "
            "3. How would you reduce hallucination risk? "
            "4. How would you measure transcription quality? "
            "5. How would you deploy this securely?"
        )

    def complete(self, prompt: str) -> LLMResponse:
        return LLMResponse(text=self.generate(prompt), provider=self.provider, model=self.model)


class OpenAILLMClient:
    provider = "openai"

    def __init__(self, api_key: str, model: str):
        self.model = model
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("OpenAI support requires the openai package.") from exc
        self.client = OpenAI(api_key=api_key)

    def generate(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a careful interview coaching assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content or ""

    def complete(self, prompt: str) -> LLMResponse:
        return LLMResponse(text=self.generate(prompt), provider=self.provider, model=self.model)


def get_llm_client(settings: Settings | None = None):
    settings = settings or load_settings()
    if settings.openai_api_key:
        try:
            return OpenAILLMClient(settings.openai_api_key, settings.openai_model)
        except Exception:
            return MockLLMClient()
    return MockLLMClient()
