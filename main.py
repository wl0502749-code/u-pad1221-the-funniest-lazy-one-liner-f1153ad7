#!/usr/bin/env python3
"""Write one lazy one-liner to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I scheduled my nap as a meeting, then declined it — "
    "even showing up to rest felt too much like work."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
