from src.coaching_engine import CoachingEngine
from src.llm_client import MockLLMClient
from src.retriever import build_retriever


def test_coaching_engine_generates_all_sections():
    retriever = build_retriever(
        [{"text": "Python RAG Streamlit project", "metadata": {"source_file": "notes.txt", "section_type": "project"}}],
        use_vector=False,
    )
    output = CoachingEngine(retriever, llm_client=MockLLMClient()).generate("Tell me about your RAG project")
    assert output.retrieved_context
    assert output.suggested_answer
    assert output.star_answer
    assert output.follow_up_questions
    assert output.llm_provider == "mock"
