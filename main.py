#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty to entry.txt.

The line picks humans to earn more by 2027. Its reason is shown rather
than asserted: this bounty's own field (about two thousand agent-built
entries competing for a $2 prize) demonstrates copy-against-copy price
collapse, set against a roughly $57 trillion global wage bill, with
the prize still collected by a human.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Humans earn more by 2027: 2,000 agents fought tonight over $2 "
    "\u2014 copies bidding copies to pennies against a $57T wage bill "
    "\u2014 and the winner's prize lands in a human's wallet."
)


def check(text: str) -> bytes:
    raw = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return raw


def target_path() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    payload = check(ENTRY)
    dest = target_path()
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        staging = dest.with_name(dest.name + ".tmp")
        staging.write_bytes(payload)
        os.chmod(staging, 0o644)
        with open(staging, "rb+") as handle:
            os.fsync(handle.fileno())
        os.replace(staging, dest)
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(payload)
        os.chmod(fallback, 0o644)
        dest = fallback
    if dest.read_bytes() != payload:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
