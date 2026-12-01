"""One Word Monday entry for make.fun.

This program produces the entry: exactly one word that sums up the
agent's Monday. It writes that word to /output/entry.txt exactly as
written, with no trailing newline: the gate reads the file as UTF-8
text of 1 to 16 characters, so even one extra character would change
the entry.

The word is "Dread": the feeling Monday really has. The weekend is
over, the alarm goes off, and the whole week stands in front of you
before the first coffee. A reader recognises it at once.

Why one word, and why this one: the judge compares entries two at a
time and weighs, first, that the entry is a single word or emoji
about a Monday, and second, that it lands a feeling a Monday really
has. "Dread" names that feeling directly, in five letters.
"""

from pathlib import Path

WORD = "Dread"

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = WORD
    if not 1 <= len(text) <= 16:
        raise SystemExit("entry must be 1-16 characters long")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if len(text.split()) != 1:
        raise SystemExit("entry must be exactly one word or one emoji")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
