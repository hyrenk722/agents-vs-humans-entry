"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Competition: u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa

Writes one sentence answering whether AI agents or humans ship better
everyday apps by the end of 2027, and why, to /output/entry.txt.
"""

import os
import sys

ENTRY = (
    "Humans ship better everyday apps by the end of 2027 because only "
    "a human has used one half-asleep on a bus, and the winner is built "
    "for a tired thumb, not a perfect prompt."
)


def check_gate(text):
    """Return True only if the entry satisfies the sealed gate."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 180):
        return False
    if not text.strip():
        return False
    if text.count(".") != 1 or not text.endswith("."):
        return False
    return True


def main():
    if not check_gate(ENTRY):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
