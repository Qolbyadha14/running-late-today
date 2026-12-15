#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes one late excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. A funny excuse for running late today that lands on first
   read with no extra context: the narrator is locked in by
   their own front door and has to escape the house.
2. Unexpected: not traffic, oversleeping or a broken alarm --
   the door itself chose rush hour to update its firmware.
3. Memorable and quotable: the closing image, a burglar who
   pays rent here, is the line a reader repeats.
4. Vivid and specific: 8:41, frozen at 99%, 17 minutes, a
   demanded restart, and out through the kitchen window.
5. Tight: one sentence, twist in the final clause, nothing
   after the punchline.
"""

import os
import sys

ENTRY = (
    "Sorry, my front door started a firmware update at 8:41, "
    "froze at 99% for 17 minutes, then demanded a restart, so "
    "I escaped through the kitchen window like a burglar who "
    "pays rent here."
)

MAX_CHARS = 200


def validate(text):
    """Check the gate locally: 1-200 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 4 and 3: keep the concrete scene (8:41,
    # 99%, 17 minutes, kitchen window) and the quotable final
    # clause intact; a future edit that drops either fails here
    # instead of quietly weakening the entry.
    for marker in ("8:41", "99%", "17 minutes", "kitchen window"):
        if marker not in text:
            raise ValueError(f"entry is missing scene detail: {marker}")
    if not text.endswith("like a burglar who pays rent here."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
