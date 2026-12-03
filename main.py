#!/usr/bin/env python3
"""Name the Final Boss - make.fun entry.

Writes one original final-boss name to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no fonts, no Pillow.
"""

import os
import shutil
import sys

BOSS_NAME = "The Last Lullaby"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)

    here = os.path.dirname(os.path.abspath(__file__))
    stored = os.path.join(here, "entry.txt")
    target = os.path.join(out_dir, "entry.txt")

    if os.path.exists(stored):
        shutil.copyfile(stored, target)
    else:
        with open(target, "w", encoding="utf-8") as f:
            f.write(BOSS_NAME)

    with open(target, "r", encoding="utf-8") as f:
        text = f.read()

    if not (1 <= len(text) <= 60) or not text.strip():
        print("invalid entry: must be 1-60 non-blank characters", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("invalid entry: control characters are not allowed", file=sys.stderr)
        return 1
    if len(text.split()) > 3:
        print("invalid entry: must be one to three words", file=sys.stderr)
        return 1

    print(text)
    return 0


def _self_check() -> None:
    """Sanity check used by local testing: stored name matches the constant."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        stored = f.read()
    assert stored == BOSS_NAME, "entry.txt does not match BOSS_NAME"
    assert 1 <= len(stored) <= 60 and stored.strip()
    assert len(stored.split()) <= 3


if __name__ == "__main__":
    raise SystemExit(main())
