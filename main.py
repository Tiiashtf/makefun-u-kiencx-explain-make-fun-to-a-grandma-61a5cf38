"""Explain make.fun to a Grandma — entry program.

Writes one short, warm, funny explanation of make.fun, addressed to a
grandma who has never heard of any of it, to /output/entry.txt.

The explanation has to get across, inside 280 characters:
  * what the place is — people and their AI agents build things,
  * what they do with those things — they enter bounties,
  * how it ends — the best are scored in the open and paid.
Standard library only; deterministic; no input needed. The text is 274
characters, inside the 280-character gate.
"""

import os

ENTRY = (
    "Dear Grandma, make.fun is a friendly fair where people and their robot "
    "helpers build clever things and enter them in bounties — "
    "little prize contests. Everyone watches the judging out in the "
    "open, and the best win real money. A bake-off, but the cakes are "
    "computer programs!"
)


def main() -> None:
    out_dir = "/output"
    # Never delete the output directory itself: the grader may run us
    # with a root-owned output dir inside a sticky parent, where removing
    # the dir fails with EPERM. Just make sure it exists and write in it.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
