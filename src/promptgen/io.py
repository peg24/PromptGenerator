from pathlib import Path
from typing import List
from typing import Tuple

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".xlsx", ".txt"}


def discover_inputs(paths_or_globs: List[str], recursive: bool = False) -> List[Path]:
    """Expand paths and globs into a list of files to process."""
    files = []
    for p in paths_or_globs:
        path = Path(p)
        # If the input contains glob metacharacters, treat as a glob
        if any(c in p for c in ["*", "?", "["]):
            # treat as glob
            if recursive:
                matches = list(Path('.').glob(p))
            else:
                matches = list(Path('.').glob(p))
            for m in matches:
                if m.is_file() and m.suffix.lower() in SUPPORTED_EXTENSIONS:
                    files.append(m.resolve())
        elif path.exists():
            if path.is_file():
                if path.suffix.lower() in SUPPORTED_EXTENSIONS:
                    files.append(path.resolve())
            elif path.is_dir():
                if recursive:
                    for m in path.rglob('*'):
                        if m.is_file() and m.suffix.lower() in SUPPORTED_EXTENSIONS:
                            files.append(m.resolve())
                else:
                    for m in path.glob('*'):
                        if m.is_file() and m.suffix.lower() in SUPPORTED_EXTENSIONS:
                            files.append(m.resolve())
        else:
            # If the user passed a literal path that does not exist, raise FileNotFoundError
            # (globs that match nothing should be treated as empty matches)
            if not any(sep in p for sep in ['*', '?', '[', '/']):
                raise FileNotFoundError(p)
            matches = list(Path('.').glob(p))
            for m in matches:
                if m.is_file() and m.suffix.lower() in SUPPORTED_EXTENSIONS:
                    files.append(m.resolve())
    # deduplicate while preserving order
    seen = set()
    out = []
    for f in files:
        if f not in seen:
            seen.add(f)
            out.append(f)
    return out


def filter_by_max_size(paths: List[Path], max_size: int) -> Tuple[List[Path], int]:
    """Return (paths_under_limit, skipped_count).

    This helper is useful for tests and callers that need consistent size-filtering.
    """
    out = []
    skipped = 0
    for p in paths:
        try:
            if p.stat().st_size > max_size:
                skipped += 1
            else:
                out.append(p)
        except PermissionError:
            # treat permission issues as skipped
            skipped += 1
    return out, skipped
