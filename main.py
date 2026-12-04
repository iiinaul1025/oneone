#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261203.

Sum up 3 December 2026's world news in one image.

The image itself is pre-rendered and shipped in this repository as
news_20261203.png (1024x1024 PNG). This program only copies it,
byte for byte, to /output/entry.png, so every run produces exactly
the same file. Standard library only, no network, no randomness.

本图汇总 2026 年 12 月 3 日的世界新闻，头条包括基辅购物中心遇袭、
霍尔木兹海峡油轮触雷、利雅得上空胡塞导弹残骸、尼泊尔洪水失踪者、
艾森科特宣布参选，以及英伟达听证会与比特币大跌。
"""

import os
import shutil
import struct
import sys

IMAGE_NAME = "news_20261203.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def check_png(path):
    """Read the PNG header and require a 1024x1024 image."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: " + path)
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk: " + path)
    width, height = struct.unpack(">II", header[16:24])
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        raise ValueError(
            "image must be 1024x1024, got %dx%d" % (width, height)
        )
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    width, height = check_png(source)
    size = os.path.getsize(source)

    for target_dir in ("/output", os.path.join(os.getcwd(), "output")):
        target = os.path.join(target_dir, "entry.png")
        try:
            os.makedirs(target_dir, exist_ok=True)
            shutil.copyfile(source, target)
        except OSError:
            continue
        if os.path.getsize(target) != size:
            raise ValueError("copied file size mismatch: " + target)
        print("wrote %s (%dx%d, %d bytes)" % (target, width, height, size))
        return 0

    print(
        "error: cannot write entry.png to /output or ./output "
        "(both locations unwritable)",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
