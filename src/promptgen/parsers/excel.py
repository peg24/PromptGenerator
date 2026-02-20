from pathlib import Path
from . import ParsedDocument


def parse_xlsx_file(path: Path) -> ParsedDocument:
    try:
        from openpyxl import load_workbook
    except Exception:
        return ParsedDocument(path=path, text="", summary="", metadata={"error": "openpyxl not installed"})

    wb = load_workbook(filename=path, read_only=True, data_only=True)
    parts = []
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        parts.append(f"Sheet: {sheet}")
        for row in ws.iter_rows(values_only=True):
            row_vals = [str(c) for c in row if c is not None]
            if row_vals:
                parts.append("\t" + " | ".join(row_vals))
    text = "\n".join(parts)
    summary = text.strip()[:400]
    return ParsedDocument(path=path, text=text, summary=summary, metadata={})
