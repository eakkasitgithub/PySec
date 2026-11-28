"""Filesystem path exercises.

The helper blocks straightforward traversal after canonical path resolution. It is
not a complete sandbox and does not eliminate time-of-check/time-of-use races.
"""

from pathlib import Path


def resolve_under(root: str | Path, untrusted_path: str) -> Path:
    """Resolve a candidate path and reject it if it escapes `root`."""
    base = Path(root).resolve(strict=True)
    candidate = (base / untrusted_path).resolve(strict=False)
    if not candidate.is_relative_to(base):
        raise ValueError("path escapes the permitted directory")
    return candidate
