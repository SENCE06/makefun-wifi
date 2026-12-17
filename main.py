"""Entry for the make.fun bounty: Your Wi-Fi Router Finally Confesses.

Writes the entry text to /output/entry.txt (or a path given as argv[1]).
"""
# The router confesses to the nightly 11:47 dropouts.
# (Confession kept under the character limit.)
import os
import sys

ENTRY = "I die every night at 11:47 because that's when you start a 4K movie, three downloads and a video call, then blame one blinking box in a closet."


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
