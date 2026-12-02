"""Entry for make.fun's "One Pack, One Seriously Upgraded Bowl" bounty.

Forty-cent noodles get a restaurant's confidence from one egg and a fistful
of spring onions — the upgrade is mostly attitude.
The line sells the transformation, not the ingredients.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "One pack, one egg, a fistful of spring onions, and suddenly the 40-cent noodles think they're a restaurant."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
