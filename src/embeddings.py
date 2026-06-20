"""Embedding backends with deterministic local fallback."""

import hashlib
import math
import re

import numpy as np


TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_+-]*")


class KeywordEmbeddingUnavailable(RuntimeError):
    """Raised when dense embeddings cannot be created."""


def tokenize(text: str) -> list[str]:
    return [match.group(0).lower() for match in TOKEN_RE.finditer(text)]


class LocalHashingEmbeddings:
    """Small deterministic embedding backend based on hashed token counts.

    This is not a semantic model, but it gives the project an offline vector
    retrieval path with reproducible behavior for demos and tests.
    """

    def __init__(self, dimensions: int = 384):
        self.dimensions = dimensions

    def embed(self, texts: list[str]) -> np.ndarray:
        vectors = np.zeros((len(texts), self.dimensions), dtype=np.float32)
        for row, text in enumerate(texts):
            for token in tokenize(text):
                digest = hashlib.sha256(token.encode("utf-8")).digest()
                index = int.from_bytes(digest[:4], "big") % self.dimensions
                sign = 1.0 if digest[4] % 2 == 0 else -1.0
                vectors[row, index] += sign
            norm = math.sqrt(float(np.dot(vectors[row], vectors[row])))
            if norm:
                vectors[row] /= norm
        return vectors


def get_embedding_backend(prefer_sentence_transformers: bool = False):
    if prefer_sentence_transformers:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError:
            return LocalHashingEmbeddings()

        class SentenceTransformerEmbeddings:
            def __init__(self) -> None:
                self.model = SentenceTransformer("all-MiniLM-L6-v2")

            def embed(self, texts: list[str]) -> np.ndarray:
                return np.asarray(self.model.encode(texts, normalize_embeddings=True), dtype=np.float32)

        try:
            return SentenceTransformerEmbeddings()
        except Exception:
            return LocalHashingEmbeddings()
    return LocalHashingEmbeddings()
