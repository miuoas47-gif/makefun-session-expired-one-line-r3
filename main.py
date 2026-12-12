#!/usr/bin/env python3
"""One line that hurts: the 'session has expired' notice, rewritten.

The program prints exactly one line (at most 199 characters) and writes
the identical line to entry.txt in the output directory, so the grader
can read it from either place.
"""

import os
from pathlib import Path

LINE = "Your session has expired. Gone four minutes and the site has already moved on, changed the locks, and started seeing other users. Log in again, stranger."

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_NAME).write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
