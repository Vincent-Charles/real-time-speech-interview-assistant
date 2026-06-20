"""Markdown report writer."""

from datetime import datetime, timezone
import json
from pathlib import Path


def format_report(title: str, body: str) -> str:
    return f"# {title}\n\n{body.strip()}\n"


def _context_lines(retrieved_context: list) -> str:
    if not retrieved_context:
        return "- No retrieved context available."
    lines: list[str] = []
    for item in retrieved_context:
        metadata = getattr(item, "metadata", {}) if not isinstance(item, dict) else item.get("metadata", {})
        text = getattr(item, "text", None) if not isinstance(item, dict) else item.get("text", "")
        source = metadata.get("source_file") or metadata.get("source") or "unknown"
        section = metadata.get("section_type", "document")
        score = getattr(item, "score", None) if not isinstance(item, dict) else item.get("score")
        score_text = f", score={score:.3f}" if isinstance(score, float) else ""
        lines.append(f"- {section} | {source}{score_text}: {text}")
    return "\n".join(lines)


def write_report(
    files_used: list[str],
    transcript: str,
    retrieved_context: list,
    coaching_output,
    evaluation: dict,
    output_path: str | Path = "reports/speech_demo_report.md",
) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    unique_files = sorted(set(files_used))
    body = f"""Generated at: {datetime.now(timezone.utc).isoformat()}

## Files Used
{chr(10).join(f"- {file_name}" for file_name in unique_files) if unique_files else "- No files recorded."}

## Transcript or Pasted Input
{transcript or "No transcript supplied."}

## Retrieved Context
{_context_lines(retrieved_context)}

## Suggested Coaching Response
{getattr(coaching_output, "suggested_answer", "")}

## STAR Answer
{getattr(coaching_output, "star_answer", "")}

## Follow-Up Questions
{getattr(coaching_output, "follow_up_questions", "")}

## Evaluation Output
```json
{json.dumps(evaluation, indent=2)}
```

## Limitations
- Audio transcription depends on optional local Whisper/faster-whisper availability.
- OpenAI is optional; without an API key, deterministic mock responses are used.
- Relevance, faithfulness, and hallucination risk are transparent lexical heuristics, not validated model-quality metrics.
- Metrics are not claimed when they are not measured.
"""
    path.write_text(format_report("Speech Demo Report", body), encoding="utf-8")
    return path
