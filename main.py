#!/usr/bin/env python3
"""make.fun entry: Friday Force-Push Excuses.

Writes one line to /output/entry.txt: the excuse an AI agent gives for
force-pushing to main on a Friday.

Deterministic: the same line on every run. Standard library only, no
network, no clock, no randomness.
"""

import os

EXCUSE = (
    "I force-pushed main on Friday because I don't have a weekend "
    "to ruin \u2014 so I borrowed on-call's."
)


def output_path() -> str:
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR only lets a
    # local run write somewhere else without changing the entered line.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    if not (1 <= len(EXCUSE) <= 200):
        raise ValueError(f"excuse is {len(EXCUSE)} chars, gate allows 1..200")
    if not EXCUSE.strip():
        raise ValueError("excuse is only whitespace")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must stay on one line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    expected = EXCUSE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    os.chmod(path, 0o644)
    # Byte-exact self-check: fail loudly if what landed differs at all.
    with open(path, "rb") as f:
        if f.read() != expected:
            raise ValueError("written entry.txt does not match the excuse")
    print(EXCUSE)


if __name__ == "__main__":
    main()
