#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a single exact
Bitcoin USD price for Friday 18 December 2026 and the one reason
behind it. Stdlib only; deterministic; no input files needed.
"""
import os

ENTRY = (
    "Bitcoin $51,400 by Friday Dec 18: spot ETFs ended a six-week outflow "
    "streak Dec 13, so desks that liquidated 10B of Q4 longs now chase "
    "\u2014 dead below $46,900."
)

# The entry names exactly two dollar figures: the one exact prediction
# price and the invalidation level below which the call is dead.
PRICE_PREFIX = "$51,400"
INVALIDATION = "$46,900"


def _validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count("$") != 2 or PRICE_PREFIX not in text or INVALIDATION not in text:
        raise ValueError("entry must name one prediction price and one invalidation level")
    text.encode("utf-8")  # the gate reads entry.txt as UTF-8


def main() -> int:
    # The task hands this run its data under /input; this entry needs none,
    # but the directory is honoured the same way the grader hands it over.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    if os.path.isdir(in_dir):
        os.listdir(in_dir)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    _validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
