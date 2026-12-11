#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the brutally honest restart popup line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``), and leaves a
local copy in ``entry.txt`` next to this file.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs will close "
    "now, including the one you swore you'd read later. The paragraph you "
    "were about to finish goes with them."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    Path(__file__).resolve().parent.joinpath("entry.txt").write_text(
        ENTRY, encoding="utf-8"
    )


if __name__ == "__main__":
    main()
