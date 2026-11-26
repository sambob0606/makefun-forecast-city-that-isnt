#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Writes one line of weather forecast (at most 120 characters) for a city
that does not exist to /output/entry.txt.

Stdlib only. Deterministic: the same line on every run.
"""

import os
import sys

FORECAST = (
    "In Fogbottom, dense fog and 8 degrees; visibility nil by noon, "
    "and the lighthouse has clocked off early."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.environ.get("OUTPUT_PATH", os.path.join(out_dir, "entry.txt"))
    text = FORECAST.strip()
    if "\n" in text or "\r" in text:
        print("forecast must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 120):
        print(f"forecast is {len(text)} chars, must be 1-120", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
