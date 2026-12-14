# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

LINE = "Running late \u2014 my neighbor's cat sat on my shoes and stared until I understood this was a toll, not a suggestion."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
