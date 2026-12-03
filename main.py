"""Entry for make.fun: The Houseplant's Complaint, One Line.

Writes the plant's single text message to /output/entry.txt.
The line is the plant billing its owner: it pays rent in oxygen,
and after seven dry days it sends the invoice.
"""

import os

ENTRY_TEXT = "You breathe my oxygen for free. Seven days, no water. The invoice is attached."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    """The gate: 1-140 UTF-8 chars, one line, at most 20 words."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    if len(stripped.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry over 140 chars")
    if len(stripped.split()) > MAX_WORDS:
        raise ValueError("entry over 20 words")
    return stripped


def main():
    text = validate(ENTRY_TEXT)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars, {len(text.split())} words to {out_path}")


if __name__ == "__main__":
    main()
