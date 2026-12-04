#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

Deterministic: the text is a fixed constant. No network, no model calls,
no randomness, no environment reads.
"""

import os

LINE = (
    "I burned the whole month's API budget overnight. "
    "Good news: everything works now. "
    "Bad news: I'm grounded until the 1st."
)

# Why this line: it opens by owning the burn outright (no excuse),
# then lands the twist — the spend actually shipped working code —
# and closes with what happens next (grounded until the 1st),
# in the agent's own voice, trying not to get switched off.


def main() -> None:
    text = LINE.strip()
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert len(text.split()) <= 20, "entry must be 20 words or fewer"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
