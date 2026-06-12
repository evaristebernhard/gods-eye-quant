"""Command-line smoke test entry point for the data platform package."""

from __future__ import annotations

from data_platform import get_version


def main() -> None:
    """Print the installed package version."""
    print(f"data-platform {get_version()}")


if __name__ == "__main__":
    main()
