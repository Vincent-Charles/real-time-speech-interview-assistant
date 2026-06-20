"""LLM client with deterministic fallback."""


class MockLLMClient:
    def generate(self, prompt: str) -> str:
        snippet = " ".join(prompt.split())[:240]
        return f"Mock coaching response based on available prompt context: {snippet}"

