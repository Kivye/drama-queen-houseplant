#!/usr/bin/env python3
"""Drama Queen Houseplant — writes one dramatic line to /output/entry.txt.

The line is spoken by a neglected houseplant in its own voice: one
concrete scene (the owner watering it once, on camera), one specific
human relation (the owner and their followers), and the turn lands on
the final word. One sentence, one number-word ("once"), nothing
explained. The program takes an optional output path as its first
argument (used only for local checks); with no argument it writes to
/output/entry.txt, where the grader reads it.
"""

import sys
from pathlib import Path

# Final line v1: mock-judge winner vs 4 alternates (see MOCKJUDGE.md).
# One concrete scene, one specific human relation, twist on the final word.
# Scene + relation + twist-at-final-word; avoids the succulent-favouritism
# angle already used by visible entries in the field.
LINE = "You watered me once, filmed it for your followers, and called that love."


def resolve_output_path() -> Path:
    """Return the entry file path: argv[1] for local checks, else the grader path."""
    return Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")


def main() -> int:
    entry_path = resolve_output_path()
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    # write_text with the bare string: exactly one line, no trailing newline.
    entry_path.write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
