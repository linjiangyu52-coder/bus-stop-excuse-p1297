"""The Tomato Soup Alibi.

A small program that writes the bus's own one-sentence excuse
for driving right past a waiting rider's stop. The excuse is
spoken by the bus itself, in first person, and stays a single
sentence so it lands in one line.
"""

import os
import sys

# The bus saw the rider. It simply had a soup-related reason
# not to brake, and a reputation at the depot to protect.
EXCUSE = (
    "Sorry, I saw you waving, but the lidless tomato soup balanced "
    "on a passenger's knees in seat three meant braking would "
    "baptize rows four through six, and I will not go down in "
    "depot history as the bisque bus."
)

MAX_ENTRY_CHARS = 280


def check_one_sentence(text: str) -> None:
    """Fail loudly if the excuse ever stops being one clean sentence."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("excuse is empty")
    if len(stripped) > MAX_ENTRY_CHARS:
        raise ValueError(f"excuse is {len(stripped)} chars, over the limit")
    sentence_enders = sum(stripped.count(mark) for mark in ".!?")
    if sentence_enders != 1 or not stripped.endswith("."):
        raise ValueError("excuse must be exactly one sentence")


def write_entry(output_dir: str) -> str:
    check_one_sentence(EXCUSE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return path


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print(EXCUSE)
    print(f"wrote {len(EXCUSE)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
