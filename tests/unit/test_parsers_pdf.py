from pathlib import Path
import types
import sys


def test_pdftotext_fallback_used(monkeypatch):
    # Simulate pdfminer present but returning empty text
    fake_pdfminer = types.SimpleNamespace()
    def fake_extract_text(path):
        return ""
    fake_pdfminer.extract_text = fake_extract_text
    monkeypatch.setitem(sys.modules, 'pdfminer.high_level', fake_pdfminer)

    # Force the internal pdftotext extractor to return something
    import promptgen.parsers.pdf as pdfmod
    monkeypatch.setattr(pdfmod, '_pdftotext_extract', lambda p: 'FALLBACK TEXT')

    fixture = Path('tests/fixtures/sample.pdf')
    parsed = pdfmod.parse_pdf_file(fixture)
    assert parsed.metadata.get('extractor') == 'pdftotext'
    assert 'FALLBACK TEXT' in parsed.text


def test_pdfminer_used_when_available(monkeypatch):
    # Provide a pdfminer that returns meaningful text
    fake_pdfminer = types.SimpleNamespace()
    def fake_extract_text(path):
        return 'PDFMINER TEXT'
    fake_pdfminer.extract_text = fake_extract_text
    monkeypatch.setitem(sys.modules, 'pdfminer.high_level', fake_pdfminer)

    import promptgen.parsers.pdf as pdfmod
    # Ensure pdftotext fallback would return empty
    monkeypatch.setattr(pdfmod, '_pdftotext_extract', lambda p: '')

    fixture = Path('tests/fixtures/sample.pdf')
    parsed = pdfmod.parse_pdf_file(fixture)
    assert parsed.metadata.get('extractor') == 'pdfminer'
    assert 'PDFMINER TEXT' in parsed.text
