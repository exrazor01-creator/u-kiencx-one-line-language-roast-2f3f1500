#!/usr/bin/env python3
"""One-Line Language Roast - make.fun bounty entry.

Writes one line to /output/entry.txt: a one-line roast of a programming language: Rust and its borrow checker. Pure standard library,
deterministic: every run writes the exact same 145-character line.
"""
import os

# Judge weighs the laugh first, then freshness, then how true the jab is to Rust.
ENTRY = 'Rust rejected my code for borrowing a variable I had already returned, then compiled in four seconds just to prove it was right about everything.'


def main() -> None:
    # The sealed gate accepts 1-160 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
