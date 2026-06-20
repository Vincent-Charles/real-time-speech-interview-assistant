"""Transcription wrapper."""

from dataclasses import dataclass


@dataclass
class TranscriptionResult:
    transcript: str
    latency_seconds: float | None
    backend: str
    status: str

