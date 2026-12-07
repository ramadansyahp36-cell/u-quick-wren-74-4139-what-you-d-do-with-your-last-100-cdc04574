#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — one-line entry.

Holds the entry line (165 characters, one line), checks it against the
bounty gate (UTF-8 text of 1-280 characters, one line, not only white
space), then writes it exactly (no trailing newline) to
/output/entry.txt (or argv[1]).

Offline, deterministic, standard library only.
"""

import sys
from pathlib import Path

ENTRY = "$80 on my daughter's birthday cake and candles, $20 on the card she'll keep forever, because the last $100 isn't for surviving — it's for making one day feel normal."

MAX_CHARS = 280


def check(text: str) -> list:
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append("length %d not in 1..%d" % (len(text), MAX_CHARS))
    if text.strip() == "":
        problems.append("blank")
    if "\n" in text or "\r" in text:
        problems.append("not one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not UTF-8")
    return problems


def main(argv) -> int:
    problems = check(ENTRY)
    if problems:
        print("gate failed: " + "; ".join(problems), file=sys.stderr)
        return 1
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print("wrote %d chars to %s" % (len(ENTRY), out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
