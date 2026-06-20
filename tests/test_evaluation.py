from src.evaluation import evaluate_output, measured_or_not, word_error_rate


def test_measured_or_not_marks_missing_metric():
    assert measured_or_not(None) == "not measured"


def test_word_error_rate_is_only_measured_with_reference():
    assert word_error_rate(None, "hello") == "not measured"
    assert word_error_rate("hello world", "hello") == 0.5


def test_evaluate_output_uses_transparent_heuristics():
    context = [{"text": "Python retrieval Streamlit project", "metadata": {}}]
    summary = evaluate_output(
        transcript="Tell me about Python retrieval",
        response="I built a Python retrieval project with 99 percent accuracy.",
        retrieved_context=context,
    ).to_dict()
    assert summary["transcription_latency_seconds"] == "not measured"
    assert summary["wer"] == "not measured"
    assert summary["answer_relevance"] > 0
    assert summary["hallucination_risk"]["level"] == "high"
