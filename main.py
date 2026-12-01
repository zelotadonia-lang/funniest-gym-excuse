"""Write the tournament-winning gym excuse to /output/entry.txt.

Tournament winner (114 bytes): circled the gym parking lot for twenty
minutes, burned 40 calories finding a spot, and drove home a changed man.
"""

import os

ENTRY_TEXT = "I circled the gym parking lot for twenty minutes, burned 40 calories finding a spot, and drove home a changed man."
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 200


def check_length(text: str) -> None:
    """Gate: entry must be 1-200 characters, one line, no padding."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no surrounding whitespace")


def write_entry(text: str) -> str:
    """Write the entry text to /output/entry.txt and verify it byte-identical."""
    check_length(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        data = f.read()
    assert data == text.encode("utf-8"), "entry.txt does not match ENTRY_TEXT"
    assert not data.endswith(b"\n"), "entry.txt must not end with a newline"
    return path


def main() -> None:
    path = write_entry(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
