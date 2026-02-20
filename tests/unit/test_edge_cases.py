from pathlib import Path
from promptgen import cli


def test_empty_file_generates_minimal_template(tmp_path):
    f = tmp_path / 'empty.txt'
    f.write_text('')
    out = tmp_path / 'out'
    rc = cli.main(['generate', '--input', str(f), '--outdir', str(out)])
    assert rc == 0
    # check that output exists
    md = out / (f.stem + '.md')
    assert md.exists()
    text = md.read_text(encoding='utf-8')
    assert '---' in text
