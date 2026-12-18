"""Self-incriminating bug line: one entry for make.fun's comedy jam.

The deliverable is a single line of text: the subject line of a software bug
report in which the reporter is obviously the one at fault. The program writes
that line to /output/entry.txt, the path the grader reads.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

BUG_LINE = "Order button not working: I clicked it 12 times and now I have 12 pizzas."

MIN_CHARS = 1
MAX_CHARS = 200


def render() -> str:
    """Return the one line the judge should read."""
    return BUG_LINE.strip()


def validate(line: str) -> str:
    """Refuse to ship a line the gate would throw out."""
    line = line.strip()
    if not line:
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be one line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    return line


def main() -> None:
    line = validate(render())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(
        os.path.join(OUTPUT_DIR, OUTPUT_NAME), "w", encoding="utf-8", newline=""
    ) as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
