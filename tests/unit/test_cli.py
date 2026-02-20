from pathlib import Path
from promptgen import cli


def test_missing_input_path(tmp_path):
    out = tmp_path / 'out'
    rc = cli.main(['generate', '--input', 'nonexistent_file.txt', '--outdir', str(out)])
    assert rc == 2
