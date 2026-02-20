from pathlib import Path
from . import ParsedDocument


def parse_docx_file(path: Path) -> ParsedDocument:
    try:
        from docx import Document
    except Exception:
        # dependency missing; return a minimal parsed document
        return ParsedDocument(path=path, text="", summary="", metadata={"error": "python-docx not installed"})

    doc = Document(path)
    paragraphs = [p.text for p in doc.paragraphs if p.text]
    text = "\n".join(paragraphs)
    summary = text.strip()[:400]
    return ParsedDocument(path=path, text=text, summary=summary, metadata={})
