from src.chunking import chunk_text


def test_chunk_text_splits_with_overlap():
    chunks = chunk_text(" ".join(["python"] * 100), chunk_size=80, overlap=10)
    assert len(chunks) > 1
    assert all(chunk for chunk in chunks)

