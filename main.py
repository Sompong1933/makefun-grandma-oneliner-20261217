#!/usr/bin/env python3
"""Writes Grandma's funniest one-liner to /output/entry.txt.

One line, at most 120 characters, in a grandma's voice: sweet on
the surface, quietly strategic underneath. She is not bribing
anyone, of course. She just happens to keep the Wi-Fi password
where her grandsons have to look at her first.
"""
import os
import pathlib

# The joke is the placement. A photo on the fridge is pure
# grandmother; the password taped underneath it turns that photo
# into a toll booth nobody resents paying. "Both grandsons"
# implies the scheme has a perfect attendance record, and
# "Sundays" gives it a schedule, like church, but with better
# snacks, full signal, and a host who planned the whole thing
# while pretending it was just where the tape happened to be.
ENTRY = (
    "Sweetheart, I taped the Wi-Fi password under your photo on "
    "the fridge, so now both grandsons visit Sundays."
)


def main() -> None:
    assert len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
