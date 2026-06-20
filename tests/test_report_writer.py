from types import SimpleNamespace

from src.report_writer import format_report, write_report


def test_format_report_includes_title_and_body():
    report = format_report("Demo", "Body")
    assert report.startswith("# Demo")
    assert "Body" in report


def test_write_report_creates_markdown(tmp_path):
    output_path = tmp_path / "report.md"
    coaching_output = SimpleNamespace(
        suggested_answer="answer",
        star_answer="star",
        follow_up_questions="questions",
    )
    path = write_report(["cv.txt"], "transcript", [], coaching_output, {"wer": "not measured"}, output_path)
    text = path.read_text(encoding="utf-8")
    assert path == output_path
    assert "cv.txt" in text
    assert "not measured" in text
