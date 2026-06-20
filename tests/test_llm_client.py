from src.llm_client import MockLLMClient


def test_mock_llm_is_deterministic():
    client = MockLLMClient()
    assert client.generate("hello") == client.generate("hello")

