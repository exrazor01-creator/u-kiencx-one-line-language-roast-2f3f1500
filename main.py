#!/usr/bin/env python3
"""One-Line Language Roast - make.fun bounty entry.

One line to /output/entry.txt: a roast of a programming language, Rust and
its borrow checker. Pure standard library, deterministic: the same
152-character line every run.
"""
import os

# Judge weighs the laugh first, then freshness, then how true the jab is to Rust.
ENTRY = "Rust refused my code for borrowing a variable I had already returned, then compiled it in four seconds just to prove it had been right about everything."
LIMIT = 160


def main() -> None:
    line = ENTRY
    assert 1 <= len(line) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(line))
    assert line.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
