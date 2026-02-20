from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any
from .parsers import ParsedDocument


SUPPORTED_TYPES = {"pdf", "docx", "xlsx", "txt"}


def validate_front_matter(front: Dict[str, Any]) -> None:
    """Validate the minimal front-matter schema for generated templates.

    Raises ValueError on invalid schema.
    """
    required = [
        'id',
        'source_path',
        'source_type',
        'source_name',
        'extracted_summary',
        'created_at',
        'template_path',
        'status',
    ]
    for k in required:
        if k not in front:
            raise ValueError(f"Missing required front-matter key: {k}")

    if not isinstance(front['id'], str) or not front['id']:
        raise ValueError('`id` must be a non-empty string')

    if not isinstance(front['source_path'], str) or not front['source_path']:
        raise ValueError('`source_path` must be a non-empty string')

    if front.get('source_type') not in SUPPORTED_TYPES:
        raise ValueError(f"`source_type` must be one of {sorted(SUPPORTED_TYPES)}")

    if not isinstance(front.get('created_at'), str):
        raise ValueError('`created_at` must be an ISO-8601 string')

    if front.get('status') not in {'generated', 'skipped', 'error'}:
        raise ValueError("`status` must be one of: generated, skipped, error")



def generate_template(parsed: ParsedDocument, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    dest = output_dir / (parsed.path.stem + '.md')
    front = {
        'id': parsed.path.stem,
        'source_path': str(parsed.path),
        'source_type': parsed.path.suffix.lstrip('.'),
        'extracted_summary': parsed.summary,
        'source_name': parsed.path.name,
        'tags': [],
        'created_at': datetime.now(timezone.utc).isoformat(),
        'template_path': str(dest),
        'status': 'generated'
    }
    # include extractor metadata when available (e.g., 'pdfminer' or 'pdftotext')
    if parsed.metadata and isinstance(parsed.metadata, dict):
        extractor = parsed.metadata.get('extractor')
        if extractor:
            front['extractor'] = extractor
    # Validate schema; raise if developer mistakes occur
    try:
        validate_front_matter(front)
    except Exception:
        # If validation fails, raise a clear error to the caller
        raise
    # import yaml lazily so CLI help and other lightweight commands don't require it
    try:
        import yaml
    except Exception:
        yaml = None

    with dest.open('w', encoding='utf-8') as f:
        f.write('---\n')
        if yaml is not None:
            yaml.safe_dump(front, f)
        else:
            # fallback to a simple YAML-ish header
            for k, v in front.items():
                f.write(f"{k}: {v}\n")
        f.write('---\n\n')
        f.write('# Prompt\n\n')
        f.write('Context:\n\n')
        f.write(parsed.summary + '\n\n')
        f.write('Instructions:\n\n')
        f.write('Provide a concise answer based on the context above.\n')
    return dest
