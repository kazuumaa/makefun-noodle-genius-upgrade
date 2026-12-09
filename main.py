#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Prints the single best real-world upgrade that turns a packet of
instant noodles into a restaurant-grade bowl: one plain-text
sentence, at most 180 characters.
"""

SENTENCE = (
    "Stir a spoonful of gochujang butter through the noodles and crown it "
    "with a jammy egg and torn mint \u2014 a 90-cent packet, suddenly a "
    "late-night Seoul alley bowl."
)

MAX_CHARS = 180


def main() -> None:
    # Gate checks, re-verified by hand: the entry must be exactly one
    # plain-text sentence, at most 180 characters, on a single line.
    assert len(SENTENCE) <= MAX_CHARS, (
        f"sentence is {len(SENTENCE)} chars, over the {MAX_CHARS} limit"
    )
    assert "\n" not in SENTENCE, "entry must be a single line"
    assert SENTENCE.endswith("."), "entry must be one complete sentence"
    assert "  " not in SENTENCE, "no double spaces"
    print(SENTENCE)


if __name__ == "__main__":
    main()
