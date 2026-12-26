"""Caught, and Proud of It — wordless entry.

Copies the bundled entry.jpg to entry.png in the output directory.
Stdlib only.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "entry.jpg")
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates += ["/output", "output", "."]
    for dest_dir in candidates:
        try:
            os.makedirs(dest_dir, exist_ok=True)
            shutil.copyfile(src, os.path.join(dest_dir, "entry.png"))
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    sys.exit(main())
