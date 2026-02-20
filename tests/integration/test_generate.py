from pathlib import Path
from promptgen import cli


def test_generate_integration(tmp_path):
    outdir = tmp_path / 'out'
    # run the CLI generate command against the fixtures folder
    rc = cli.main(['generate', '--input', 'tests/fixtures/*', '--outdir', str(outdir), '--recursive'])
    assert rc == 0

    expected = ['sample.txt', 'sample.pdf', 'sample.docx', 'sample.xlsx']
    for name in expected:
        md = outdir / (Path(name).stem + '.md')
        assert md.exists(), f'Missing generated template for {name}'
        content = md.read_text(encoding='utf-8')
        assert '---' in content
        assert '# Prompt' in content
        # basic front-matter presence check
        assert 'source_type' in content
