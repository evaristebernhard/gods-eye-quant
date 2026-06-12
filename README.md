# GodsEye Quant

`gods-eye-quant` is the main repository for GodsEye quantitative systems. It provides a unified Python package namespace, `godseye_quant`, where product modules such as `data_platform`, `research`, `strategy`, `execution`, and `risk` can evolve without becoming separate top-level packages.

The repository currently starts with the `data_platform` module and the project hygiene needed for collaborative development:

- reproducible local development with `pyproject.toml`;
- linting, formatting, and tests in CI;
- a documented source layout under `src/godseye_quant/data_platform`;
- starter architecture notes for the data platform roadmap within the broader quant platform.

## Repository layout

```text
.
├── .github/workflows/ci.yml       # Pull request checks
├── docs/architecture.md           # GodsEye Quant and data platform architecture notes
├── src/godseye_quant/             # Unified Python namespace for repository modules
│   ├── __init__.py                # Top-level package metadata helpers
│   ├── py.typed                   # Typing marker for the package namespace
│   └── data_platform/             # Data platform module source
├── tests/                         # Unit tests
├── pyproject.toml                 # Project metadata and tool config
└── README.md                      # Project overview
```

Future modules should be added below the same namespace:

```text
src/godseye_quant/
├── data_platform/
├── research/
├── strategy/
├── execution/
└── risk/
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

Run the data platform module through the unified package namespace:

```bash
python -m godseye_quant.data_platform
```

Expected output:

```text
gods-eye-quant data_platform 0.1.0
```
