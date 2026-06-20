"""Text chunking utilities."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TextChunk:
    text: str
    metadata: dict


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 120) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size")
    cleaned = " ".join(text.split())
    if not cleaned:
        return []
    chunks: list[str] = []
    start = 0
    while start < len(cleaned):
        end = min(start + chunk_size, len(cleaned))
        chunks.append(cleaned[start:end].strip())
        if end == len(cleaned):
            break
        start = end - overlap
    return chunks


def chunk_document(
    text: str,
    source_file: str,
    section_type: str,
    chunk_size: int = 800,
    overlap: int = 120,
) -> list[TextChunk]:
    chunks = chunk_text(text, chunk_size=chunk_size, overlap=overlap)
    return [
        TextChunk(
            text=chunk,
            metadata={
                "source_file": source_file,
                "section_type": section_type,
                "chunk_id": index,
            },
        )
        for index, chunk in enumerate(chunks)
    ]
