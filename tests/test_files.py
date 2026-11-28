from pathlib import Path

import pytest

from pysec.files import resolve_under


def test_resolve_under_accepts_child(tmp_path: Path) -> None:
    assert resolve_under(tmp_path, "reports/today.txt") == tmp_path / "reports" / "today.txt"


def test_resolve_under_rejects_traversal(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="escapes"):
        resolve_under(tmp_path, "../../etc/passwd")


def test_resolve_under_rejects_absolute_outside_path(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="escapes"):
        resolve_under(tmp_path, "/etc/passwd")
