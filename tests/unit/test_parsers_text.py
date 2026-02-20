from pathlib import Path
from promptgen.parsers.text import parse_text_file


def test_parse_text_file_fixture(tmp_path):
    fixture = Path('tests/fixtures/sample.txt')
    parsed = parse_text_file(fixture)
    assert 'Sample document' in parsed.text
    assert parsed.summary
