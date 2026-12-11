#!/usr/bin/env python3
"""Write the entry image for 'One Image: The Fridge at 3 A.M.'.

The artwork: the fridge's secret 3 a.m. bowling league — a furious
meatball hurtling down the shelf at a row of screaming eggs, the
nearest already cracked and toppling, while broccoli and carrot
cheer under the warm fridge bulb. No text; the joke reads at
thumbnail size.

Copies the repo-held entry.png (beside this script) into the output
directory (MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output) and
verifies the copy byte-for-byte via sha256, exiting nonzero on any
mismatch. Python 3.13, stdlib only, deterministic.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    if sha256_of(source) != sha256_of(destination):
        print("sha256 mismatch between source and copy", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
