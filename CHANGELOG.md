# Changelog

All notable changes to this project will be documented in this file.

## v0.1.0 - 2026-02-20

### Highlights

- Add `promptgen` CLI with `generate` command to convert local files into
  markdown prompt templates.
- Support for `.pdf`, `.docx`, `.xlsx`, and `.txt` input formats with parser
  adapters and unit tests.
- PDF extraction includes a fallback to `pdftotext` (Poppler) when available;
  extractor metadata is recorded in templates.
- Templates are written as Markdown files with YAML front-matter (`id`,
  `source_path`, `source_type`, `created_at`, `extractor`, etc.).
- Added `promptgen list` subcommand and `templates_index.json` writer to index
  generated templates.
- Added `specs/001-prompt-generator-tool/quickstart.md` and README poppler notes
  with platform install instructions for `pdftotext`.
- Packaging metadata added via `pyproject.toml` and a `promptgen` console
  script entrypoint.
- Pre-commit config with `black`, `ruff`, and `isort` and editor/lint configs in
  `pyproject.toml`.
- Continuous Integration workflow (GitHub Actions) to run tests and linting.

### Bug Fixes & Improvements

- CLI: robust error handling and documented exit codes; creates output
  directory when missing; enforces configurable max-file-size; supports
  `--workers` concurrency.
- Parsers: lazy-import optional dependencies to allow graceful degradation when
  optional libs are not installed.
- Tests: unit and integration tests added and validated (`18 passed`,
  multiple warnings about UTC datetimes noted).

### Known Limitations

- Default max file size is 10MB; files larger than this are skipped unless
  `--max-size` is set.
- PDF extraction quality depends on the input; installing `pdftotext` from
  Poppler improves results for complex PDFs.
- Optional dependencies (`python-docx`, `openpyxl`, `pdfminer.six`,
  `pyyaml`) are not required at runtime but some features will be unavailable
  if they are not installed.

### Install & Release

Build and install locally:

```bash
python -m pip install --upgrade build
python -m build
pip install dist/promptgen-0.1.0-py3-none-any.whl
```

Run tests:

```bash
source .venv/bin/activate
PYTHONPATH=src pytest
```

### Next Steps

- Add `promptgen list` output pagination and richer metadata queries.
- Add a `promptgen publish` workflow to upload releases to PyPI or GitHub
  Packages (requires CI secrets).
- Address UTC datetime deprecation warnings by using timezone-aware datetimes.
