from __future__ import annotations

from data_platform import get_version


def test_get_version_returns_initial_version() -> None:
    assert get_version() == "0.1.0"
