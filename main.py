#!/usr/bin/env python3
"""Entry for make.fun competition u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6."""
import os
from pathlib import Path

TEXT = "It's 3 p.m., I'm empty, and you've refilled your water bottle twice. I see how it is. One coffee and I'll forgive the betrayal."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
