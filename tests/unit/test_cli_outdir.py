from pathlib import Path
from promptgen import cli


def test_cli_creates_outdir(tmp_path):
    outdir = tmp_path / 'outdir'
    assert not outdir.exists()
    # Run CLI to process the sample text fixture
    rc = cli.main(['generate', '--input', 'tests/fixtures/sample.txt', '--outdir', str(outdir)])
    assert rc == 0
    assert outdir.exists()
    md = outdir / 'sample.md'
    assert md.exists()
    content = md.read_text(encoding='utf-8')
    assert '# Prompt' in content
