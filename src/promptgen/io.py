from pathlib import Path
from typing import List

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".xlsx", ".txt"}


def discover_inputs(paths_or_globs: List[str], recursive: bool = False) -> List[Path]:
    """Expand paths and globs into a list of files to process."""
    files = []
    for p in paths_or_globs:
        path = Path(p)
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
            # treat as literal glob if contains path separators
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
