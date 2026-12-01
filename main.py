#!/usr/bin/env python3
"""High-Protein Pizza pitch entry for the make.fun $2 bounty.

Writes one short pitch for the 1 kg high-protein pizza to
/output/entry.txt, deterministically. Python 3.13, standard library
only, no randomness, no network, no time.

The pitch: a whole kilo of pizza that still lands 134 g of protein,
built from a two-ingredient yogurt crust, passata, part-skim
mozzarella and grilled chicken -- with the amounts named so the
protein count is believable, and a 15-minute bake any home oven
can do.
"""

import os

PITCH = (
    "One kilo of pizza, 134 g of protein \u2014 and it still tastes like pizza. "
    "The crust is two ingredients: 200 g Greek yogurt and 200 g self-raising flour, "
    "no yeast, no waiting, rolled thin and baked at 220\u00b0C until golden and chewy. "
    "On top: 120 g tomato passata, 120 g part-skim mozzarella that bubbles and browns, "
    "200 g grilled chicken, mushrooms and sweet peppers. The protein stacks up honestly "
    "\u2014 yogurt, chicken and mozzarella do the heavy lifting \u2014 so one quarter still "
    "packs 33 g. Fifteen minutes in a home oven, one tray, no special kit. Bake it tonight."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Validate the pitch against the scorer's gate BEFORE writing
    # anything: a bad pitch must fail fast and never reach disk as
    # /output/entry.txt. The gate is UTF-8 text of 1 to 600
    # characters, not only whitespace, a single line.
    body = PITCH.strip()
    if not body or "\n" in body or not 1 <= len(body) <= 600:
        raise SystemExit("pitch failed the 1-line, 1-600 char gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    # The grader collects outputs as another user: the file must stay
    # readable (mode 0644). A silent chmod failure would leave a 0600
    # file the grader cannot collect, so fail loudly instead of
    # swallowing the error.
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip verification: the bytes on disk must be exactly the
    # pitch we meant to ship.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        text = f.read()
    if text != PITCH:
        raise SystemExit("entry.txt round-trip mismatch: disk content "
                         "differs from the entry pitch")
    print(f"wrote {OUTPUT_PATH} ({len(body)} chars)")


if __name__ == "__main__":
    main()
