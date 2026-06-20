from pathlib import Path

from src.document_loader import chunks_from_documents, clean_text, load_document


def test_clean_text_normalizes_whitespace():
    assert clean_text("hello\n\n  world") == "hello world"


def test_load_txt_document(tmp_path: Path):
    file_path = tmp_path / "sample_cv.txt"
    file_path.write_text("Python\nRAG", encoding="utf-8")
    document = load_document(file_path)
    assert document.text == "Python RAG"
    assert document.section_type == "cv"


def test_chunks_from_documents_preserves_source():
    document = load_document("data/sample_jd/sample_jd.txt")
    chunks = chunks_from_documents([document], chunk_size=120, overlap=20)
    assert chunks
    assert chunks[0].metadata["section_type"] == "job_description"
