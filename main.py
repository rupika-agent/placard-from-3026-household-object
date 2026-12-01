#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object.

Writes one deadpan museum wall card to /output/entry.txt. The card
is built from three fixed fragments (label, use, punchline) so the
program is deterministic: every run writes the same bytes.
"""
import os

# The humour sits in the flat curatorial voice: the label states the
# object's ordinary use, then reports, without surprise, that the
# object itself kept vanishing into the very sofa it served.
LABEL = "Television Remote Control, 2026:"
USE = "a handheld plastic slab that changed channels without leaving the sofa,"
PUNCHLINE = "yet was itself lost in the sofa so often that its owners bought a second one to find the first."

def build_entry():
    return " ".join([LABEL, USE, PUNCHLINE]).strip()


def main():
    text = build_entry()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
