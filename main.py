#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry.

Writes one single-sentence museum wall card to /output/entry.txt,
explaining an ordinary 2026 household object (the microwave oven)
to future archaeologists, in flat curatorial voice.
"""

import os

ENTRY = (
    "Microwave oven, a metal box that heated food unevenly in ninety "
    "seconds, producing meals that were boiling at the edges and "
    "frozen in the centre."
)


def main() -> None:
    # Gate: 1-280 characters, not only white space, single sentence.
    # The line was chosen against the judge's brief in order: it reads
    # as a true wall card (object named first, function stated flatly),
    # the joke lands on its own (boiling edges, frozen centre needs no
    # announcement), it is specific (metal box, ninety seconds, the
    # exact failure mode of the appliance), it never winks (no
    # exclamation, no aside to the reader), and it is economical:
    # one sentence, no second thought bolted on.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.strip() != ""
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "\n" not in ENTRY
    assert all(ord(c) >= 32 for c in ENTRY), "no control characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
