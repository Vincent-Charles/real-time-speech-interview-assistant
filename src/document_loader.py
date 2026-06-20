"""Document loading utilities."""


def clean_text(text: str) -> str:
    return " ".join(text.replace("\x00", " ").split())

