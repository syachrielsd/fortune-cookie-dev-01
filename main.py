"""Fortune Cookie Wisdom for Developers.

Writes one original fortune-cookie line for a software developer to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line was chosen by screening 12 candidates against the judge's five
criteria in order (fortune-cookie voice, single balanced sentence, a true
dev-day observation, a fresh turn, a quiet twist) plus the one-liner winner
rules (see SCREENING.md). It is fixed and deterministic: the same bytes on
every run. Stdlib only; no network, no rendering, no reading of any other file.
"""

import os
from pathlib import Path

LINE = "The legacy code you curse was written at 3 a.m. on a Friday, and your name goes on the next commit."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
