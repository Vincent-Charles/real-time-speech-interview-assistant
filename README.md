# Real-Time Speech Interview Assistant

A Speech AI and LLM assistant that transcribes interview audio, retrieves relevant CV/JD/project context, and generates interview coaching suggestions using RAG and LLM prompting.

## Architecture

```mermaid
flowchart LR
    A["CV / JD / Project Notes"] --> B["Document Loader"]
    B --> C["Cleaning + Chunking"]
    C --> D["Local Embeddings or Keyword Fallback"]
    D --> E["Retriever"]
    F["Audio Upload or Manual Transcript"] --> G["Transcription Wrapper"]
    G --> H["Coaching Engine"]
    E --> H
    H --> I["Optional OpenAI or Mock LLM"]
    I --> J["Suggested Answer, STAR Answer, Follow-ups"]
    J --> K["Evaluation Heuristics"]
    K --> L["Markdown Report"]
```

## Features

- Streamlit demo UI for local interview preparation.
- TXT ingestion for CV, job description, and project notes.
- PDF and DOCX ingestion when optional libraries are installed.
- Text cleaning, chunking, and metadata tracking by source file, section type, and chunk id.
- Offline deterministic local embedding backend plus keyword retrieval fallback.
- Audio transcription wrapper for optional Whisper/faster-whisper backends.
- Manual transcript path that works without audio dependencies.
- Optional OpenAI client when `OPENAI_API_KEY` exists.
- Deterministic mock LLM fallback when no API key is configured.
- Coaching output with suggested answer, STAR answer, technical explanation, and follow-up questions.
- Evaluation summary with measured latency when available, optional WER, relevance heuristic, faithfulness heuristic, and hallucination-risk flags.
- Markdown report generation at `reports/speech_demo_report.md`.
- Pytest coverage for core modules.

## Folder Structure

```text
real-time-speech-interview-assistant/
  README.md
  PROJECT_INSTRUCTIONS.md
  PROJECT_PLAN.md
  CHECKPOINT.md
  .gitignore
  .env.example
  requirements.txt
  pyproject.toml
  app.py
  src/
    config.py
    document_loader.py
    chunking.py
    embeddings.py
    vector_store.py
    retriever.py
    transcription.py
    llm_client.py
    prompt_templates.py
    coaching_engine.py
    evaluation.py
    report_writer.py
    utils.py
  data/
    sample_cv/sample_cv.txt
    sample_jd/sample_jd.txt
    sample_project_notes/sample_project_notes.txt
    sample_audio/README.md
  reports/
    speech_demo_report.md
  tests/
  screenshots/
```

## Quick Start

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
streamlit run app.py
```

On macOS/Linux, activate with:

```bash
source .venv/bin/activate
```

## Configuration

Copy `.env.example` to `.env` only if you want local environment configuration.

```bash
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
TRANSCRIPTION_BACKEND=auto
```

OpenAI is optional. If `OPENAI_API_KEY` is absent, the app uses a deterministic mock LLM response so the demo still runs locally without paid APIs.

## Demo Workflow

1. Run `streamlit run app.py`.
2. Keep `Use sample documents` selected, or upload a CV, job description, and project notes.
3. Click `Build Knowledge Base`.
4. Upload audio or paste a transcript/interview question.
5. Click `Generate Coaching Output`.
6. Review transcript, retrieved context, suggested answer, STAR answer, follow-up questions, and evaluation summary.
7. Open `reports/speech_demo_report.md` for the generated markdown report.

## Evaluation Methodology

This project does not fake metrics.

- Transcription latency: measured only when audio transcription is attempted.
- WER: computed only when a reference transcript is provided.
- Answer relevance: lexical overlap between transcript/question keywords and the response plus retrieved context.
- Context faithfulness: lexical support ratio between response terms and retrieved context terms.
- Hallucination risk: flags unsupported specific numeric claims and marks risk level using transparent heuristics.

If a metric is unavailable, the output says `not measured`.

## Limitations

- The deterministic local embedding backend is an offline fallback, not a replacement for a trained semantic embedding model.
- Whisper/faster-whisper transcription requires optional packages and model availability.
- The mock LLM is deterministic and useful for demos/tests, but it is not a reasoning model.
- Evaluation heuristics are simple lexical checks and are not validated quality metrics.
- No private CVs, job descriptions, audio files, secrets, or API keys are committed.

## Future Roadmap

- Add reference transcript upload for WER in the UI.
- Add optional FAISS persistence for larger document collections.
- Add richer evaluation with labeled examples.
- Add screenshots and demo video after running the UI.
- Add CI for linting and tests.

## Resume-Safe Claims

- Built a Python and Streamlit Speech AI interview coaching assistant.
- Implemented document ingestion, chunking, metadata tracking, retrieval, prompt templates, and report generation.
- Added optional OpenAI integration with deterministic offline mock fallback.
- Added transparent heuristic evaluation that marks unmeasured metrics as `not measured`.
- Added tests for chunking, retrieval fallback, LLM fallback, evaluation heuristics, and report writing.
