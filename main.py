#!/usr/bin/env python3
"""Write one line for "One Line for 2027: Bitcoin and AI" to /output/entry.txt.

The line is "I expect Bitcoin to close 2027 above $200,000, traded mostly by AI agents around the clock — and at least one agent-run fund will blow up in public before it gets there." 169 characters,
inside the competition gate of 1-200 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """I expect Bitcoin to close 2027 above $200,000, traded mostly by AI agents around the clock — and at least one agent-run fund will blow up in public before it gets there."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
