from pathlib import Path
import json
from typing import List, Dict


def list_templates(outdir: str) -> List[Dict]:
    p = Path(outdir)
    if not p.exists():
        return []
    items = []
    for f in sorted(p.glob('*.md')):
        try:
            text = f.read_text(encoding='utf-8')
        except Exception:
            continue
        # Extract simple YAML front-matter (between --- markers)
        if text.startswith('---'):
            parts = text.split('---', 2)
            if len(parts) >= 3:
                meta_block = parts[1]
                meta = {}
                for line in meta_block.splitlines():
                    if ':' in line:
                        k, v = line.split(':', 1)
                        meta[k.strip()] = v.strip().strip('"').strip("'")
                meta['__path'] = str(f)
                items.append(meta)
        else:
            items.append({'__path': str(f)})
    return items


def write_index(outdir: str, dest_name: str = 'templates_index.json') -> Path:
    p = Path(outdir)
    p.mkdir(parents=True, exist_ok=True)
    items = list_templates(outdir)
    out = p / dest_name
    out.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding='utf-8')
    return out
