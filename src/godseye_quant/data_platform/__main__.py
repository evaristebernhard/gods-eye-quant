"""Command-line smoke test entry point for the data platform module."""

from __future__ import annotations

from godseye_quant import get_version


def main() -> None:
    """Print the installed repository and module version."""
    print(f"gods-eye-quant data_platform {get_version()}")


if __name__ == "__main__":
    main()
