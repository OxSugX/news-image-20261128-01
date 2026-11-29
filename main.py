#!/usr/bin/env python3
"""news-image-20261128 entry: copy the image this repository holds to
/output/entry.png. Standard library only; no network, no randomness,
no timestamps, so both runs write the same bytes."""

import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Fail loudly on a partial or corrupted copy instead of handing the
    # gate a bad file: equal size alone could still hide flipped bytes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("entry.png copy is incomplete")
    if _sha256(dst) != _sha256(src):
        raise RuntimeError("entry.png copy failed integrity check")


if __name__ == "__main__":
    main()
