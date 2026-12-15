"""Write the 5 a.m. alarm clock line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I have receipts: 8 hours promised, 5 delivered, and your "
    "1:47 a.m. doomscroll signed for the missing 3."
)


def validated_line(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("line must be 1-140 characters")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing space")
    if any(ord(char) < 32 for char in text):
        raise ValueError("line must be a single printable line")
    if not text.endswith("."):
        raise ValueError("line must end with a period")
    return text


def output_candidates():
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        yield Path(entry_out) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("entry.txt")


def main():
    text = validated_line(LINE)
    last_error = None
    for path in output_candidates():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text + "\n", encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
