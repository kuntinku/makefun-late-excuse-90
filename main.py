#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes a single funny one-line excuse for being late to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt).

Python 3, standard library only. Deterministic: the same line every run.

Gate (per the kit's RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. This program self-checks the
line (single line, non-blank, within the cap) and re-reads the file after
writing to confirm the round trip.
"""

import os
import sys

# The line. Original, specific, vivid, with a surprise twist — no traffic,
# no alarm, no cat. A goose hostage situation escalates in three short
# beats: the claim, the proof, the legal threat.
EXCUSE = (
    "Sorry I'm late \u2014 I was held hostage by a goose. "
    "Not metaphorically. There are photos. I am pressing charges."
)

MAX_CHARS = 200


def main() -> int:
    # --- self-check before writing -------------------------------------
    if not EXCUSE or not EXCUSE.strip():
        print("error: excuse is blank", file=sys.stderr)
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("error: excuse is not a single line", file=sys.stderr)
        return 1
    if len(EXCUSE) > MAX_CHARS:
        print(
            f"error: excuse is {len(EXCUSE)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1

    # --- write ----------------------------------------------------------
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)

    # --- round-trip re-read ---------------------------------------------
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != EXCUSE:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    # Byte-count check: the file on disk must hold exactly the excuse's
    # bytes, so an encoding surprise cannot slip a different text past.
    if os.path.getsize(out_path) != len(EXCUSE.encode("utf-8")):
        print("error: byte count does not match the excuse", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(EXCUSE)} chars)")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
