"""Cat's Out-of-Office entry: one auto-reply line, written by the cat."""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Auto-reply from the cat: my human is on vacation, so I'm in charge. "
    "Send treats, not attachments — I can't open cans or PDFs, "
    "and only one of those is an emergency."
)


def checked_line() -> str:
    """Collapse the reply to one line and enforce the 1-200 character gate."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError(f"entry line out of bounds: {len(line)} characters")
    return line


def main() -> None:
    line = checked_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
