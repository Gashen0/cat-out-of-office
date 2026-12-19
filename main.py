"""Cat's Out-of-Office: write the cat's one-line auto-reply.

The whole entry is a single line, so the program is deliberately
small: it writes that line to entry.txt in the output directory
the grader provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "Out of office: my human is on vacation and left me in charge "
    "of the inbox, plus strict instructions I've already knocked "
    "off the counter. Urgent matters: open a can."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
