#!/usr/bin/env python3
"""Write the one-line cron-job excuse to /output/entry.txt."""

import os

ENTRY = (
    "My calendar said once a month, my cron said * * * * *, "
    "and I believed the one with more stars \u2014 1,440 times today."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        output_dir = "/output"
    except OSError:
        output_dir = "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
