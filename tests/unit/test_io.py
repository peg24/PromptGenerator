import tempfile
from pathlib import Path
from promptgen.io import discover_inputs, filter_by_max_size


def test_discover_single_txt(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("hello")
    found = discover_inputs([str(f)])
    assert len(found) == 1
    assert found[0].name == 'a.txt'


def test_discover_folder_recursive(tmp_path):
    d = tmp_path / "folder"
    d.mkdir()
    (d / "a.txt").write_text('x')
    (d / "b.md").write_text('y')
    found = discover_inputs([str(d)], recursive=True)
    assert any(p.name == 'a.txt' for p in found)


def test_filter_by_max_size(tmp_path):
    small = tmp_path / 'small.txt'
    large = tmp_path / 'large.txt'
    small.write_bytes(b'a' * 10)
    large.write_bytes(b'a' * 1024 * 1024 * 2)  # 2MB

    paths = discover_inputs([str(tmp_path)], recursive=True)
    ok, skipped = filter_by_max_size(paths, max_size=1024 * 1024)  # 1MB limit
    assert any(p.name == 'small.txt' for p in ok)
    assert skipped >= 1

