"""A one-line excuse for oversleeping, written to /output/entry.txt.

Entry for the make.fun bounty "The Funniest Excuse You Overslept With"
(u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7).

The program writes one text to /output/entry.txt: a single line,
118 characters of UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

LINE = (
    "I put my 6:30 alarm across the room, sleepwalked over, "
    "tucked it in like a toddler, slept in till 9:47—a proud parent."
)


def main() -> None:
    # Gate check: the entry must be one line, 1-120 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line is {len(LINE)} chars, gate is 1-120")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    # Brief check: the oversleeping excuse, its two timed beats and the
    # closing turn must all be present, or the judge brief cannot score it.
    for marker in ("6:30 alarm", "tucked it in like a toddler", "9:47", "proud parent"):
        if marker not in LINE:
            raise ValueError(f"line is missing its {marker!r} beat")
    # Byte guard: the gate counts characters, the file holds UTF-8 bytes;
    # refuse a line whose encoding would drift from what was validated.
    if len(LINE.encode("utf-8")) < len(LINE):
        raise ValueError("utf-8 byte length shorter than character count")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != LINE:
            raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
