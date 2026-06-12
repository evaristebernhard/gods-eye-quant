"""Top-level namespace for the GodsEye Quant monorepo package."""

from __future__ import annotations

__all__ = ["__version__", "get_version"]

__version__ = "0.1.0"


def get_version() -> str:
    """Return the repository package version string."""
    return __version__
