from pathlib import Path
from promptgen import cli


def test_cli_dry_run_does_not_write(tmp_path):
    outdir = tmp_path / 'out'
    if outdir.exists():
        for p in outdir.iterdir():
            p.unlink()
    rc = cli.main(['generate', '--input', 'tests/fixtures/sample.txt', '--outdir', str(outdir), '--dry-run'])
    assert rc == 0
    # outdir should not be created in dry-run mode
    assert not outdir.exists()
