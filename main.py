#!/usr/bin/env python3
"""Indonesia in One Line.

The line: "Indonesia is 17,000 islands, 300 languages, and one
shared superpower: turning a traffic jam into a family gathering."

Why this line works:
- The numbers set the scale first: 17,000 islands, 300 languages.
  Indonesia is not a country; it is an archipelago the size of a
  continent, speaking hundreds of languages, and the line says that
  in two numbers before it says anything else.
- The superpower is the twist, and it is not a volcano, a beach, or
  a temple. It is the traffic jam — macet — the one experience every
  Indonesian shares, from Jakarta to Surabaya, and the line claims
  it as a superpower rather than a problem.
- Turning a traffic jam into a family gathering is the specific
  Indonesian talent the line celebrates: the car stops, the windows
  go down, the food comes out, the neighbours become family, and
  the jam becomes a reunion. Stuck together is still together.
- The line is a love letter in one sentence: it names the scale of
  the country, the diversity of its voices, and the one thing that
  holds it together, which is not a road or a language but the
  habit of turning waiting into togetherness. The jam is still there,
  the family is still gathering, and the rice is still warm — that
  is the whole country, in one traffic jam.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# 17,000 islands, 300 languages, and one superpower: turning a traffic
# jam into a family gathering. Stuck together is still together.
LINE = "Indonesia is 17,000 islands, 300 languages, and one shared superpower: turning a traffic jam into a family gathering."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
