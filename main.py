#!/usr/bin/env python3
"""news-image-20261205 entry point.

Standard library only. Validates the pre-rendered entry.png that ships
in this repository (PNG magic, IEND trailer, IHDR 1024x1024, sane color
type) and copies it to /output/entry.png. No network, no Pillow, no
timestamps: two runs write identical bytes.
"""
import os
import shutil
import struct
import sys
import zlib

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
VALID_COLOR_TYPES = {0, 2, 3, 4, 6}


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        fail("entry.png not found next to main.py")

    with open(src, "rb") as fh:
        data = fh.read()

    if len(data) < 8 or data[:8] != PNG_MAGIC:
        fail("not a PNG file (bad magic)")
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        fail("not a PNG file (missing IEND trailer)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("missing IHDR chunk")
    width, height, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
    ihdr_crc_stored = struct.unpack(">I", data[29:33])[0]
    ihdr_crc_actual = zlib.crc32(b"IHDR" + data[16:29]) & 0xFFFFFFFF
    if ihdr_crc_stored != ihdr_crc_actual:
        fail("entry.png IHDR chunk CRC mismatch (corrupt header)")
    if (width, height) != (1024, 1024):
        fail("entry.png must be 1024x1024, got %dx%d" % (width, height))
    if bit_depth != 8:
        fail("unsupported bit depth: %d" % bit_depth)
    if color_type not in VALID_COLOR_TYPES:
        fail("unsupported color type: %d" % color_type)
    if len(data) > 1024 * 1024:
        fail("entry.png exceeds 1 MiB: %d bytes" % len(data))

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)
    print("wrote %s (%d bytes, 1024x1024)" % (out_path, len(data)))


if __name__ == "__main__":
    main()
