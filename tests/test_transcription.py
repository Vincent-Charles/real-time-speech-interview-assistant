from src.transcription import manual_transcript_result, transcribe_audio


def test_manual_transcript_result_cleans_text():
    result = manual_transcript_result("  hello\nworld  ")
    assert result.transcript == "hello world"
    assert result.backend == "manual"
    assert result.latency_seconds is None


def test_transcribe_audio_without_audio_requests_manual_fallback():
    result = transcribe_audio()
    assert result.transcript == ""
    assert "paste transcript manually" in result.status
