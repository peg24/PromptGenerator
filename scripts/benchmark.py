#!/usr/bin/env python3
"""Simple benchmark runner for promptgen generation pipeline.

Usage: python scripts/benchmark.py --input tests/fixtures/ --runs 3
"""
import argparse
import time
from pathlib import Path
import sys

sys.path.insert(0, "src")
from promptgen.io import discover_inputs
from promptgen.parsers import parse_file
try:
    from promptgen.template import generate_template
except Exception:
    generate_template = None


def run_once(paths, outdir, max_size):
    files = discover_inputs(paths, recursive=True)
    start = time.perf_counter()
    processed = 0
    for p in files:
        parsed = parse_file(p)
        if not parsed or (max_size and p.stat().st_size > max_size):
            continue
        if generate_template:
            try:
                generate_template(parsed, outdir, dry_run=True)
            except Exception:
                # if template generation fails, continue — we're benchmarking parse+pipeline
                pass
        processed += 1
    elapsed = time.perf_counter() - start
    return processed, elapsed


def main():
    ap = argparse.ArgumentParser(description="Benchmark promptgen generation pipeline")
    ap.add_argument("--input", required=True, help="input file/folder or glob")
    ap.add_argument("--outdir", default="tests/perf_out", help="output directory for templates")
    ap.add_argument("--runs", type=int, default=3, help="number of runs to average")
    ap.add_argument("--max-size", type=int, default=0, help="max file size in bytes (0=disabled)")
    args = ap.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    times = []
    counts = []
    for i in range(args.runs):
        processed, elapsed = run_once([args.input], outdir, args.max_size)
        print(f"Run {i+1}: processed={processed} elapsed={elapsed:.3f}s")
        times.append(elapsed)
        counts.append(processed)

    if times:
        avg = sum(times) / len(times)
        print(f"Average elapsed: {avg:.3f}s over {len(times)} runs")
    else:
        print("No runs recorded")


if __name__ == "__main__":
    main()
