"""One line to my past self before the 25x BTC long.

Writes the chosen line to /output/entry.txt (harness program/v1).
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, one line.
# The line below is 192 characters, no trailing newline, no explanation.
LINE = "It's 3:12 a.m. and you're about to 25x long BTC at $97,400 with your rent money — close the tab: the wick to $91,000 liquidates you in 40 minutes and you'll stare at the ceiling until sunrise."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
