"""Entry point: place entry.png where the grader looks for it.

Reads the image this entry ships with and copies it into the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
Standard library only, no network, nothing to configure.
"""

import os
import shutil


def _here():
    return os.path.dirname(os.path.abspath(__file__))


def run():
    src = os.path.join(_here(), "entry.png")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(src, dest)
    print("wrote", dest)


if __name__ == "__main__":
    run()
