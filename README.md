# Prompt Generator

[![CI](https://github.com/YOUR_GITHUB_ORG/YOUR_REPO/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/YOUR_GITHUB_ORG/YOUR_REPO/actions/workflows/ci.yml)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen)](#)

Small CLI to generate markdown prompt templates from local documents (PDF, DOCX, XLSX, TXT).

## Quick setup

Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the CLI (from repo root):

```bash
PYTHONPATH=src python3 -m promptgen.cli generate --input tests/fixtures/sample.txt --outdir ./out
# or using the bundled entrypoint (make executable):
./bin/promptgen generate --input tests/fixtures/sample.txt --outdir ./out
```

## Build & Install

Build a source distribution and wheel (requires `build`):

```bash
python -m pip install --upgrade build
````markdown
# Prompt Generator

[![CI](https://github.com/peg24/PromptGenerator/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/peg24/PromptGenerator/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/badge/pypi-unreleased-lightgrey)](#)

Small CLI to generate markdown prompt templates from local documents (PDF, DOCX, XLSX, TXT).

## Quick setup

Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the CLI (from repo root):

```bash
PYTHONPATH=src python3 -m promptgen.cli generate --input tests/fixtures/sample.txt --outdir ./out
# or using the bundled entrypoint (make executable):
./bin/promptgen generate --input tests/fixtures/sample.txt --outdir ./out
```

Dry-run example (shows planned outputs without writing files):

```bash
PYTHONPATH=src python3 -m promptgen.cli generate --input tests --outdir ./out --recursive --dry-run
```

## Build & Install

Build a source distribution and wheel (requires `build`):

```bash
python -m pip install --upgrade build
python -m build
```

Install locally from source (editable):

```bash
python -m pip install -e .
# or install the built wheel (adjust filename as needed):
pip install dist/promptgen-0.1.0-py3-none-any.whl
```

This will install the `promptgen` console script (or you can continue to use `./bin/promptgen`).

## Pre-commit & Formatting

We provide `.pre-commit-config.yaml` with `black`, `ruff`, and `isort`. To enable locally:

```bash
python -m pip install --upgrade pip
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

## Poppler (optional, improves PDF extraction)

For better PDF text extraction install `pdftotext` from Poppler. Examples:

```bash
# macOS (Homebrew)
brew install poppler

# Debian/Ubuntu
sudo apt-get update && sudo apt-get install -y poppler-utils

# Windows: install Poppler binaries and add to PATH
```

## Tests

Run the test suite locally:

```bash
source .venv/bin/activate
PYTHONPATH=src pytest
```

## Release & Publishing

We include a disabled GitHub Actions publish workflow at `.github/workflows/publish.yml`.
To publish to PyPI from CI:

1. Enable the workflow and set the `PYPI_API_TOKEN` secret in your repository settings.
2. Push a tag like `v0.1.0` to trigger the publish job.

Local commands to create and push a tag:

```bash
git tag v0.1.0
git push origin --tags
```

## Quickstart and docs

See `specs/001-prompt-generator-tool/quickstart.md` for extended examples and platform notes.

````

