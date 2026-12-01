#!/usr/bin/env python3
"""MISO BUTTER RAMEN - one pack instant noodles, seriously upgraded.

Reads recipe.txt shipped beside this file and writes it verbatim to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only and
deterministic: the same input bytes give the same output bytes, every run.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    data = (here / "recipe.txt").read_bytes()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
