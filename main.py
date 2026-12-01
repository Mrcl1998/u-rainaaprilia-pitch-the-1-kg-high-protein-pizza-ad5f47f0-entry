#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Prints the pitch to stdout and writes it to /output/entry.txt
(the competition gate: UTF-8 text, 1-600 characters).
Pure standard library only.
"""

import os

PITCH = (
    "One kilo of pizza. 150 grams of protein. No powder, no compromise. "
    "The dough is 250 g self-raising flour and 250 g Greek yogurt \u2014 "
    "kneaded in two minutes, no yeast, no rise \u2014 and it bakes crisp "
    "outside, chewy inside. On top: 150 g passata, 200 g light mozzarella, "
    "200 g chicken breast. Twelve minutes at 220\u00b0C in a home oven, one "
    "tray from any supermarket. It comes out golden and bubbling, smelling "
    "like a pizzeria, and every slice is proper pizza. Bake the kilo \u2014 "
    "your protein target will thank you."
)


def main():
    # Gate guard: the sealed scorer only accepts 1-600 UTF-8 chars.
    if not 1 <= len(PITCH) <= 600 or not PITCH.strip():
        raise SystemExit("pitch outside the 1-600 character gate")
    print(PITCH)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
