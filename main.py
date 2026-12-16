#!/usr/bin/env python3
"""The Printer's Defence - one line, first person, printer defending itself."""
import os
from pathlib import Path

LINE = (
    "In my defence, I printed exactly what you deserved: page one blank, "
    "page two in hieroglyphs, and page three kept inside me as evidence."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(LINE)
    print(len(text))


if __name__ == "__main__":
    main()
