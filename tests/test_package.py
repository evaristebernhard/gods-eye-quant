from __future__ import annotations

from godseye_quant import get_version
from godseye_quant.data_platform import get_version as get_data_platform_version


def test_get_version_returns_initial_version() -> None:
    assert get_version() == "0.1.0"


def test_data_platform_uses_repository_version() -> None:
    assert get_data_platform_version() == "0.1.0"
