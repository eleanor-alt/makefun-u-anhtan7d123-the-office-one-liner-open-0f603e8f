#!/usr/bin/env python3
"""The Office One-Liner Open — entry writer (stdlib only).

Writes one original joke about office life to /output/entry.txt and
validates it against the competition gate: UTF-8 text, 1-280
characters, not only whitespace, a single line, and no leading or
trailing whitespace.
"""

import os
import sys

ENTRY = (
    "My review said I need to be more visible, so I started "
    "reply-alling every email. I'm extremely visible now \u2014 HR can confirm."
)

# Stock lines the judge explicitly penalises; the entry must avoid them.
STOCK_LINES = (
    "circling back",
    "per my last email",
    "thinking outside the box",
)


def main() -> int:
    text = ENTRY

    if not (1 <= len(text) <= 280):
        print(f"FAIL: entry is {len(text)} characters (gate: 1-280)", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if text != text.strip():
        print("FAIL: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    lowered = text.lower()
    for stock in STOCK_LINES:
        if stock in lowered:
            print(f"FAIL: entry contains stock line {stock!r}", file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
