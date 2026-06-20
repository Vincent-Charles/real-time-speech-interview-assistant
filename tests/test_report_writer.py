from src.report_writer import format_report


def test_format_report_includes_title_and_body():
    report = format_report("Demo", "Body")
    assert report.startswith("# Demo")
    assert "Body" in report

