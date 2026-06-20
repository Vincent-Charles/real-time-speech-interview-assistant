"""Document loading utilities."""

from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

from src.chunking import TextChunk, chunk_document


@dataclass(frozen=True)
class LoadedDocument:
    text: str
    source_file: str
    section_type: str


def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    return " ".join(text.split())


def infer_section_type(path: str | Path) -> str:
    path_obj = Path(path)
    lowered = str(path_obj).lower()
    if "cv" in lowered or "resume" in lowered:
        return "cv"
    if "jd" in lowered or "job" in lowered:
        return "job_description"
    if "project" in lowered or "notes" in lowered:
        return "project_notes"
    return "document"


def load_txt(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def load_pdf(path: str | Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("PDF support requires pypdf. Install requirements.txt.") from exc
    reader = PdfReader(str(path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def load_docx(path: str | Path) -> str:
    try:
        from docx import Document
    except ImportError as exc:
        raise RuntimeError("DOCX support requires python-docx. Install requirements.txt.") from exc
    doc = Document(str(path))
    return "\n".join(paragraph.text for paragraph in doc.paragraphs)


def load_document(path: str | Path, section_type: str | None = None) -> LoadedDocument:
    path_obj = Path(path)
    suffix = path_obj.suffix.lower()
    if suffix == ".txt":
        raw_text = load_txt(path_obj)
    elif suffix == ".pdf":
        raw_text = load_pdf(path_obj)
    elif suffix == ".docx":
        raw_text = load_docx(path_obj)
    else:
        raise ValueError(f"Unsupported document type: {suffix}")
    return LoadedDocument(
        text=clean_text(raw_text),
        source_file=path_obj.name,
        section_type=section_type or infer_section_type(path_obj),
    )


def load_document_from_bytes(filename: str, content: bytes, section_type: str | None = None) -> LoadedDocument:
    suffix = Path(filename).suffix.lower()
    if suffix == ".txt":
        raw_text = content.decode("utf-8", errors="replace")
    elif suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("PDF support requires pypdf. Install requirements.txt.") from exc
        reader = PdfReader(BytesIO(content))
        raw_text = "\n".join(page.extract_text() or "" for page in reader.pages)
    elif suffix == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise RuntimeError("DOCX support requires python-docx. Install requirements.txt.") from exc
        doc = Document(BytesIO(content))
        raw_text = "\n".join(paragraph.text for paragraph in doc.paragraphs)
    else:
        raise ValueError(f"Unsupported document type: {suffix}")
    return LoadedDocument(
        text=clean_text(raw_text),
        source_file=filename,
        section_type=section_type or infer_section_type(filename),
    )


def load_documents(paths: list[str | Path]) -> list[LoadedDocument]:
    return [load_document(path) for path in paths]


def chunks_from_documents(
    documents: list[LoadedDocument],
    chunk_size: int = 800,
    overlap: int = 120,
) -> list[TextChunk]:
    all_chunks: list[TextChunk] = []
    for document in documents:
        all_chunks.extend(
            chunk_document(
                document.text,
                document.source_file,
                document.section_type,
                chunk_size=chunk_size,
                overlap=overlap,
            )
        )
    return all_chunks


def sample_document_paths(base_dir: str | Path = "data") -> list[Path]:
    base = Path(base_dir)
    return [
        base / "sample_cv" / "sample_cv.txt",
        base / "sample_jd" / "sample_jd.txt",
        base / "sample_project_notes" / "sample_project_notes.txt",
    ]
