"""Small pure functions used in the early Python lessons."""

from collections.abc import Iterable


def classify_severity(score: float) -> str:
    """Map a CVSS-like numeric score to a simple severity label.

    This is a teaching exercise, not a replacement for the official CVSS rubric.
    """
    if not 0 <= score <= 10:
        raise ValueError("score must be between 0 and 10")
    if score == 0:
        return "none"
    if score < 4:
        return "low"
    if score < 7:
        return "medium"
    if score < 9:
        return "high"
    return "critical"


def count_failed_logins(events: Iterable[dict[str, object]]) -> int:
    """Count events whose `outcome` field is exactly `failure`."""
    return sum(event.get("outcome") == "failure" for event in events)
