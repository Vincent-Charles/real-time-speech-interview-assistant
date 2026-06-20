import numpy as np

from src.embeddings import LocalHashingEmbeddings, tokenize


def test_tokenize_extracts_normalized_terms():
    assert tokenize("Python, RAG!") == ["python", "rag"]


def test_local_hashing_embeddings_are_deterministic_and_normalized():
    backend = LocalHashingEmbeddings(dimensions=32)
    first = backend.embed(["python rag"])
    second = backend.embed(["python rag"])
    assert np.allclose(first, second)
    assert np.isclose(np.linalg.norm(first[0]), 1.0)
