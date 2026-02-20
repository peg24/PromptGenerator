---
description: "Generated task list for Prompt Generator feature"
---

# Tasks: Prompt Generator Tool

**Input**: Design documents from `/specs/001-prompt-generator-tool/`

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Create Python virtual environment and document activation in README.md (README.md)
- [X] T002 Add `pyproject.toml` with project metadata and build config (pyproject.toml)
 - [X] T003 Update and pin dependencies in requirements.txt (requirements.txt)
- [X] T004 [P] Add CLI entrypoint script and make it executable (`bin/promptgen` and src/promptgen/cli.py)
- [X] T005 [P] Add formatting/linting and pre-commit config (`pyproject.toml`, .pre-commit-config.yaml)

---

## Phase 2: Foundational (Blocking Prerequisites)

- [ ] T006 Implement configuration handling (max-size, workers, outdir) in src/promptgen/cli.py and src/promptgen/utils.py
 - [X] T006 Implement configuration handling (max-size, workers, outdir) in src/promptgen/cli.py and src/promptgen/utils.py
- [ ] T007 [P] Implement robust error handling and documented exit codes in src/promptgen/cli.py (refer to specs/001-prompt-generator-tool/contracts/cli.md)
 - [X] T007 [P] Implement robust error handling and documented exit codes in src/promptgen/cli.py (refer to specs/001-prompt-generator-tool/contracts/cli.md)
 - [X] T008 [P] Add logging configuration and tests in src/promptgen/cli.py and tests/unit/test_cli.py
 - [X] T009 Create and document the prompt template schema and validator in src/promptgen/template.py and specs/001-prompt-generator-tool/data-model.md
- [ ] T010 Implement file discovery (files, folders, glob patterns, recursive) and size filtering in src/promptgen/io.py and tests/unit/test_io.py
 - [X] T010 Implement file discovery (files, folders, glob patterns, recursive) and size filtering in src/promptgen/io.py and tests/unit/test_io.py

---

## Phase 3: User Story 1 - Generate Prompt from Local File (Priority: P1) 🎯 MVP

**Goal**: Allow users to provide files, folders or globs and generate one markdown prompt template per supported file (PDF, DOCX, XLSX, TXT) into a user-specified output directory.

**Independent Test**: Run `promptgen generate --input tests/fixtures/sample.pdf --outdir tests/output/` and verify a valid markdown file is created under `tests/output/` containing the YAML front-matter and prompt body.

### Implementation

 - [X] T011 [US1] [P] Ensure parser adapters exist for supported types in src/promptgen/parsers/ (`.txt`, `.docx`, `.xlsx`, `.pdf`)
 - [X] T012 [US1] [P] Add/verify `pdftotext` (poppler) fallback and mark extractor in metadata in src/promptgen/parsers/pdf.py
- [X] T013 [US1] Implement `generate_template()` to write markdown templates with YAML front-matter in src/promptgen/template.py and add tests in tests/unit/test_template.py
- [X] T014 [US1] Implement CLI `generate` command wiring discovery → parsing → template generation in src/promptgen/cli.py
 - [X] T015 [US1] [P] Add unit tests for each parser in tests/unit/test_parsers_docx.py, tests/unit/test_parsers_excel.py, tests/unit/test_parsers_pdf.py, tests/unit/test_parsers_text.py
   - [X] T016 [US1] Add an integration test that runs the full pipeline on sample fixtures and validates output templates (tests/integration/test_generate.py)
   - [X] T017 [US1] Enforce max-file-size behavior in src/promptgen/io.py and add tests in tests/unit/test_io.py
   - [X] T018 [US1] Ensure CLI creates the output directory when missing in src/promptgen/cli.py
 - [X] T019 [US1] Implement `--dry-run` behavior that validates processing without writing templates in src/promptgen/cli.py and add a unit test

---

## Remediation & Test tasks (address spec/plan consistency)

 - [X] T026 Update `spec.md` to merge duplicate FRs and clarify glob support (specs/001-prompt-generator-tool/spec.md)
 - [X] T027 Reconcile performance targets and add benchmark task + perf tests (specs/001-prompt-generator-tool/plan.md, tests/perf/)
 - [X] T028 Add CLI contract file and tests to assert exit codes/messages (specs/001-prompt-generator-tool/contracts/cli.md, tests/unit/test_cli_errors.py)
 - [X] T029 Add explicit tests and acceptance criteria for edge-cases: empty files produce minimal template + warning; >10MB files are skipped with exit code `5` (tests/unit/test_edge_cases.py)

---

## Phase 4: Polish & Cross-Cutting Concerns

 - [X] T020 [P] Implement `promptgen list` and a template index writer `src/promptgen/index.py` and CLI hook in src/promptgen/cli.py
 - [X] T021 [P] Add quickstart and poppler installation notes to specs/001-prompt-generator-tool/quickstart.md and README.md
 - [X] T022 Package the project (pyproject.toml) and add build instructions in README.md
 - [X] T023 Add CI workflow to run tests and lint (`.github/workflows/ci.yml`)
 - [X] T024 [P] Add and enable pre-commit hooks (`.pre-commit-config.yaml`) and code formatters (black/isort) configured in pyproject.toml
 - [X] T025 Prepare release v0.1.0: bump version in pyproject.toml, create CHANGELOG.md and draft release notes (CHANGELOG.md, pyproject.toml)

---

## Dependencies & Execution Order

- **Phase 1 (Setup)**: Can start immediately.
- **Phase 2 (Foundational)**: Blocks User Story 1 — complete before Phase 3.
- **Phase 3 (US1)**: Dependent on Phase 2; within the story, parser tests (T015) and template tests (T013) can be implemented in parallel where possible.
- **Phase 4 (Polish)**: Follows completion of core user story.

## Parallel Opportunities

- Tasks marked `[P]` are safe to run in parallel (different files or independent configs). Examples: T004, T005, T007, T008, T011, T012, T015, T020, T021, T024.

## Independent Test Criteria (per user story)

- **US1**: Given a single supported input file, the pipeline writes a `.md` file in the specified output directory containing:
  - Valid YAML front-matter with keys: `id`, `source_path`, `source_type`, `created_at`, `extractor` (if applicable)
  - A `prompt` section with at least one meaningful sentence derived from the source text

## Suggested MVP Scope

- MVP = Complete Phase 1 + Phase 2 + Phase 3 (User Story 1 only). Deliver a working CLI `promptgen generate` that supports files, folders, and glob patterns for the four supported file types, writes `.md` templates, and includes unit tests for parsers and template writer.

## Format Validation

- All tasks in this document follow the required checklist format: `- [ ] T### [P?] [US?] Description with file path`.

---

Generated file: specs/001-prompt-generator-tool/tasks.md
# Implementation Tasks: Prompt Generator Tool

Created: 2026-02-20
Feature branch: `001-prompt-generator-tool`

## Sprint tasks

1. Scaffold and core implementation (completed)
   - `src/promptgen/` package, CLI, `io`, `parsers`, `template`, utilities
   - Unit tests for IO, parsers (txt/docx/xlsx), and template generation

2. CLI improvements (in-progress)
   - Add logging and verbosity flags
   - Implement `--workers` parallel parsing safely (thread/process)
   - Improve error handling and exit codes per `contracts/cli.md`

3. Parser improvements
   - Improve PDF extraction: add optional `pdftotext` (poppler) integration for better results
   - Add heuristics for extracting headings and tables from DOCX/XLSX
   - Add tests for PDF parser with sample PDFs

4. Template features
   - Implement optional template index file (`templates_index.json`) in output dir
   - Add PII scrub option (configurable rules)
   - Add `promptgen list` CLI to list generated templates and metadata

5. Packaging and docs
   - Add `pyproject.toml` or `setup.cfg` for packaging
   - Update `README.md` with examples and installation
   - Complete `quickstart.md` with platform notes (macOS/Linux)

6. Quality & CI
   - Add linting (flake8/ruff) and pre-commit hooks
   - Add GitHub Actions workflow for tests on push
   - Add integration tests for typical folder runs

7. Release & handoff
   - Tag release `v0.1.0`
   - Prepare release notes describing limitations (10MB limit, local-only)


## Notes
- Prioritize CLI improvements and PDF parser enhancements next.
- Packaging and CI can be done in parallel once core features stabilized.
