#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Prints one original one-line joke: a cat's name and why it's called that.
"""


import os
import sys

LINE = "My cat is called Meeting, because he starts at 3 a.m., drags on for hours, and could have been an email."


def main():
    # Optional output-path override: first CLI arg, else CAT_ENTRY_OUT,
    # else stdout. Default output is unchanged.
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("CAT_ENTRY_OUT")
    if out:
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
