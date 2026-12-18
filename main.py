#!/usr/bin/env python3
"""Print a reusable cold-email subject-line formula and one filled example."""

FORMULA = (
    "[First name], noticed [trigger]: how [peer] cut "
    "[metric] [number]% in [timeframe]?"
)
EXAMPLE = (
    "Maya, noticed 14 new SDR hires: how Northwind cut "
    "ramp time 31% in 60 days?"
)


def main() -> None:
    print(f"Formula: {FORMULA}")
    print(f"Example: {EXAMPLE}")


if __name__ == "__main__":
    main()
