import os
from pathlib import Path
from promptgen import cli


def test_unsupported_file_type(tmp_path):
    f = tmp_path / 'bad.exe'
    f.write_text('binary')
    out = tmp_path / 'out'
    rc = cli.main(['generate', '--input', str(f), '--outdir', str(out)])
    assert rc == 4


def test_permission_denied(tmp_path):
    f = tmp_path / 'secret.txt'
    f.write_text('secret')
    # remove read permissions
    f.chmod(0o000)
    out = tmp_path / 'out'
    try:
        rc = cli.main(['generate', '--input', str(f), '--outdir', str(out)])
        assert rc == 3
    finally:
        # restore so cleanup works on CI
        f.chmod(0o644)


def test_oversize_file_causes_exit_5(tmp_path):
    f = tmp_path / 'big.txt'
    # create a file slightly larger than default max size (10MB)
    size = 10 * 1024 * 1024 + 1
    with open(f, 'wb') as fh:
        fh.write(b'a' * 1024 * 1024)  # write 1MB first to be efficient
        # extend to target size
        fh.truncate(size)
    out = tmp_path / 'out'
    rc = cli.main(['generate', '--input', str(f), '--outdir', str(out)])
    assert rc == 5
