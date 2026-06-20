# Project Instructions

## Development Rules

- Build working, inspectable code.
- Do not fake latency, WER, hallucination score, relevance score, or any metric.
- If a metric is not measured, mark it as `not measured`.
- Use sample data when real data is unavailable.
- Do not commit API keys, secrets, private CVs, private job descriptions, or personal data.
- Keep OpenAI optional and provide a deterministic mock fallback when no API key is available.
- Update `CHECKPOINT.md` after every completed phase.
- Commit after every completed phase.

## API Key Handling

- Use `.env.example` to document variables.
- Do not commit `.env`.
- Treat OpenAI as optional. Missing or failing OpenAI configuration must fall back to deterministic mock output.

## Fallback Behavior

- If dense embedding dependencies are unavailable, use local deterministic embeddings and keyword retrieval.
- If audio transcription dependencies are unavailable, ask the user to paste the transcript.
- If WER reference text is unavailable, mark WER as `not measured`.

## Testing Rules

- Run `python -m pytest` after every completed phase.
- Tests should cover deterministic fallback behavior, not paid API calls.
- Avoid tests that require network access or private data.

## Documentation Rules

- Document limitations plainly.
- Keep resume claims tied to implemented functionality.
- Do not describe the project as a portfolio-only artifact.

## Commit Rules

- Commit each completed phase with a clear phase message.
- Do not commit secrets, private personal data, uploaded audio, or generated temp files.

## Resume-Safe Claims

Allowed claims must reflect implemented and tested functionality. Do not claim production deployment, measured accuracy, measured WER, latency benchmarks, or hallucination reduction unless those are actually measured.

Acceptable claims:
- Built a local Streamlit interview coaching assistant using Python.
- Implemented RAG-style retrieval over CV, JD, and project-note documents.
- Added optional OpenAI usage with deterministic mock fallback.
- Added transparent heuristic evaluation with explicit `not measured` labels.

Do not claim:
- Real-time production deployment.
- Benchmarked WER or latency unless measured in a specific run.
- Reduced hallucinations by a numeric percentage.
- Use of private or proprietary interview data.
