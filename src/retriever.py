"""Retrieval utilities."""

from src.vector_store import RetrievedChunk


def keyword_score(query: str, text: str) -> float:
    query_terms = {term.lower() for term in query.split() if len(term) > 2}
    text_terms = {term.lower() for term in text.split() if len(term) > 2}
    if not query_terms:
        return 0.0
    return len(query_terms & text_terms) / len(query_terms)


class KeywordRetriever:
    def __init__(self, chunks: list[dict]):
        self.chunks = chunks

    def retrieve(self, query: str, top_k: int = 3) -> list[RetrievedChunk]:
        ranked = [
            RetrievedChunk(text=chunk["text"], metadata=chunk.get("metadata", {}), score=keyword_score(query, chunk["text"]))
            for chunk in self.chunks
        ]
        return sorted(ranked, key=lambda item: item.score, reverse=True)[:top_k]

