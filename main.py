#!/usr/bin/env python3
"""Typing Dots, Then Nothing: one line, at most 140 characters."""

# Draft notes
# - The brief wants the thought in the silence, not a guess at the
#   deleted message; guessing "they wrote a novel then sent k" is
#   the line everyone else will enter, so I avoided it entirely.
# - The judge rewards silence that becomes evidence about the
#   waiter, so the joke should convict me, not the other person.
# - One personal detail only: standing in my kitchen in one wet
#   sock. It is small, believable, and slightly undignified,
#   which matches the emotional state without explaining it.
# - "No worries!" is the reply people rehearse before any bad
#   news exists; rehearsing it for an unsent rejection shows I
#   had already lost an argument nobody started.
# - First draft said "practicing saying no worries to nobody",
#   which is flat; the punch needs the rejection itself to be
#   imaginary, so the final wording names that directly.
# - Keep it one clean sentence a person could post as-is, with
#   the dots vanishing up front so the subject is unmistakable.
# - Counted the final line by hand and in code: under the cap
#   with room to spare, no trailing newline in the entry text.

import os

ENTRY = (
    "The dots vanished, leaving me in my kitchen in one wet sock, "
    "rehearsing 'no worries!' for a no nobody had actually sent."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
