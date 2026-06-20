"""Configuration helpers."""

from dataclasses import dataclass
from os import getenv

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    openai_api_key: str | None
    openai_model: str
    transcription_backend: str


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        openai_api_key=getenv("OPENAI_API_KEY") or None,
        openai_model=getenv("OPENAI_MODEL", "gpt-4o-mini"),
        transcription_backend=getenv("TRANSCRIPTION_BACKEND", "auto"),
    )

