"""Write one loading-screen tip for surviving everyday adult life.

The entry is a single sentence of at most 25 words, in loading
screen voice: second person, short, and a little fake-helpful.
"""

import os

TIP = (
    "Tip: Adulting loads slowly — save often, hydrate before "
    "boss fights, and never open your inbox right before bed."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25


def main() -> None:
    line = " ".join(TIP.split())
    assert 1 <= len(line.split()) <= MAX_WORDS, len(line.split())
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # Local runs without a writable /output still show the tip.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
