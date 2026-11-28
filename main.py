"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt.
Pure standard library; no network, no third-party imports.
"""

import os

ENTRY = "Upgraded"

# Gate: /output/entry.txt must be UTF-8 text of 1 to 24 characters.
assert 1 <= len(ENTRY) <= 24 and ENTRY.strip() == ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
