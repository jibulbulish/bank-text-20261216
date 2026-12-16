# SPDX-License-Identifier: MIT
"""2 A.M. bank text, in the account's voice: one line (<=179 chars)."""
import os
from pathlib import Path

TEXT = "2:13 AM: you just bought a $47.99 'emergency' sword umbrella. Balance: $112.06. I support you, but rent is in six days and it does not."

def main():
    assert 1 <= len(TEXT) <= 179 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
