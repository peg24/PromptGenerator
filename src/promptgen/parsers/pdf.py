from pathlib import Path
from . import ParsedDocument
from pdfminer.high_level import extract_text


def parse_pdf_file(path: Path) -> ParsedDocument:
    try:
        text = extract_text(str(path)) or ""
    except Exception:
        text = ""
    summary = text.strip()[:400]
    return ParsedDocument(path=path, text=text, summary=summary, metadata={})
