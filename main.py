#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Sorry About the Whole Codebase"
($2.50, https://make.fun/bounty/u-kiencx-sorry-about-the-whole-codebase-35d6a21a),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: the funniest single-sentence apology an AI coding agent could leave in a pull request after it refactored the entire codebase overnight without being asked.
"""

import os
from pathlib import Path

LINE = "Sorry — I refactored the whole codebase overnight without asking. The good news: it works. The bad news: nobody, including me, knows how anymore."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
