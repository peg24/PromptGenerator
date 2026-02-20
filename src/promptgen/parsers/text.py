from pathlib import Path
from . import ParsedDocument


def parse_text_file(path: Path) -> ParsedDocument:
    try:
        text = path.read_text(encoding='utf-8')
    except Exception:
        # fallback to latin-1
        text = path.read_text(encoding='latin-1')
    summary = text.strip()[:400]
    return ParsedDocument(path=path, text=text, summary=summary, metadata={})
