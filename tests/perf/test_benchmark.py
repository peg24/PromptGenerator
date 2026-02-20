import subprocess
import sys
import shutil
from pathlib import Path


def test_benchmark_script_runs(tmp_path):
    # Ensure script exists
    script = Path('scripts/benchmark.py')
    assert script.exists(), 'benchmark script missing'

    # Try to run the script on the repo root with 1 run (dry smoke test)
    outdir = tmp_path / 'out'
    cmd = [sys.executable, str(script), '--input', 'tests', '--outdir', str(outdir), '--runs', '1']
    proc = subprocess.run(cmd, capture_output=True, text=True)
    assert proc.returncode == 0, f'benchmark failed: {proc.stderr}'
    assert 'Average elapsed' in proc.stdout or 'Run 1' in proc.stdout
