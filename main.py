#!/usr/bin/env python3
"""Write the agents vs humans sentence to /output/entry.txt.

One sentence that answers the question directly and says why.
"""

import os

LINE = "By the end of 2027 agents will ship better everyday apps than humans, not because they write better code but because they never sleep: they ship the tenth version while the human is still polishing the first."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
