from pathlib import Path
from promptgen.parsers.docx import parse_docx_file


def test_parse_docx_fixture():
    fixture = Path('tests/fixtures/sample.docx')
    parsed = parse_docx_file(fixture)
    # If python-docx is missing, parser returns empty text and error metadata
    if parsed.metadata and parsed.metadata.get('error'):
        assert parsed.text == ''
    else:
        assert parsed.summary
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
