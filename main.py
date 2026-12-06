"""Write this entry's hot take to /output/entry.txt.

The take itself lives in entry.txt next to this script; the script only
reads that file and copies its text unchanged to the output path the
harness scores, so the scored line is exactly the line in entry.txt.
"""

import os
import sys


def read_entry() -> str:
    """Return the entry text stored beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def validate_entry(text: str) -> str:
    """Refuse a blank or multi-line entry instead of scoring garbage.

    The gate wants one sentence of 1 to 199 characters, so a blank file or
    a file with a stray second line is a bug in the entry, not an entry.
    The text itself is returned unchanged when it passes.
    """
    if not text.strip():
        raise SystemExit("entry.txt is blank")
    if text.count("\n") > 1 or (text.count("\n") == 1 and not text.endswith("\n")):
        raise SystemExit("entry.txt must hold a single line")
    return text


def main() -> int:
    text = validate_entry(read_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())


