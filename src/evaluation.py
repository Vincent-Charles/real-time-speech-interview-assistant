"""Evaluation heuristics."""


def measured_or_not(value: float | None) -> str | float:
    return value if value is not None else "not measured"

