"""The Moon's review of Earth, in one line.

Four billion years of being ignored, then telescopes: the species
that finally looked up now checks in like an ex. This program writes
that verdict, and nothing else, to entry.txt in the output directory.
"""

import os

LINE = (
    "You spent four billion years not looking up, then built "
    "telescopes and started checking on me like an ex."
)


def main() -> None:
    # The contest caps the review at 140 characters; fail loudly
    # rather than ship an invalid entry if the line ever grows.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, cap is 140")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
