from src.prompt_templates import COACHING_PROMPT, build_prompt, format_context


def test_format_context_includes_source_label():
    context = [{"text": "Python RAG project", "metadata": {"source_file": "sample.txt", "section_type": "cv"}}]
    formatted = format_context(context)
    assert "[cv: sample.txt]" in formatted


def test_build_prompt_includes_transcript_and_context():
    prompt = build_prompt(COACHING_PROMPT, "Tell me about RAG", [])
    assert "Tell me about RAG" in prompt
    assert "No retrieved context available." in prompt
