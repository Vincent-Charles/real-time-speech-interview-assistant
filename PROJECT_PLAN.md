# Project Plan

## Phase 0: Repo Bootstrap
- Create repository structure, docs, config files, sample data, and baseline tests.

## Phase 1: Document Ingestion and Chunking
- Load TXT, PDF, and DOCX where dependencies are installed.
- Clean and chunk source documents with metadata.

## Phase 2: Embeddings and Retrieval
- Build an embedding index when optional dependencies are available.
- Provide deterministic keyword fallback retrieval.

## Phase 3: Transcription Wrapper
- Add audio transcription wrapper with optional Whisper/faster-whisper.
- Provide manual transcript fallback.

## Phase 4: LLM Client and Prompt Templates
- Add optional OpenAI client.
- Add deterministic mock LLM fallback.

## Phase 5: Coaching Engine
- Combine transcript/question, retrieval, prompts, and LLM response generation.

## Phase 6: Evaluation Module
- Add transparent heuristics for latency, WER, relevance, faithfulness, and hallucination risk.

## Phase 7: Streamlit UI
- Build local demo UI for uploads, transcript entry, retrieval, coaching, evaluation, and report writing.

## Phase 8: Reports, Tests and GitHub Readiness
- Complete report writer, tests, README, and final project polish.

