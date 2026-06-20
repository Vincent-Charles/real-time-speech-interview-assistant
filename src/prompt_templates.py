"""Prompt templates for interview coaching."""

COACHING_PROMPT = """You are an interview coaching assistant.

Use the transcript/question and retrieved context to draft a concise interview answer.
If the context is insufficient, say exactly what is missing and avoid inventing claims.

Transcript or question:
{transcript}

Retrieved context:
{context}
"""

STAR_PROMPT = """Create a STAR-format answer using only supported details.

Situation, Task, Action, and Result should be explicit. If a result metric is unavailable,
write "metric not measured" instead of inventing a number.

Transcript or question:
{transcript}

Retrieved context:
{context}
"""

TECHNICAL_EXPLANATION_PROMPT = """Explain the most relevant technical work for an interviewer.

Ground the explanation in retrieved context. Mention uncertainty when the context is incomplete.

Transcript or question:
{transcript}

Retrieved context:
{context}
"""

FOLLOW_UP_PROMPT = """Generate five likely follow-up interview questions.

Base the questions on the transcript/question and retrieved context.

Transcript or question:
{transcript}

Retrieved context:
{context}
"""


def format_context(context_items: list) -> str:
    if not context_items:
        return "No retrieved context available."
    lines: list[str] = []
    for item in context_items:
        metadata = getattr(item, "metadata", {}) if not isinstance(item, dict) else item.get("metadata", {})
        text = getattr(item, "text", None) if not isinstance(item, dict) else item.get("text")
        source = metadata.get("source_file") or metadata.get("source") or "unknown source"
        section = metadata.get("section_type", "document")
        lines.append(f"- [{section}: {source}] {text}")
    return "\n".join(lines)


def build_prompt(template: str, transcript: str, context_items: list) -> str:
    return template.format(transcript=transcript, context=format_context(context_items))
