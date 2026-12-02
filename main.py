"""Entry for make.fun's "One Pack, One Seriously Upgraded Bowl" bounty.

The program writes a single line — how one pack of instant noodles
becomes a seriously upgraded bowl — to /output/entry.txt.
"""

import os

ENTRY = "One pack, one egg, a fistful of spring onions, and suddenly the 40-cent noodles think they're a restaurant."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
