# Implementation Plan: Prompt Generator Tool

**Branch**: `001-prompt-generator-tool` | **Date**: 2026-02-20 | **Spec**: [specs/001-prompt-generator-tool/spec.md](specs/001-prompt-generator-tool/spec.md)
**Input**: Feature specification from `/specs/001-prompt-generator-tool/spec.md`

## Summary

Create a small Python CLI tool that generates reusable prompt templates (markdown files) from local documents. The tool accepts individual files, folders (recursively), and glob-style wildcards. Supported input file types: PDF, Excel (.xlsx), Word (.docx), and plain text (.txt). Output templates are saved as `.md` files in a user-configurable local directory. Initial implementation will prioritize correctness, testability, and modularity.

## Technical Context

**Language/Version**: Python 3.11 (target)  
**Primary Dependencies**: `python-docx` (DOCX), `pdfminer.six` or `PyPDF2` (PDF parsing), `openpyxl` / `pandas` (Excel), `markdown` or manual markdown generation, `python-glob2` or builtin `glob` for patterns, `typer` or `argparse` for CLI, `pytest` for tests.  
**Storage**: Local filesystem (user-configurable directory).  
**Testing**: `pytest` for unit and integration tests.  
**Target Platform**: macOS and Linux (desktop).  
**Project Type**: Single CLI utility + small library (reusable functions).  
**Performance Goals**: Average generation time per document should be < 5s; worst-case end-to-end (full folder scans for typical sets) should complete within 30s (subject to I/O). Benchmarks: a `scripts/benchmark.py` helper and `tests/perf/test_benchmark.py` exist to validate basic performance characteristics; consider expanding perf tests for larger datasets.
**Constraints**: Max local file size 10MB (initial). Memory and CPU usage should remain modest; avoid loading many large files simultaneously.  
**Scale/Scope**: Single-user, local-first tool (no server component in V1).

## Constitution Check

Gates (must pass before Phase 0 research):
- Aligns with `PrompGenerator` constitution principles: Clarity, Modularity, Context-Richness, Goal-Oriented, Testability.  
- Non-functional constraints (ethical content) apply to prompt outputs; tool must not auto-generate or suggest disallowed content.

Status: PASS — the feature is scoped to local file processing, modular CLI, and has measurable success criteria consistent with the constitution.

## Project Structure

### Documentation (this feature)

```text
specs/001-prompt-generator-tool/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── tasks.md
```

### Source Code (repository root)

```text
src/promptgen/
├── __init__.py
├── cli.py            # CLI entry (typer/argparse)
├── io.py             # file discovery, glob expansion, folder scanning
├── parsers/
│   ├── __init__.py
│   ├── pdf.py        # PDF parsing adapter
│   ├── docx.py       # DOCX parsing adapter
│   ├── excel.py      # Excel parsing adapter
│   └── text.py       # plain text reader
├── template.py       # prompt template generation logic
└── utils.py          # helpers (markdown, sanitization)

tests/
├── unit/
└── integration/

bin/ (optional)
README.md
pyproject.toml or requirements.txt
```

**Structure Decision**: Single Python package `promptgen` exposing a CLI (`src/promptgen/cli.py`) and library functions for parsing and template generation. Tests live under `tests/` and quickstart docs in `specs/.../quickstart.md`.

## Phase 0: Outline & Research

Goal: Resolve any remaining "NEEDS CLARIFICATION" items, choose libraries, and define the prompt template format.

Research tasks (produce `research.md`):
- Task R1: Evaluate Python libraries for PDF parsing (compare `pdfminer.six`, `PyPDF2`, `pdftotext`) — Decision: choose one with best text extraction accuracy and license compatibility.
- Task R2: Evaluate Excel parsing options (`openpyxl`, `pandas` with `openpyxl`) for extracting text and tables.
- Task R3: Confirm DOCX parsing approach (`python-docx`) and extraction strategy (paragraphs, headings).
- Task R4: Define markdown prompt template schema: metadata header (source file, extraction date, original path, tags), prompt body with placeholders, example usage block.
- Task R5: Confirm glob/wildcard behavior using builtin `glob` vs `glob2` and recursive semantics (`**` support).
- Task R6: Research edge-case handling for empty/very large files and binary/executable files.

Phase 0 Deliverable: `/specs/001-prompt-generator-tool/research.md` containing decisions (library choices, rationale, alternatives) and final TECH STACK list for implementation.

## Phase 1: Design & Contracts

Prerequisite: `research.md` complete.

Phase 1 outputs (to create under `specs/001-prompt-generator-tool/`):
- `data-model.md`: Describe `PromptTemplate` entity, fields (id, source_path, source_type, extracted_text_summary, tags, created_at, template_body), validation rules.
- `contracts/cli.yaml` or `contracts/cli.md`: CLI contract describing commands, args, flags (e.g., `promptgen generate --input <path|glob> --outdir <dir> --recursive --dry-run`), exit codes, error messages.
- `quickstart.md`: How to install dependencies, run basic generation for a single file and a folder, examples of template output.

Agent context update: run `.specify/scripts/bash/update-agent-context.sh copilot` after design artifacts are created.

Constitution re-check: Validate design artifacts against constitution principles and document any deviations.

## Phase 2 (brief)

Plan to create tasks and an implementation sprint: unit tests, parser adapters, template generator, CLI, integration tests, and documentation. This will be captured in `tasks.md` by `/speckit.tasks`.

## Next Steps (immediate)

1. Run Phase 0 research tasks and create `research.md`.  
2. After approval, produce `data-model.md`, `contracts/`, and `quickstart.md`.  
3. Start implementation branch work per the structure above.

**Plan file**: /specs/001-prompt-generator-tool/plan.md
