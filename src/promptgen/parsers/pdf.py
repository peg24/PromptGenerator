from pathlib import Path
from . import ParsedDocument
import shutil
import subprocess
import logging

logger = logging.getLogger(__name__)


def _pdftotext_extract(path: Path) -> str:
    """Attempt extraction using the external `pdftotext` binary (poppler).
    Returns extracted text or empty string on failure.
    """
    bin_path = shutil.which("pdftotext")
    if not bin_path:
        return ""
    try:
        result = subprocess.run([bin_path, "-layout", str(path), "-"], capture_output=True, text=True, check=False)
        if result.returncode == 0:
            return result.stdout or ""
        logger.debug("pdftotext returned non-zero exit: %s", result.returncode)
    except Exception as exc:
        logger.debug("pdftotext extraction failed: %s", exc)
    return ""


def parse_pdf_file(path: Path) -> ParsedDocument:
    metadata = {"extractor": None}
    text = ""

    try:
        # import pdf extraction lazily
        from pdfminer.high_level import extract_text

        try:
            text = extract_text(str(path)) or ""
            metadata["extractor"] = "pdfminer"
        except Exception as exc:
            logger.debug("pdfminer extraction error for %s: %s", path, exc)
            text = ""
    except Exception:
        # pdfminer not installed; leave text empty and try pdftotext fallback
        text = ""

    # If we have no useful text, try external pdftotext (poppler)
    if not text or len(text.strip()) < 50:
        fallback_text = _pdftotext_extract(path)
        if fallback_text:
            text = fallback_text
            metadata["extractor"] = "pdftotext"

    summary = text.strip()[:400]
    return ParsedDocument(path=path, text=text, summary=summary, metadata=metadata)
