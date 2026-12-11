#!/usr/bin/env python3
"""One-line entry for the make.fun 'Your session has expired' bounty."""

import os
import sys

ENTRY = "Session expired. It remembers your 2019 cookie choices, but not the 47-field form you finished ten seconds ago."


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 199:
        print(f"error: entry length {len(ENTRY)} outside 1-199", file=sys.stderr)
        return 1

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    print(ENTRY)
    print(f"[{len(ENTRY)} chars -> {out_path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
