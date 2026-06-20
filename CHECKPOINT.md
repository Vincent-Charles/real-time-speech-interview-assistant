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
