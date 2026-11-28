import pytest

from pysec.fundamentals import classify_severity, count_failed_logins


def test_classify_severity_boundaries() -> None:
    assert classify_severity(0) == "none"
    assert classify_severity(3.9) == "low"
    assert classify_severity(4) == "medium"
    assert classify_severity(7) == "high"
    assert classify_severity(9) == "critical"


@pytest.mark.parametrize("score", [-0.1, 10.1])
def test_classify_severity_rejects_out_of_range(score: float) -> None:
    with pytest.raises(ValueError):
        classify_severity(score)


def test_count_failed_logins() -> None:
    events = [
        {"outcome": "success"},
        {"outcome": "failure"},
        {"outcome": "failure"},
    ]
    assert count_failed_logins(events) == 2
