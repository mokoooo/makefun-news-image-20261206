#!/usr/bin/env python3
"""Deliver entry.png for the make.fun news-image entry
u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.

The finished front page is committed beside this script as entry.png.
This program copies its exact bytes to entry.png in the output directory
($MAKEFUN_OUTPUT_DIR, or /output by default). Before writing it checks
that the committed file really is a PNG and within the 1 MiB cap. The
copy is written to a staging file in the same directory and renamed into
place, so a partial output can never be graded; the output is set
world-readable and read back to confirm it matches the committed image
byte for byte. Before copying, the whole PNG chunk structure is
validated (IHDR first with 1024x1024 dimensions, every chunk's CRC-32,
IEND present and last with no trailing bytes), so a truncated or
corrupted image fails here instead of being delivered. Standard library
only; no network, no randomness, no clock, so repeated runs produce
identical output.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
ENTRY_NAME = "entry.png"


EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


class EntryError(Exception):
    """A named failure delivering the entry image."""


def fail(message):
    raise EntryError(message)


def validate_png(data):
    """Validate the whole PNG chunk structure before the copy.

    The signature check alone cannot catch a truncated file or a
    corrupted chunk, so every chunk is walked and checked:

    * the IHDR chunk is present and first, with width/height exactly
      1024x1024 (the competition's required front-page size);
    * every chunk's CRC-32 matches its type + data;
    * an IEND chunk is present and last, with no trailing bytes after it.

    Raises EntryError on the first problem found.
    """
    offset = len(PNG_SIGNATURE)
    first = True
    seen_iend = False

    while offset < len(data):
        if offset + 8 > len(data):
            fail("truncated PNG: incomplete chunk header")
        length, chunk_type = struct.unpack_from(">I4s", data, offset)
        if length > len(data) - offset - 12:
            fail(f"truncated PNG: {chunk_type.decode('latin-1')} chunk "
                 f"declares {length} bytes but the file ends first")
        body_start = offset + 8
        body_end = body_start + length
        crc_stored = struct.unpack_from(">I", data, body_end)[0]
        crc_actual = zlib.crc32(data[offset + 4:body_end]) & 0xFFFFFFFF
        if crc_actual != crc_stored:
            fail(f"PNG CRC mismatch in {chunk_type.decode('latin-1')} chunk")
        if first:
            if chunk_type != b"IHDR":
                fail("PNG does not start with an IHDR chunk")
            if length != 13:
                fail(f"IHDR chunk has {length} bytes, expected 13")
            width, height = struct.unpack_from(">II", data, body_start)
            if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
                fail(f"PNG dimensions {width}x{height}, "
                     f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")
            first = False
        if chunk_type == b"IEND":
            seen_iend = True
            if body_end + 4 != len(data):
                fail("trailing bytes after PNG IEND chunk")
            break
        offset = body_end + 4

    if not seen_iend:
        fail("truncated PNG: missing IEND chunk")



def main():
    here = Path(__file__).resolve().parent
    source = here / ENTRY_NAME

    if not source.is_file():
        fail(f"missing entry image: {source}")
    try:
        data = source.read_bytes()
    except OSError as exc:
        fail(f"unreadable entry image {source}: {exc}")

    if len(data) > MAX_BYTES:
        fail(f"entry image too large: {len(data)} bytes > {MAX_BYTES}")
    if not data.startswith(PNG_SIGNATURE):
        fail("entry image is not a PNG (bad signature)")
    validate_png(data)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail(f"cannot create output directory {out_dir}: {exc}")

    target = out_dir / ENTRY_NAME
    staging = out_dir / (ENTRY_NAME + ".staging")
    try:
        staging.write_bytes(data)
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except OSError as exc:
        try:
            staging.unlink(missing_ok=True)
        except OSError:
            pass
        fail(f"cannot write output {target}: {exc}")

    try:
        written = target.read_bytes()
    except OSError as exc:
        fail(f"cannot read back output {target}: {exc}")
    if written != data:
        fail("output does not match the committed entry image")

    try:
        os.chmod(target, 0o644)
    except OSError as exc:
        fail(f"cannot set output mode on {target}: {exc}")

    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    try:
        main()
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
