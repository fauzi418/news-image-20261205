#!/usr/bin/env python3
"""make.fun bounty news-image-20261205 — entry program.

Writes the finished front page to /output/entry.png by copying the
entry.png that ships in this repository next to this file. The image
was drawn locally by generate.py (Pillow) from 58 stories that were
checked against reporting dated Saturday 5 December 2026; the generator
is included in the repo so the build is transparent.

Stdlib only, no network, no clock, no randomness: two runs write
identical bytes. The bundled image is a 1024x1024 PNG under 1 MiB.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")


def main():
    data = SRC.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("bundled entry.png is not a PNG")
    if len(data) > 1048576:
        raise ValueError("bundled entry.png is over the 1 MiB cap")
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_bytes(data)


if __name__ == "__main__":
    main()
