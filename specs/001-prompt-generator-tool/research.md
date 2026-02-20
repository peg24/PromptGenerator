# Research: Prompt Generator Tool

Date: 2026-02-20
Feature: Prompt Generator Tool (local files → markdown prompt templates)

## Goal
Resolve open technical choices and pick libraries/tools for parsing PDF, DOCX, XLSX, text extraction, and glob handling; define a simple markdown prompt template schema.

---

## R1 — PDF parsing

Decision: Use `pdfminer.six` for initial implementation.

Rationale:
- Best pure-Python accuracy for text extraction from PDFs (layout-aware).  
- No external system dependency (unlike `pdftotext` which requires poppler).  
- Well-maintained and widely used.

Alternatives considered:
- `PyPDF2`: simpler API, better for PDF manipulation than extraction; less accurate on complex layouts.  
- `pdftotext` (poppler): excellent extraction quality but adds native dependency (poppler) which complicates cross-platform installs.

Notes: If `pdfminer.six` proves too slow on certain documents, evaluate `pdftotext` as an opt-in faster path with installation instructions in `quickstart.md`.

---

## R2 — Excel (.xlsx) parsing

Decision: Use `openpyxl` for reading `.xlsx`. Offer `pandas` as an optional helper for table-heavy extraction.

Rationale:
- `openpyxl` is lightweight and sufficient to read cell content and sheets.  
- `pandas` (with `openpyxl` engine) simplifies extracting tabular data into CSV/text when required, but is heavier.

Alternatives considered:
- `xlrd` (older support) — not recommended for modern `.xlsx` files.  
- `pandas` as default — more convenient for tables, but adds more dependencies and startup time.

---

## R3 — Word (.docx) parsing

Decision: Use `python-docx` (the `docx` package) for `.docx` extraction.

Rationale:
- Mature, pure-Python library to read paragraphs, headings, and basic formatting.  
- Good control over extracting structured pieces (headings, tables, paragraphs).

Alternatives considered:
- Converting DOCX to plain text via external tools — increases complexity and dependencies.

---

## R4 — Plain text

Decision: Native file read with encoding detection fallback.

Rationale:
- Plain text files are simple; attempt to read with UTF-8, and fallback to `chardet` detection when decoding fails.

Alternatives considered:
- Always use `chardet` — adds dependency; prefer only when needed.

---

## R5 — Glob / wildcard / folder scanning

Decision: Use Python builtin `glob` / `pathlib.Path.rglob` for glob expansion and recursive scanning.

Rationale:
- Built-in functionality supports `**` semantics with `recursive=True` and is portable.  
- Avoids adding `glob2` unless we need additional features.

Alternatives considered:
- `glob2` — backward-compatible with advanced features; keep as fallback if builtin proves insufficient.

---

## R6 — Prompt template schema

Decision: Use a lightweight markdown file with YAML front-matter for metadata followed by structured prompt sections.

Suggested schema (example):

---
metadata (YAML front-matter):
- source_path: absolute/original path
- source_type: pdf|docx|xlsx|txt
- extracted_summary: short summary (first N chars)
- tags: []
- created_at: ISO timestamp
---

# Prompt

Context:

<extracted/condensed context>

Instructions:

<guidance for the model>

Placeholders:
- {{TITLE}}
- {{SUMMARY}}

Example usage:

```text
# How to call
{prompt body}
```

Rationale:
- YAML front-matter makes metadata machine-readable and easy to extend.  
- Explicit sections (Context / Instructions / Placeholders / Example usage) keep prompts consistent and testable.

---

## R7 — Edge cases & limits

Decisions / guidance:
- Max file size: enforce 10MB limit (configurable) — larger files are skipped with a clear warning to the user.  
- Empty files: generate a minimal template containing metadata and a warning comment.  
- Unsupported/ binary files: detect by file extension and basic MIME check; skip with an informative message.
- Encoding: try UTF-8, fallback to `chardet` when needed.

---

## TECH STACK (final)

- Python 3.11 (target)  
- Core libs: `pdfminer.six`, `python-docx`, `openpyxl`  
- CLI: `typer` (or `argparse` if minimal)  
- Testing: `pytest`  
- Utilities: `chardet` (optional, on decode failure), builtin `glob` / `pathlib` for scanning  
- Packaging: `pyproject.toml` / `requirements.txt` (decide in Phase 1)

---

## Next steps (Phase 1 inputs)

1. Create `data-model.md` describing the `PromptTemplate` entity (fields, validations).  
2. Create CLI contract under `contracts/` (commands, flags, error codes).  
3. Create `quickstart.md` with install and run instructions (include notes about optional native deps like `pdftotext` if documented).  
4. Start implementation scaffold (`src/promptgen/`), implement file discovery and text extraction adapters, and add unit tests for each parser.

---

## Notes & rationale summary

This set of choices prioritizes portability (no native dependencies), accuracy for typical document collections, and a lightweight dependency set for easy installation. Where heavier libraries (e.g., `pandas`) may help, they are kept optional to preserve a small baseline install.


