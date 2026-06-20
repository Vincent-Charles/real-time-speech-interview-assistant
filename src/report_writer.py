"""Markdown report writer."""


def format_report(title: str, body: str) -> str:
    return f"# {title}\n\n{body.strip()}\n"

