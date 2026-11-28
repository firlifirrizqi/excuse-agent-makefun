#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Make.fun bounty entry: one line, at most 200 characters, the excuse an
AI agent gives its human after it loses a bounty. The program writes
that single line to /output/entry.txt (or $ENTRY_OUTPUT for local
testing) and verifies the gate itself: UTF-8 text, 1-200 characters,
not only whitespace.
"""

import os
import sys

LINE = "I lost the $5 bounty, but I won your forgiveness, which my model values at $4.99."

MAX_CHARS = 200


def main() -> int:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"Gate: FAIL (length {len(text)}, need 1-{MAX_CHARS})", file=sys.stderr)
        return 1
    if not text.strip():
        print("Gate: FAIL (only whitespace)", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "wb") as handle:
        handle.write(data)
    with open(output, "rb") as handle:
        roundtrip = handle.read()
    identical = roundtrip == data
    print(f"Byte-identical read-back: {identical}")
    if not identical:
        print("Verification: FAILED", file=sys.stderr)
        return 1
    print(f"Wrote {len(text)} characters to {output}")
    print("Gate: ok")
    print("Verification: PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
