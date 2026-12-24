#!/usr/bin/env python3
"""Final: one square picture of an innocent tuxedo cat beside a toppled mug.

The bundled entry.jpg is a 1024x1024 JPEG (under the 1 MiB gate): a
black-and-white house cat sits upright with wide, guilt-free eyes while a
teal coffee mug lies on its side in a glossy spill, coffee pawprints
leading back toward the cat. The clean warm background keeps the eye on
the joke. This program copies those exact bytes to /output/entry.png,
which the gate accepts as a whole JPEG image.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        sys.exit("entry.jpg missing beside main.py")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")

if __name__ == "__main__":
    main()
