"""Streamlit entry point for the Real-Time Speech Interview Assistant."""

from pathlib import Path
from tempfile import NamedTemporaryFile

from src.coaching_engine import CoachingEngine
from src.document_loader import (
    chunks_from_documents,
    load_document_from_bytes,
    load_documents,
    sample_document_paths,
)
from src.evaluation import evaluate_output
from src.report_writer import write_report
from src.retriever import build_retriever
from src.transcription import transcribe_audio
from src.utils import project_title


def main() -> None:
    try:
        import streamlit as st
    except ImportError as exc:
        raise RuntimeError("Streamlit is required to run the demo UI. Install requirements.txt.") from exc

    st.set_page_config(page_title=project_title(), layout="wide")
    st.title(project_title())

    if "chunks" not in st.session_state:
        st.session_state.chunks = []
    if "retriever" not in st.session_state:
        st.session_state.retriever = None
    if "last_report_path" not in st.session_state:
        st.session_state.last_report_path = None

    with st.sidebar:
        st.header("Knowledge Base")
        use_samples = st.checkbox("Use sample documents", value=True)
        cv_files = st.file_uploader("CV / resume", type=["txt", "pdf", "docx"], accept_multiple_files=True)
        jd_files = st.file_uploader("Job description", type=["txt", "pdf", "docx"], accept_multiple_files=True)
        project_files = st.file_uploader("Project notes", type=["txt", "pdf", "docx"], accept_multiple_files=True)
        top_k = st.slider("Retrieved chunks", min_value=1, max_value=8, value=4)

        if st.button("Build Knowledge Base", use_container_width=True):
            documents = []
            if use_samples:
                documents.extend(load_documents(sample_document_paths()))
            for files, section in [(cv_files, "cv"), (jd_files, "job_description"), (project_files, "project_notes")]:
                for uploaded in files or []:
                    documents.append(load_document_from_bytes(uploaded.name, uploaded.getvalue(), section_type=section))
            st.session_state.chunks = chunks_from_documents(documents)
            st.session_state.retriever = build_retriever(st.session_state.chunks, use_vector=True)
            st.success(f"Knowledge base built with {len(st.session_state.chunks)} chunks.")

    audio_file = st.file_uploader("Interview audio", type=["wav", "mp3", "m4a", "ogg"])
    manual_transcript = st.text_area(
        "Transcript or interview question",
        height=160,
        placeholder="Paste a transcript or interview question here. This path works without audio dependencies.",
    )

    transcript_result = None
    if audio_file is not None and not manual_transcript.strip():
        suffix = Path(audio_file.name).suffix
        with NamedTemporaryFile(delete=False, suffix=suffix) as temp_audio:
            temp_audio.write(audio_file.getvalue())
            temp_path = temp_audio.name
        transcript_result = transcribe_audio(temp_path)
        manual_transcript = transcript_result.transcript
        if not transcript_result.transcript:
            st.warning(transcript_result.status)

    if st.button("Generate Coaching Output", type="primary"):
        if not st.session_state.retriever:
            st.error("Build the knowledge base first.")
            return
        if not manual_transcript.strip():
            st.error("Upload transcribable audio or paste a transcript/question.")
            return

        transcript_result = transcript_result or transcribe_audio(manual_transcript=manual_transcript)
        engine = CoachingEngine(st.session_state.retriever, top_k=top_k)
        output = engine.generate(transcript_result.transcript)
        evaluation = evaluate_output(
            transcript=transcript_result.transcript,
            response=output.suggested_answer,
            retrieved_context=output.retrieved_context,
            transcription_latency_seconds=transcript_result.latency_seconds,
        )

        st.subheader("Transcript")
        st.write(output.transcript)

        st.subheader("Retrieved Context")
        for item in output.retrieved_context:
            source = item.metadata.get("source_file", "unknown")
            section = item.metadata.get("section_type", "document")
            st.markdown(f"**{section} | {source} | score {item.score:.3f}**")
            st.write(item.text)

        left, right = st.columns(2)
        with left:
            st.subheader("Suggested Answer")
            st.write(output.suggested_answer)
            st.subheader("Technical Explanation")
            st.write(output.technical_explanation)
        with right:
            st.subheader("STAR Answer")
            st.write(output.star_answer)
            st.subheader("Follow-Up Questions")
            st.write(output.follow_up_questions)

        st.subheader("Evaluation Summary")
        st.json(evaluation.to_dict())

        report_path = write_report(
            files_used=[chunk.metadata.get("source_file", "unknown") for chunk in st.session_state.chunks],
            transcript=output.transcript,
            retrieved_context=output.retrieved_context,
            coaching_output=output,
            evaluation=evaluation.to_dict(),
        )
        st.session_state.last_report_path = str(report_path)
        st.success(f"Report written to {report_path}")

    if st.session_state.last_report_path:
        st.caption(f"Latest report: {st.session_state.last_report_path}")


if __name__ == "__main__":
    main()
