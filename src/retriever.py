"""Retrieval utilities."""

from src.embeddings import get_embedding_backend, tokenize
from src.vector_store import InMemoryVectorStore, RetrievedChunk


def keyword_score(query: str, text: str) -> float:
    query_terms = {term for term in tokenize(query) if len(term) > 2}
    text_terms = {term for term in tokenize(text) if len(term) > 2}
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


class VectorRetriever:
    def __init__(self, chunks: list[dict], embedding_backend=None):
        self.store = InMemoryVectorStore(embedding_backend or get_embedding_backend())
        self.store.add(chunks)

    def retrieve(self, query: str, top_k: int = 3) -> list[RetrievedChunk]:
        return self.store.search(query, top_k=top_k)


class HybridRetriever:
    def __init__(self, chunks: list[dict], use_vector: bool = True):
        self.keyword = KeywordRetriever(chunks)
        self.vector = None
        if use_vector:
            try:
                self.vector = VectorRetriever(chunks)
            except Exception:
                self.vector = None

    def retrieve(self, query: str, top_k: int = 3) -> list[RetrievedChunk]:
        if self.vector is None:
            return self.keyword.retrieve(query, top_k=top_k)
        vector_results = self.vector.retrieve(query, top_k=top_k)
        if any(result.score > 0 for result in vector_results):
            return vector_results
        return self.keyword.retrieve(query, top_k=top_k)


def serialize_chunks(chunks) -> list[dict]:
    serialized: list[dict] = []
    for chunk in chunks:
        if isinstance(chunk, dict):
            serialized.append(chunk)
        else:
            serialized.append({"text": chunk.text, "metadata": chunk.metadata})
    return serialized


def build_retriever(chunks, use_vector: bool = True) -> HybridRetriever:
    return HybridRetriever(serialize_chunks(chunks), use_vector=use_vector)
