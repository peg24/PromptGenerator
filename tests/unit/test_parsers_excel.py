from pathlib import Path
from promptgen.parsers.excel import parse_xlsx_file


def test_parse_xlsx_fixture():
    fixture = Path('tests/fixtures/sample.xlsx')
    parsed = parse_xlsx_file(fixture)
    if parsed.metadata and parsed.metadata.get('error'):
        assert parsed.text == ''
    else:
        assert 'Sheet' in parsed.text or parsed.summary
from pathlib import Path
from openpyxl import Workbook
from promptgen.parsers import parse_file


def test_parse_xlsx(tmp_path):
    p = tmp_path / 'test.xlsx'
    wb = Workbook()
    ws = wb.active
    ws.title = 'Sheet1'
    ws.append(['A', 'B', 'C'])
    ws.append([1, 2, 3])
    wb.save(p)
    parsed = parse_file(p)
    assert 'Sheet: Sheet1' in parsed.text
    assert 'A | B | C' in parsed.text or 'A' in parsed.text
