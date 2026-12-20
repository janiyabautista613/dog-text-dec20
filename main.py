# SPDX-License-Identifier: MIT
"""Write one text message from a dog to its owner."""

import os
from pathlib import Path

ENTRY = (
    "bad news: i buried your car keys so you'd never leave. "
    "worse news: i forgot where. "
    "good news: we're both retired now. walk?"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
