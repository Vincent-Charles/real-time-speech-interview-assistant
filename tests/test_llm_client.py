from src.config import Settings
from src.llm_client import MockLLMClient, get_llm_client


def test_mock_llm_is_deterministic():
    client = MockLLMClient()
    assert client.generate("hello") == client.generate("hello")


def test_get_llm_client_uses_mock_without_api_key():
    client = get_llm_client(Settings(openai_api_key=None, openai_model="x", transcription_backend="auto"))
    assert isinstance(client, MockLLMClient)


def test_mock_llm_mentions_not_measured():
    response = MockLLMClient().generate("No retrieved context available.")
    assert "metric not measured" in response
