from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class ParsedDocument:
    path: Path
    text: str
    summary: str
    metadata: Optional[dict] = None


def parse_file(path: Path) -> ParsedDocument:
    """Dispatch to the appropriate parser based on file suffix."""
    suffix = path.suffix.lower()
    if suffix == '.txt':
        from .text import parse_text_file
        return parse_text_file(path)
    if suffix == '.docx':
        from .docx import parse_docx_file
        return parse_docx_file(path)
    if suffix == '.xlsx':
        from .excel import parse_xlsx_file
        return parse_xlsx_file(path)
    if suffix == '.pdf':
        from .pdf import parse_pdf_file
        return parse_pdf_file(path)
    # Unknown types
    return ParsedDocument(path=path, text=f"[Unsupported parser for {suffix}]", summary="", metadata={})
