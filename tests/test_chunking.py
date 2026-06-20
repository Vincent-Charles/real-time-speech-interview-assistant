from src.chunking import chunk_document, chunk_text


def test_chunk_text_splits_with_overlap():
    chunks = chunk_text(" ".join(["python"] * 100), chunk_size=80, overlap=10)
    assert len(chunks) > 1
    assert all(chunk for chunk in chunks)


def test_chunk_document_adds_metadata():
    chunks = chunk_document("Python RAG Streamlit", "sample_cv.txt", "cv", chunk_size=100, overlap=0)
    assert chunks[0].metadata["source_file"] == "sample_cv.txt"
    assert chunks[0].metadata["section_type"] == "cv"
    assert chunks[0].metadata["chunk_id"] == 0
