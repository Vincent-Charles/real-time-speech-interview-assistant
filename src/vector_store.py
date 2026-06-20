"""Vector store abstractions."""

from dataclasses import dataclass

import numpy as np


@dataclass
class RetrievedChunk:
    text: str
    metadata: dict
    score: float


class InMemoryVectorStore:
    def __init__(self, embedding_backend):
        self.embedding_backend = embedding_backend
        self.texts: list[str] = []
        self.metadata: list[dict] = []
        self.vectors: np.ndarray | None = None

    def add(self, chunks: list[dict]) -> None:
        self.texts = [chunk["text"] for chunk in chunks]
        self.metadata = [chunk.get("metadata", {}) for chunk in chunks]
        self.vectors = self.embedding_backend.embed(self.texts)

    def search(self, query: str, top_k: int = 3) -> list[RetrievedChunk]:
        if self.vectors is None or not self.texts:
            return []
        query_vector = self.embedding_backend.embed([query])[0]
        scores = self.vectors @ query_vector
        ranked_indices = np.argsort(scores)[::-1][:top_k]
        return [
            RetrievedChunk(
                text=self.texts[index],
                metadata=self.metadata[index],
                score=float(scores[index]),
            )
            for index in ranked_indices
        ]
