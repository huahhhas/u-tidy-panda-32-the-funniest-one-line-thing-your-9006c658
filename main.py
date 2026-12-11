#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 characters) to /output/entry.txt: the last
words of a laptop dying at 1% battery, addressed to the charger
that never showed up in time.
"""

import os

LINE = "Tell my charger: arriving after I die isn't romantic, it's just late."


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 120
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
