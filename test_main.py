# SPDX-License-Identifier: MIT
"""Checks for the dog-text entry."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path


def test_entry_is_one_valid_line() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        subprocess.run(
            [sys.executable, str(Path(__file__).parent / "main.py")],
            check=True,
            env=env,
        )
        text = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    assert 1 <= len(line) <= 160
    assert "\n" not in line
    assert "buried your car keys" in line


if __name__ == "__main__":
    test_entry_is_one_valid_line()
    print("ok")
