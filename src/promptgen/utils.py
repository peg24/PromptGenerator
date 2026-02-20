from dataclasses import dataclass
from pathlib import Path
import os


def safe_filename(name: str) -> str:
    # minimal sanitization
    return name.replace(' ', '_')


DEFAULT_MAX_SIZE = 10 * 1024 * 1024  # 10MB


@dataclass
class Config:
    max_size: int = DEFAULT_MAX_SIZE
    workers: int = 1
    outdir: Path = Path('.')


def load_config(args=None) -> Config:
    """Load configuration from env vars or argparse `args`.

    Environment variables: PROMPTGEN_MAX_SIZE, PROMPTGEN_WORKERS, PROMPTGEN_OUTDIR
    """
    max_size = DEFAULT_MAX_SIZE
    workers = 1
    outdir = Path('.')

    if args is not None:
        try:
            if getattr(args, 'max_size', None) is not None:
                max_size = int(args.max_size)
        except Exception:
            pass
        try:
            if getattr(args, 'workers', None) is not None:
                workers = int(args.workers)
        except Exception:
            pass
        try:
            if getattr(args, 'outdir', None) is not None:
                outdir = Path(args.outdir)
        except Exception:
            pass

    # env overrides
    max_size = int(os.getenv('PROMPTGEN_MAX_SIZE', max_size))
    workers = int(os.getenv('PROMPTGEN_WORKERS', workers))
    outdir = Path(os.getenv('PROMPTGEN_OUTDIR', str(outdir)))

    return Config(max_size=max_size, workers=workers, outdir=outdir)
