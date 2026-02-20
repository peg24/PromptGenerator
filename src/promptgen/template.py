import yaml
from datetime import datetime
from pathlib import Path
from .parsers import ParsedDocument


def generate_template(parsed: ParsedDocument, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    dest = output_dir / (parsed.path.stem + '.md')
    front = {
        'id': parsed.path.stem,
        'source_path': str(parsed.path),
        'source_type': parsed.path.suffix.lstrip('.'),
        'extracted_summary': parsed.summary,
        'tags': [],
        'created_at': datetime.utcnow().isoformat() + 'Z',
        'template_path': str(dest),
        'status': 'generated'
    }
    with dest.open('w', encoding='utf-8') as f:
        f.write('---\n')
        yaml.safe_dump(front, f)
        f.write('---\n\n')
        f.write('# Prompt\n\n')
        f.write('Context:\n\n')
        f.write(parsed.summary + '\n\n')
        f.write('Instructions:\n\n')
        f.write('Provide a concise answer based on the context above.\n')
    return dest
