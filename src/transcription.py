"""Transcription wrapper with optional Whisper backends."""

import time
from dataclasses import dataclass
from pathlib import Path


@dataclass
class TranscriptionResult:
    transcript: str
    latency_seconds: float | None
    backend: str
    status: str


def manual_transcript_result(transcript: str) -> TranscriptionResult:
    return TranscriptionResult(
        transcript=" ".join(transcript.split()),
        latency_seconds=None,
        backend="manual",
        status="manual transcript supplied",
    )


def transcribe_audio(
    audio_path: str | Path | None = None,
    manual_transcript: str | None = None,
    backend: str = "auto",
) -> TranscriptionResult:
    if manual_transcript and manual_transcript.strip():
        return manual_transcript_result(manual_transcript)
    if audio_path is None:
        return TranscriptionResult(
            transcript="",
            latency_seconds=None,
            backend="manual",
            status="audio transcription unavailable; paste transcript manually",
        )

    path = Path(audio_path)
    start = time.perf_counter()
    if backend in {"auto", "faster-whisper"}:
        try:
            from faster_whisper import WhisperModel

            model = WhisperModel("base", device="cpu", compute_type="int8")
            segments, _ = model.transcribe(str(path))
            transcript = " ".join(segment.text.strip() for segment in segments)
            return TranscriptionResult(
                transcript=" ".join(transcript.split()),
                latency_seconds=time.perf_counter() - start,
                backend="faster-whisper",
                status="transcribed",
            )
        except Exception:
            if backend == "faster-whisper":
                return _unavailable_result(start, "faster-whisper")

    if backend in {"auto", "whisper"}:
        try:
            import whisper

            model = whisper.load_model("base")
            result = model.transcribe(str(path))
            return TranscriptionResult(
                transcript=" ".join(result.get("text", "").split()),
                latency_seconds=time.perf_counter() - start,
                backend="whisper",
                status="transcribed",
            )
        except Exception:
            if backend == "whisper":
                return _unavailable_result(start, "whisper")

    return _unavailable_result(start, "none")


def _unavailable_result(start: float, backend: str) -> TranscriptionResult:
    return TranscriptionResult(
        transcript="",
        latency_seconds=time.perf_counter() - start,
        backend=backend,
        status="audio transcription unavailable; paste transcript manually",
    )
