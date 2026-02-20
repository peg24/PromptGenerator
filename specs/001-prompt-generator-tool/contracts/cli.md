# CLI Contract: Prompt Generator Tool

Command: `promptgen generate`

Purpose: Generate markdown prompt templates from local files, folders, or glob patterns.

Usage:

```text
promptgen generate --input <path|glob> [--input <path|glob> ...] \
  --outdir <directory> [--recursive] [--dry-run] [--max-size <bytes>] [--workers <n>]
```

Options:
- `--input` (required, repeatable): Path to a file, folder, or glob pattern. Multiple `--input` flags allowed.
- `--outdir` (required): Output directory where `.md` templates will be written. Directory is created if missing.
- `--recursive` (flag): When a folder is supplied, scan recursively. When used with globs, `**` semantics are accepted.
- `--dry-run` (flag): Show which files would be processed and report actions without writing output.
- `--max-size` (optional): Maximum allowed file size in bytes (default: configured default, e.g., 10_485_760 for 10MB).
- `--workers` (optional): Number of worker threads/processes for parallel parsing (default: 1).
- `--pattern` (optional): Deprecated alias for `--input`.
- `--verbose` / `-v` (flag): Increase logging verbosity.
- `--quiet` / `-q` (flag): Minimal output; exits with code only.

Exit codes:
- `0` — Success. All requested files processed (some may be `skipped` but overall run completed).
- `1` — Partial failure (some files failed to process). Useful when used with CI or scripts.
- `2` — Usage error (invalid arguments, missing required flags).
- `3` — Fatal error (unexpected exception preventing processing).

Behavior & errors:
- When a glob or folder matches no files, return exit code `0` but print a warning (unless `--dry-run` then also `0`).
- For files exceeding `--max-size`, skip and log a warning; continue with other files.
- For unsupported file types, skip with a warning.
- `--dry-run` should report exact output paths that *would* be created.

Examples:

Generate from a single PDF:

```text
promptgen generate --input "/path/to/doc.pdf" --outdir ./templates
```

Generate from a folder recursively and dry-run:

```text
promptgen generate --input "/path/to/folder" --outdir ./templates --recursive --dry-run
```

Generate using globs (multiple patterns):

```text
promptgen generate --input "reports/**/*.pdf" --input "notes/*.docx" --outdir ./templates
```

Logging & output:
- Standard output: human-readable progress messages unless `--quiet`.
- On completion, print a short summary: total files discovered, generated, skipped, errors.
- Error messages must be actionable (e.g., "Skipped: exceeds max size (12.3MB)" or "Skipped: unsupported file type .exe").

API contract (library functions):
- `discover_inputs(paths_or_globs: List[str], recursive: bool) -> List[Path]` — expands inputs to a unique list of files to process.
- `parse_file(path: Path) -> ParsedDocument` — returns an object with `text`, `summary`, `metadata`.
- `generate_template(parsed: ParsedDocument, output_dir: Path) -> Path` — writes `.md` file and returns its path.

Security & permissions:
- Respect filesystem permissions; on permission denied, log and skip.
- Do not attempt to modify source files.
