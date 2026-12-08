# SPDX-License-Identifier: MIT
"""One sentence that makes a stranger smile.

Writes a single, original, deterministic sentence to /output/entry.txt.
Stdlib only, no network, no randomness, no input files.
"""

import os

SENTENCE = (
    "I don't know you, but the way you just grinned at that pigeon "
    "like an old friend has officially made my whole day."
)


def main() -> None:
    text = SENTENCE
    # Gate checks, mirrored locally: 1-280 chars, single sentence,
    # no links, no wallet addresses.
    assert 1 <= len(text) <= 280, "sentence length out of bounds"
    assert text.count(".") == 1 and text.endswith("."), "not a single sentence"
    assert "http" not in text and "://" not in text, "link detected"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
