#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261203.

Sum up 3 December 2026's world news in one image.

The finished image is bundled in this repository as news_20261203.png
(1024x1024 PNG, under 1 MiB). This program copies it byte-for-byte
to /output/entry.png. No network, no model calls, no randomness:
two runs write identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news_20261203.png")


def main():
    dest = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(SOURCE, dest)
    except OSError:
        # Local testing fallback when /output is not writable.
        dest = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(SOURCE, dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
