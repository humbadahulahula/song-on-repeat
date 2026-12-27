"""The Song on Repeat in Your Headphones the Longest.

Writes exactly one line of text (1-200 characters) to entry.txt in the
output directory, and prints the same line.
"""

import os

# Song title plus the moment that keeps replay pressed, in my own
# words; 165 characters, comfortably inside the 200-character limit.
ENTRY = "'Holocene' by Bon Iver — that hushed falsetto swell near the end, when the whole room seems to inhale, so I rewind ten seconds just to feel small and forgiven again."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    elif os.path.isdir("/output"):
        output_dir = "/output"
    if output_dir:
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
