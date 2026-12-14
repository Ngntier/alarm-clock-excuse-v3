"""Alarm clock excuse entry: one line, delivered in the clock's own voice."""

import os


def excuse() -> str:
    # Four beats: defence, assault, evidence, verdict.
    beats = (
        "I did ring at 7:00",
        "you threw me across the room",
        "my snooze button landed face-down",
        "I took that as your signed resignation from morning",
    )
    line = f"{beats[0]} — {beats[1]}, {beats[2]}, and {beats[3]}."
    if not 1 <= len(line) <= 200:
        raise ValueError("excuse must fit in one 200-character line")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(excuse())


if __name__ == "__main__":
    main()
