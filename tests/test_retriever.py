from src.retriever import KeywordRetriever


def test_keyword_retriever_returns_relevant_chunk():
    retriever = KeywordRetriever([
        {"text": "python rag streamlit interview assistant", "metadata": {"source": "cv"}},
        {"text": "sales operations dashboard", "metadata": {"source": "other"}},
    ])
    results = retriever.retrieve("python interview", top_k=1)
    assert results[0].metadata["source"] == "cv"

