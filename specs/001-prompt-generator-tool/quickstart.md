# Quickstart: Prompt Generator Tool

This quickstart shows how to install and run the `promptgen` CLI to generate prompt templates from local files.

Requirements
- Python 3.11+
- pip

Install (recommended in a venv)

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If you prefer minimal deps for development, install only the core libs:

```bash
python -m pip install typer pdfminer.six python-docx openpyxl
```

Basic usage

Generate a prompt template from a single file:

```bash
promptgen generate --input /path/to/doc.pdf --outdir ./templates
```

Generate templates for all Word docs in a folder (recursive):

```bash
promptgen generate --input /path/to/folder --outdir ./templates --recursive
```

Generate using glob patterns:

```bash
promptgen generate --input "reports/**/*.pdf" --outdir ./templates
```

Dry-run (see what would be generated):

```bash
promptgen generate --input "." --outdir ./templates --recursive --dry-run
```

Notes
- Output files are written as Markdown files with YAML front-matter that records metadata about the source.
- The default maximum file size is 10MB; files larger than this are skipped unless you set `--max-size`.
- For PDFs with complex layouts you may optionally install `pdftotext` (poppler) and configure the tool to use it for better text extraction.

Poppler / pdftotext installation (examples):

```bash
# macOS (Homebrew)
brew install poppler

# Debian/Ubuntu
sudo apt-get update && sudo apt-get install -y poppler-utils

# Windows: install Poppler binaries and add to PATH
```

Where to go next
- See `specs/001-prompt-generator-tool/data-model.md` for the template metadata model.
- See `specs/001-prompt-generator-tool/contracts/cli.md` for full CLI contract and exit codes.
- After implementation scaffold, run the unit tests in `tests/` with `pytest`.
