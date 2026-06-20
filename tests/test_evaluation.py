from src.evaluation import measured_or_not


def test_measured_or_not_marks_missing_metric():
    assert measured_or_not(None) == "not measured"

