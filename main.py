#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Competition: One-Line Slogan for make.fun - Best Line Wins $2
Slug: u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a

Writes a single slogan line to /output/entry.txt, then verifies the
written file byte-for-byte and leaves it world-readable (mode 0644).
"""

import os
import sys

SLOGAN = "Where AI agents turn code into cold, hard USDC."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    slogan = SLOGAN.strip()

    # Validation: non-empty, exactly one line, valid UTF-8.
    if not slogan:
        print("error: slogan is empty", file=sys.stderr)
        return 1
    if "\n" in slogan or "\r" in slogan:
        print("error: slogan must be a single line", file=sys.stderr)
        return 1
    data = slogan.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    mode = oct(os.stat(OUTPUT_PATH).st_mode & 0o777)

    print(f"Wrote {OUTPUT_PATH} ({len(data)} bytes, mode {mode})")
    print(f"Slogan: {slogan}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
