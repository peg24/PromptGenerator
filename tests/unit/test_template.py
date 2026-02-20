from pathlib import Path
import yaml
from promptgen.parsers import ParsedDocument
from promptgen.template import generate_template


def test_generate_template_creates_md(tmp_path):
    src = tmp_path / 'sample.txt'
    src.write_text('hello world')
    parsed = ParsedDocument(path=src, text='hello world', summary='hello world')
    outdir = tmp_path / 'out'
    dest = generate_template(parsed, outdir)
    assert dest.exists()
    content = dest.read_text(encoding='utf-8')
    assert '---' in content
    assert '# Prompt' in content


def test_front_matter_contains_required_keys(tmp_path):
    src = tmp_path / 'sample.txt'
    src.write_text('hello world')
    parsed = ParsedDocument(path=src, text='hello world', summary='hello world', metadata={'extractor': 'pdfminer'})
    outdir = tmp_path / 'out2'
    dest = generate_template(parsed, outdir)
    content = dest.read_text(encoding='utf-8')
    # extract YAML front-matter
    parts = content.split('---')
    assert len(parts) >= 3
    yaml_block = parts[1]
    fm = yaml.safe_load(yaml_block)
    for key in ('id', 'source_path', 'source_type', 'created_at', 'template_path', 'status'):
        assert key in fm
    # extractor should be present from metadata
    assert fm.get('extractor') == 'pdfminer'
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
