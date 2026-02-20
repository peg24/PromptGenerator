#!/usr/bin/env python3
import argparse
from pathlib import Path
from .io import discover_inputs
from .parsers import parse_file
from .template import generate_template


def main(argv=None):
    parser = argparse.ArgumentParser(prog='promptgen')
    sub = parser.add_subparsers(dest='cmd')
    gen = sub.add_parser('generate')
    gen.add_argument('--input', '-i', required=True, action='append', help='Path, folder, or glob pattern')
    gen.add_argument('--outdir', '-o', required=True, help='Output directory')
    gen.add_argument('--recursive', '-r', action='store_true')
    gen.add_argument('--dry-run', action='store_true')
    args = parser.parse_args(argv)
    if args.cmd == 'generate':
        inputs = args.input
        outdir = Path(args.outdir)
        files = discover_inputs(inputs, recursive=args.recursive)
        print(f'Discovered {len(files)} files')
        for p in files:
            parsed = parse_file(p)
            dest = outdir / (p.stem + '.md')
            print(f'Would write: {dest}') if args.dry_run else print(f'Writing: {dest}')
            if not args.dry_run:
                generate_template(parsed, outdir)


if __name__ == '__main__':
    main()
