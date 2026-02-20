# Data Model: Prompt Generator Tool

Date: 2026-02-20

## Entities

### PromptTemplate

Description: A representation of a generated prompt template derived from a source file. Stored as a markdown file with YAML front-matter metadata.

Fields:
- `id` (string): UUID assigned to the generated template.
- `source_path` (string): Absolute path to the original source file.
- `source_type` (enum): One of `pdf`, `docx`, `xlsx`, `txt`.
- `source_name` (string): Original file name.
- `extracted_summary` (string): Short summary or excerpt of the extracted content (first ~200 characters).
- `extracted_text` (string): Full extracted text (may be omitted from persisted metadata to save space; stored in the `.md` body).
- `tags` (list[string]): Optional tags derived from filename, user input, or heuristics.
- `created_at` (datetime): ISO 8601 timestamp when the template was generated.
- `template_path` (string): Path to the generated markdown file.
- `status` (enum): `generated`, `skipped`, `error`.
- `error_message` (string|null): Error details when status is `error`.

Validation rules:
- `source_path` must exist and be a regular file when generating (unless generating from remote input in future iterations).
- `source_type` must map to a supported parser.
- `extracted_summary` should be <= 1000 characters (trim if necessary).
- `template_path` must be within the user-configured output directory.

State transitions:
- Initial state: N/A (template is created during generation).
- On success: status -> `generated` and `created_at` set.
- On skip (unsupported, oversized): status -> `skipped` with `error_message` describing reason.
- On failure: status -> `error` with `error_message`.

Storage & persistence:
- Templates are saved as markdown files containing YAML front-matter (mirroring the fields above) followed by the prompt sections.
- A lightweight index (JSON) may be maintained in the output directory (e.g., `templates_index.json`) to speed lookups; this is optional for v1.

Privacy & security notes:
- Do not persist sensitive extracted content in a shared location. The tool is local-first and should document that templates may contain sensitive information.
- Consider adding an opt-out or scrub step for PII in future iterations.

Example (YAML front-matter snippet):

```yaml
---
id: "b3f9c8d2-..."
source_path: "/Users/alice/docs/report.pdf"
source_type: pdf
source_name: report.pdf
extracted_summary: "This document describes..."
tags: ["report","quarterly"]
created_at: "2026-02-20T12:34:56Z"
template_path: "/Users/alice/prompt_templates/report.md"
status: generated
---
```
