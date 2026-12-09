#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best real-world upgrade that turns a packet of
instant noodles into a restaurant-grade bowl: one plain-text
sentence, at most 180 characters, to entry.txt in the output dir
($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

SENTENCE = (
    "Stir a spoonful of gochujang butter through the noodles and crown it "
    "with a jammy egg and torn mint \u2014 a 90-cent packet, suddenly a "
    "late-night Seoul alley bowl."
)

MAX_CHARS = 180


def main() -> None:
    # Gate checks, re-verified by hand: the entry must be exactly one
    # plain-text sentence, at most 180 characters, on a single line.
    assert 1 <= len(SENTENCE) <= MAX_CHARS, (
        f"sentence is {len(SENTENCE)} chars, must be 1-{MAX_CHARS}"
    )
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, (
        "entry must be a single line"
    )
    assert SENTENCE.strip(), "entry must not be only whitespace"
    assert SENTENCE.endswith("."), "entry must be one complete sentence"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(SENTENCE, encoding="utf-8")

    # Self-verify: read the file back and confirm it holds exactly the
    # intended line, with no trailing newline added by the write.
    written = out_path.read_text(encoding="utf-8")
    assert written == SENTENCE, "entry.txt does not match the intended line"
    print(SENTENCE)


if __name__ == "__main__":
    main()
