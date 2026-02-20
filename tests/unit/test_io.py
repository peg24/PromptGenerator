import tempfile
from pathlib import Path
from promptgen.io import discover_inputs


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
