#!/usr/bin/env python3
import argparse
import logging
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

from .io import discover_inputs, SUPPORTED_EXTENSIONS
from .parsers import parse_file
from .template import generate_template
from .index import list_templates, write_index


from .utils import load_config


def setup_logging(verbose: int, quiet: bool):
    level = logging.WARNING
    if quiet:
        level = logging.ERROR
    elif verbose >= 2:
        level = logging.DEBUG
    elif verbose == 1:
        level = logging.INFO
    logging.basicConfig(level=level, format='%(levelname)s: %(message)s')


def process_file(path: Path, outdir: Path):
    parsed = parse_file(path)
    dest = generate_template(parsed, outdir)
    return dest


def main(argv=None):
    parser = argparse.ArgumentParser(prog='promptgen')
    sub = parser.add_subparsers(dest='cmd')
    gen = sub.add_parser('generate')
    gen.add_argument('--input', '-i', required=True, action='append', help='Path, folder, or glob pattern')
    gen.add_argument('--outdir', '-o', required=True, help='Output directory')
    gen.add_argument('--recursive', '-r', action='store_true')
    gen.add_argument('--dry-run', action='store_true')
    gen.add_argument('--max-size', type=int, default=None, help='Maximum file size in bytes')
    gen.add_argument('--workers', type=int, default=1, help='Number of worker threads for parsing')
    gen.add_argument('-v', '--verbose', action='count', default=0, help='Increase verbosity (use -vv for debug)')
    gen.add_argument('-q', '--quiet', action='store_true', help='Minimal output')
    lst = sub.add_parser('list')
    lst.add_argument('--outdir', '-o', default='.', help='Output directory to scan for templates')
    lst.add_argument('--write-index', action='store_true', help='Write templates_index.json into outdir')
    lst.add_argument('-v', '--verbose', action='count', default=0, help='Increase verbosity (use -vv for debug)')
    lst.add_argument('-q', '--quiet', action='store_true', help='Minimal output')
    args = parser.parse_args(argv)

    if args.cmd is None:
        parser.print_help()
        return 2

    if args.cmd == 'list':
        # list templates in an output directory
        listp = args
        outdir = getattr(listp, 'outdir', '.')
        items = list_templates(outdir)
        if not items:
            print('No templates found in', outdir)
            return 0
        for m in items:
            src = m.get('source_path') or m.get('__path')
            title = m.get('title') or m.get('id') or Path(m.get('__path', '')).name
            print(f"{title} — {src}")
        if getattr(listp, 'write_index', False):
            idx = write_index(outdir)
            print('Wrote index:', idx)
        return 0

    setup_logging(args.verbose, args.quiet)

    inputs = args.input
    cfg = load_config(args)
    outdir = cfg.outdir
    # If the user supplied an explicit file path that exists but has an unsupported
    # extension, treat that as a usage error per the CLI contract.
    for raw in inputs:
        p = Path(raw)
        if p.exists() and p.is_file():
            if p.suffix.lower() not in SUPPORTED_EXTENSIONS:
                print(f'ERROR: unsupported file type: {p}')
                return 4

    try:
        files = discover_inputs(inputs, recursive=args.recursive)
    except FileNotFoundError as e:
        print(f'ERROR: path not found: {e}')
        return 2
    except PermissionError as e:
        print(f'ERROR: permission denied: {e}')
        return 3
    except Exception as e:
        logging.error('Failed to discover inputs: %s', e)
        return 1

    total = len(files)
    logging.info('Discovered %d files', total)

    if total == 0:
        logging.warning('No files matched the provided inputs.')
        return 0

    # Filter by max size
    errors = 0
    to_process = []
    skipped = 0
    oversize_count = 0
    for p in files:
        try:
            if p.stat().st_size > cfg.max_size:
                print(f'ERROR: file too large (> {cfg.max_size} bytes): {p}')
                oversize_count += 1
                skipped += 1
            else:
                to_process.append(p)
        except PermissionError as e:
            print(f'ERROR: permission denied: {p}')
            errors += 1
        except Exception as e:
            logging.error('Error accessing %s: %s', p, e)
            skipped += 1

    if args.dry_run:
        for p in to_process:
            dest = Path(outdir) / (p.stem + '.md')
            print(f'Would write: {dest}')
        print(f'Dry-run: {len(to_process)} files would be processed, {skipped} skipped')
        # If dry-run encountered oversize files, return special code
        if oversize_count > 0:
            return 5
        return 0

    outdir_path = Path(outdir)
    try:
        outdir_path.mkdir(parents=True, exist_ok=True)
    except PermissionError as e:
        print(f'ERROR: permission denied: {outdir_path}')
        return 3

    errors = 0
    generated = 0
    perm_errors = 0

    if cfg.workers and cfg.workers > 1:
        with ThreadPoolExecutor(max_workers=cfg.workers) as ex:
            futures = {ex.submit(process_file, p, outdir_path): p for p in to_process}
            for fut in as_completed(futures):
                p = futures[fut]
                try:
                    dest = fut.result()
                    logging.info('Wrote: %s', dest)
                    generated += 1
                except Exception as e:
                    if isinstance(e, PermissionError):
                        print(f'ERROR: permission denied: {p}')
                        perm_errors += 1
                    else:
                        logging.error('Failed processing %s: %s', p, e)
                        errors += 1
    else:
        for p in to_process:
            try:
                dest = process_file(p, outdir_path)
                logging.info('Wrote: %s', dest)
                generated += 1
            except Exception as e:
                if isinstance(e, PermissionError):
                    print(f'ERROR: permission denied: {p}')
                    perm_errors += 1
                else:
                    logging.error('Failed processing %s: %s', p, e)
                    errors += 1

    print(f'Summary: discovered={total}, processed={len(to_process)}, generated={generated}, skipped={skipped}, errors={errors}')

    if perm_errors > 0:
        return 3
    if errors > 0:
        return 1
    if oversize_count > 0:
        return 5
    return 0


if __name__ == '__main__':
    sys.exit(main())
