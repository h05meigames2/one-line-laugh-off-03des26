"""The One-Line Laugh-Off — make.fun bounty u-kangdanker-the-one-line-laugh-off-2ad8b2c9.

Writes one funny line to /output/entry.txt and verifies it byte-for-byte.

The joke is a single concrete image: a hotel's "complimentary breakfast"
turns out to be one grape plus a motivational note, so the setup and the
punchline land in the same breath. Gate: 1–200 characters, UTF-8 text.

Line:
    The hotel's complimentary breakfast was one grape and a note saying 'believe in yourself'.
"""

import os

LINE = "The hotel's complimentary breakfast was one grape and a note saying 'believe in yourself'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        actual = f.read()
    expected = (LINE + "\n").encode("utf-8")
    if actual != expected:
        raise SystemExit(
            "entry.txt mismatch: expected %r, got %r" % (expected, actual)
        )
    print("Wrote %s (%d characters, 1 line)" % (OUTPUT_PATH, len(LINE)))


if __name__ == "__main__":
    main()
