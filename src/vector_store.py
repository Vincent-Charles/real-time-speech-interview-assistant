"""Vector store abstractions."""

from dataclasses import dataclass


@dataclass
class RetrievedChunk:
    text: str
    metadata: dict
    score: float

