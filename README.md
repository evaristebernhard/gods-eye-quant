# Data Platform

A foundational repository for building and operating the GodsEye quantitative data platform.

The project starts with a small, typed Python package and repository hygiene needed for collaborative development:

- reproducible local development with `pyproject.toml`;
- linting, formatting, and tests in CI;
- a documented source layout under `src/data_platform`;
- starter architecture notes for the data platform roadmap.

## Repository layout

```text
.
├── .github/workflows/ci.yml  # Pull request checks
├── docs/architecture.md      # Data platform architecture notes
├── src/data_platform/        # Python package source
├── tests/                    # Unit tests
├── pyproject.toml            # Project metadata and tool config
└── README.md                 # Project overview
```

## Getting started

This repository targets Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[dev]'
```

## Development workflow

Run the same checks used by CI before opening a pull request:

```bash
ruff format --check .
ruff check .
pytest
```

## Package smoke test

```bash
python -m data_platform
```

Expected output:

```text
data-platform 0.1.0
```
