"""Print the entry line from entry.txt, exactly as written.

The entry lives in entry.txt next to this script. We locate it via
__file__ (not the working directory) so the program works no matter
where it is invoked from, then write its contents to stdout verbatim
-- no extra newline, no extra formatting -- and exit 0.
"""

import sys
from pathlib import Path


def main() -> int:
    # resolve() also normalises symlinks, so entry.txt is found even
    # when this script is invoked through a link from another directory.
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    # UTF-8 read: the entry line contains an em dash, which must survive.
    text = entry_path.read_text(encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
