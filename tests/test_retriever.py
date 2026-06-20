from src.retriever import KeywordRetriever, build_retriever


def test_keyword_retriever_returns_relevant_chunk():
    retriever = KeywordRetriever([
        {"text": "python rag streamlit interview assistant", "metadata": {"source": "cv"}},
        {"text": "sales operations dashboard", "metadata": {"source": "other"}},
    ])
    results = retriever.retrieve("python interview", top_k=1)
    assert results[0].metadata["source"] == "cv"


def test_build_retriever_keyword_fallback():
    retriever = build_retriever(
        [
            {"text": "candidate built retrieval augmented generation systems", "metadata": {"source": "project"}},
            {"text": "unrelated payroll processing", "metadata": {"source": "other"}},
        ],
        use_vector=False,
    )
    results = retriever.retrieve("retrieval generation", top_k=1)
    assert results[0].metadata["source"] == "project"
