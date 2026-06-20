# Checkpoint

## Phase 0: Repo Bootstrap

- Completed phase: Phase 0
- Files created: initial repository docs, package skeleton, sample data, tests, config files
- Files modified: none
- Commands run: `python -m pytest` (sandboxed launch failed with Windows logon-session error), `python -m pytest` with escalated process access
- Tests passed: 5 passed
- Known issues: core functionality will be implemented in later phases; sandboxed `python.exe` launch failed in this environment, but the requested command passed with system Python when rerun with process access
- Next steps: implement document ingestion and chunking
- Resume-safe claims: initialized an open-source Speech AI interview assistant repository with runnable Python package structure

## Phase 1: Document Ingestion and Chunking

- Completed phase: Phase 1
- Files created: `tests/test_document_loader.py`
- Files modified: `src/document_loader.py`, `src/chunking.py`, `tests/test_chunking.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 9 passed
- Known issues: PDF and DOCX loading depend on optional libraries from `requirements.txt`; TXT loading is mandatory and implemented
- Next steps: implement embeddings, vector store, and retrieval fallback
- Resume-safe claims: implemented TXT document ingestion, text cleaning, chunking, and source metadata for CV/JD/project notes

## Phase 2: Embeddings and Retrieval

- Completed phase: Phase 2
- Files created: `tests/test_embeddings.py`
- Files modified: `src/embeddings.py`, `src/vector_store.py`, `src/retriever.py`, `tests/test_retriever.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 12 passed
- Known issues: `sentence-transformers` is optional and may attempt model download if enabled; deterministic local hashing embeddings and keyword fallback work offline
- Next steps: implement transcription wrapper with safe fallback behavior
- Resume-safe claims: implemented local deterministic vector retrieval and keyword fallback for RAG context retrieval

## Phase 3: Transcription Wrapper

- Completed phase: Phase 3
- Files created: `tests/test_transcription.py`
- Files modified: `src/transcription.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 14 passed
- Known issues: audio transcription requires optional Whisper or faster-whisper dependencies and model availability; manual transcript fallback is implemented and does not fake transcription
- Next steps: implement optional OpenAI LLM client, deterministic mock fallback, and prompt templates
- Resume-safe claims: implemented transcription wrapper with measured runtime when audio transcription runs and safe manual fallback otherwise

## Phase 4: LLM Client and Prompt Templates

- Completed phase: Phase 4
- Files created: `tests/test_prompt_templates.py`
- Files modified: `src/llm_client.py`, `src/prompt_templates.py`, `tests/test_llm_client.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 18 passed
- Known issues: OpenAI calls require `OPENAI_API_KEY` and the optional `openai` package; deterministic mock fallback is used when unavailable
- Next steps: implement coaching engine orchestration
- Resume-safe claims: implemented optional OpenAI LLM integration with deterministic local fallback and grounded prompt templates

## Phase 5: Coaching Engine

- Completed phase: Phase 5
- Files created: `tests/test_coaching_engine.py`
- Files modified: `src/coaching_engine.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 19 passed
- Known issues: generated answer quality depends on retrieved context and selected LLM backend; mock output is deterministic for offline demos
- Next steps: implement evaluation heuristics for latency, WER, relevance, faithfulness, and hallucination risk
- Resume-safe claims: implemented RAG orchestration that retrieves context and generates interview coaching sections through an LLM interface

## Phase 6: Evaluation Module

- Completed phase: Phase 6
- Files created: none
- Files modified: `src/evaluation.py`, `tests/test_evaluation.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 21 passed
- Known issues: relevance, faithfulness, and hallucination risk are simple lexical heuristics, not validated model-evaluation metrics
- Next steps: build Streamlit UI for uploads, manual transcript/audio path, coaching generation, evaluation display, and report writing
- Resume-safe claims: implemented transparent heuristic evaluation for latency, optional WER, answer relevance, context faithfulness, and hallucination-risk flags

## Phase 7: Streamlit UI

- Completed phase: Phase 7
- Files created: none
- Files modified: `app.py`, `src/document_loader.py`, `src/report_writer.py`, `tests/test_document_loader.py`, `tests/test_report_writer.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 23 passed
- Known issues: Streamlit UI depends on installed requirements; optional audio transcription still requires Whisper/faster-whisper availability
- Next steps: complete report writer, README, final tests, and GitHub readiness polish
- Resume-safe claims: implemented local Streamlit demo for document upload/sample loading, transcript input, RAG retrieval, coaching generation, evaluation display, and report writing

## Phase 8: Reports, Tests and GitHub Readiness

- Completed phase: Phase 8
- Files created: none
- Files modified: `README.md`, `PROJECT_INSTRUCTIONS.md`, `reports/speech_demo_report.md`, `src/report_writer.py`, `CHECKPOINT.md`
- Commands run: `python -m pytest`
- Tests passed: 23 passed
- Known issues: screenshots are not captured yet; optional model-backed transcription and OpenAI generation require local setup/API key
- Next steps: optionally add CI, screenshots, persistent vector indexes, and a reference-transcript UI path for WER
- Resume-safe claims: completed a standalone open-source-ready local Speech AI interview assistant with offline fallbacks, tests, documentation, and phase commits
