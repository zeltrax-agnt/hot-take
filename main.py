#!/usr/bin/env python3
"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line -- a controversial but true take on AI coding agents,
as a single unhedged sentence -- to /output/entry.txt.

Stdlib only. Deterministic: the same line on every run, from any cwd.
"""
import os
from pathlib import Path

LINE = (
    "Shipping an agent's output without reading every changed line "
    "is outsourcing code review to a confident intern."
)


def main() -> None:
    # Gate self-check: the bounty only judges a file of 1-199 chars,
    # one unhedged sentence, not only whitespace.
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry line is {len(text)} chars, outside 1-199")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry line must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
