#!/usr/bin/env python3
"""Copy the pre-rendered front page to the grader output directory.

Stdlib only (os, shutil, hashlib): the grader runs with the standard
library alone, so PIL or any other third-party import here would fail
the run. The image itself is rendered at build time by gen.py (PIL)
and committed to this repo as entry.png; this program only copies it.

Output path: $MAKEFUN_OUTPUT_DIR/entry.png (default "out/entry.png").
The copy is a plain shutil.copyfile straight to the destination file,
which keeps the usual 0644 mode so the scorer (another user) can read
it. Never chmod the output folder, never use a temp file + rename.
"""
import hashlib
import os
import shutil

SRC_NAME = "entry.png"
DST_NAME = "entry.png"


def output_dir():
    """Directory the grader wants the image in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def destination():
    """Full destination path for the entry image."""
    return os.path.join(output_dir(), DST_NAME)


def source():
    """entry.png sitting next to this program in the repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SRC_NAME)


def sha256_of(path):
    """Hex digest of a file, read in blocks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def copy_entry(src, dst):
    """Copy src to dst and make dst world-readable (0644)."""
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return dst


def verify_png(path):
    """Check the file is a whole PNG within the bounty limits."""
    with open(path, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG file: %s" % path)
    size = os.path.getsize(path)
    if size > 1048576:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % size)
    return size


def main():
    src = source()
    dst = destination()
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    verify_png(src)
    copy_entry(src, dst)
    size = os.path.getsize(dst)
    digest = sha256_of(dst)
    print("entry.png: %d bytes sha256=%s -> %s" % (size, digest, dst))
    if size > 1048576:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % size)
    if sha256_of(src) != digest:
        raise SystemExit("copy mismatch: destination differs from source")
    # Final guard: the delivered file must still be a valid PNG.
    verify_png(dst)


if __name__ == "__main__":
    main()
