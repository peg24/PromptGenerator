from pathlib import Path
from docx import Document
from promptgen.parsers import parse_file


def test_parse_docx(tmp_path):
    p = tmp_path / "test.docx"
    doc = Document()
    doc.add_paragraph('Hello World')
    doc.add_paragraph('Second paragraph')
    doc.save(p)
    parsed = parse_file(p)
    assert 'Hello World' in parsed.text
    assert parsed.summary.startswith('Hello')
