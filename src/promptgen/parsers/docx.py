from pathlib import Path
from . import ParsedDocument
from docx import Document


def parse_docx_file(path: Path) -> ParsedDocument:
    doc = Document(path)
    paragraphs = [p.text for p in doc.paragraphs if p.text]
    text = "\n".join(paragraphs)
    summary = text.strip()[:400]
    return ParsedDocument(path=path, text=text, summary=summary, metadata={})
