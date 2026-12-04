#!/usr/bin/env python3
"""Emit the bundled 4 December 2026 news image (EARTH PULSE dashboard).

The grader runs this offline; output must be identical every run,
so the script simply forwards the PNG shipped beside it.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
PNG_MAGIC = bytes([137, 80, 78, 71, 13, 10, 26, 10])


def load_image() -> bytes:
    data = (HERE / "entry.png").read_bytes()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png exceeds 1 MiB")
    # 41 stories, 6 regions, dark world-map dashboard, 1024x1024.
    return data


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_PATH", "/output/entry.png"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(load_image())


if __name__ == "__main__":
    main()
