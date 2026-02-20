#!/usr/bin/env python3
"""Generate sample fixtures for benchmark and tests.

Creates `tests/fixtures/` with sample .txt, .docx, and .xlsx files.
"""
from pathlib import Path
import sys

try:
    from docx import Document
    from openpyxl import Workbook
except Exception:
    Document = None
    Workbook = None
import base64



def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)


def make_txt(p: Path):
    p.write_text("""Sample document

This is a short sample text file for benchmarking the prompt generator.
It contains a few sentences to allow summary extraction and prompt generation.
""")


def make_docx(p: Path):
    if Document is None:
        print('python-docx not installed; skipping DOCX fixture')
        return
    doc = Document()
    doc.add_heading('Sample DOCX', level=1)
    doc.add_paragraph('This is a sample DOCX file generated for fixtures.')
    doc.add_paragraph('It contains a few paragraphs and a heading.')
    doc.save(p)


def make_xlsx(p: Path):
    if Workbook is None:
        print('openpyxl not installed; skipping XLSX fixture')
        return
    wb = Workbook()
    ws = wb.active
    ws.title = 'Sheet1'
    ws.append(['col1', 'col2', 'col3'])
    for i in range(1, 6):
        ws.append([f'a{i}', f'b{i}', i])
    wb.save(p)


def make_pdf(p: Path):
    # Try reportlab if available, else write a minimal embedded PDF via base64
    try:
        from reportlab.pdfgen import canvas
    except Exception:
        canvas = None

    if canvas:
        c = canvas.Canvas(str(p))
        c.setFont('Helvetica', 12)
        c.drawString(72, 720, 'Sample PDF')
        c.drawString(72, 700, 'This is a generated PDF fixture for promptgen tests.')
        c.showPage()
        c.save()
        return

    # Minimal PDF bytes (base64 embedded) — simple single-page PDF
    pdf_b64 = (
        'JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PCAvVHlwZSAvQ2F0YWxvZyAvUGFnZXMgMiAwIFIgPj4K'
        'ZW5kb2JqCjIgMCBvYmoKPDwgL1R5cGUgL1BhZ2VzIC9Db3VudCAxIC9LaWRzIFsgMyAwIFIgXSAv'
        'TWVkaWFCb3ggWzAgMCA2MTIgNzkyXSA+PgplbmRvYmoKMyAwIG9iago8PCAvVHlwZSAvUGFnZSAv'
        'UGFyZW50IDIgMCBSIC9SZXNvdXJjZXMgPDwgL0ZvbnQgPDwgL0YxIDQgMCBSID4+ID4+IC9Db250'
        'ZW50cyA0IDAgUiAvTWV0YWRhdGEgNSAwIFIgPj4KZW5kb2JqCjQgMCBvYmoKPDwgL0xlbmd0aCAx'
        'MCA+PgpzdHJlYW0KSGVsbG8gV29ybGQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgNgoyMDAwMDAw'
        'MDAwIDY1NTM1IGYgCjAwMDAwMDAxMTUgMDAwMDAgbiAKMDAwMDAwMDA3OSAwMDAwMCBuIAowMDAw'
        'MDAwMTQxIDAwMDAwIG4gCjAwMDAwMDAyMDQgMDAwMDAgbiAKMDAwMDAwMDI2MSAwMDAwMCBuIAp0'
        'cmFpbGVyCjw8IC9Sb290IDEgMCBSIC9TaXplIDYgPj4Kc3RhcnR4cmVmCjI3NgolJUVPRgo='
    )
    data = base64.b64decode(pdf_b64)
    p.write_bytes(data)


def main():
    out = Path('tests/fixtures')
    ensure_dir(out)
    make_txt(out / 'sample.txt')
    make_docx(out / 'sample.docx')
    make_xlsx(out / 'sample.xlsx')
    make_pdf(out / 'sample.pdf')
    print('fixtures generated in', out)


if __name__ == '__main__':
    main()
