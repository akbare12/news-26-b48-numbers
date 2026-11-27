#!/usr/bin/env python3
"""news-26-b48-numbers — stdlib-only entry point for make.fun.

Copies the pre-rendered ``entry.png`` (built at build time by ``gen.py``,
which uses PIL) into the grader output directory. This file imports only
the Python standard library, so it runs in the grader's stdlib-only
environment where PIL and numpy are not installed.

Output path:
    os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")

The copy is verified byte-for-byte (size + SHA-256) before reporting
success. This module never runs ``gen.py`` and never writes anywhere
except the output directory. Exit code is 0 on success; any failure
exits non-zero with a plain message on stderr via ``SystemExit``.
"""

import hashlib
import os
import shutil
import sys

SRC_NAME = "entry.png"
DEFAULT_OUT = "out"


def _here():
    """Directory holding this file (and the committed entry.png)."""
    return os.path.dirname(os.path.abspath(__file__))


def _out_dir():
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUT)


def _sha256(path):
    """SHA-256 hex digest of a file, streamed in 64 KiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _find_source():
    """Locate the committed entry.png next to this file."""
    src = os.path.join(_here(), SRC_NAME)
    if not os.path.isfile(src):
        raise SystemExit("missing source image: " + src)
    return src


def _copy_entry(src):
    """Copy entry.png into the output directory; return the dest path.

    The destination directory is created if needed; an existing
    entry.png there is replaced by the fresh verified copy.
    """
    dst_dir = _out_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, SRC_NAME)
    shutil.copyfile(src, dst)
    return dst


def _verify_copy(src, dst):
    """Byte-for-byte check: size and SHA-256 must match the source."""
    if not os.path.isfile(dst):
        raise SystemExit("copy failed, no output file: " + dst)
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        raise SystemExit(
            "size mismatch: source %d bytes, output %d bytes"
            % (src_size, dst_size)
        )
    src_hash = _sha256(src)
    dst_hash = _sha256(dst)
    if src_hash != dst_hash:
        raise SystemExit("sha256 mismatch after copy")
    return src_size, src_hash


def _report(dst, size, digest):
    """Print the verified output location, size and hash."""
    print("entry:", dst)
    print("size:", size, "bytes")
    print("sha256:", digest)
    print("OK")


def main(argv=None):
    """Copy entry.png to the output directory and verify the copy."""
    _ = argv
    src = _find_source()
    dst = _copy_entry(src)
    size, digest = _verify_copy(src, dst)
    _report(dst, size, digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
