#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import os
from pathlib import Path

TIP = (
    "Tip: If you sit on the couch in your work clothes, "
    "you live there now and dinner is cereal."
)


def write_tip(output_dir: Path) -> None:
    # Keep the tip byte-for-byte stable: one line, UTF-8, trailing newline.
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TIP + "\n", encoding="utf-8")


def main() -> None:
    write_tip(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
