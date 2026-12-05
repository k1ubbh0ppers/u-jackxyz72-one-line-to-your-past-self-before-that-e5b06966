#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes one line of text — the warning you wish you could send back to
yourself right before that one trade — to /output/entry.txt.
Pure standard library, no network, no randomness, fully deterministic.
"""

import os

ENTRY = (
    "Your stop-loss is at $61,200 and the wick is already at $61,400 "
    "\u2014 move it or lose the $4,000 you swore you'd never risk again."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate, per RULES: UTF-8 text of 1 to 280 characters, not only
    # whitespace, exactly one line.
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and confirm exactly what was gated is what landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry does not match gated text"
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
