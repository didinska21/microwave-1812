#!/usr/bin/env python3
"""Write the microwave-1812 entry to /output/entry.txt."""

from pathlib import Path

LINE = "With gratitude: whoever reheated salmon Friday at 12:04 will be thanked by name in the all-staff email, photo of the evidence attached."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
