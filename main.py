#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes a single sharp ETH price call for the next trading day to
/output/entry.txt. The call was chosen from six scored candidates in
CANDIDATES.md: long to the published $1,512 resistance on the Fed's
December rate decision, invalid below the published $1,370 support.

Deterministic, Python 3 standard library only, no network access.
"""

import os

ENTRY = (
    # Long to $1,512 (published resistance) on the Fed's December rate
    # decision; invalid below $1,370 (published support). One direction,
    # one checkable catalyst, one exact invalidation price: 127 chars.
    "ETH jumps to $1,512 tomorrow as the Fed's December rate decision "
    "triggers a relief rally off RSI near 28. Invalid below $1,370."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
