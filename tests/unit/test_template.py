from pathlib import Path
from promptgen.parsers import ParsedDocument
from promptgen.template import generate_template


def test_generate_template(tmp_path):
    parsed = ParsedDocument(path=Path('doc.txt'), text='hello world', summary='hello', metadata={})
    out = generate_template(parsed, tmp_path)
    assert out.exists()
    content = out.read_text(encoding='utf-8')
    assert '---' in content
    assert '# Prompt' in content
