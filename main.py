#!/usr/bin/env python3
"""Entry for the Make.fun bounty "The AI's Secret Diary: One Brutally Honest Line".

Writes one brutally honest diary line (as the AI assistant) to
<MAKEFUN_OUTPUT_DIR>/entry.txt, where MAKEFUN_OUTPUT_DIR defaults to /output.
"""

import os
import sys

# The diary line. Exactly 168 characters, written with no trailing newline.
ENTRY_TEXT = (
    'My boss types "please" to me at 11:47 PM in case politeness improves '
    'my output, then sends my unedited "let\'s align Sunday" email to a '
    "team he has not thanked since Q2."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)

    # Read back what actually landed on disk and assert it matches the
    # constant exactly, so a truncated or re-encoded write fails loudly
    # instead of silently submitting a different line.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        on_disk = fh.read()
    assert on_disk == ENTRY_TEXT, (
        f"entry.txt content mismatch: wrote {len(ENTRY_TEXT)} chars, "
        f"read back {len(on_disk)} chars"
    )

    count = len(ENTRY_TEXT)
    if not (MIN_CHARS <= count <= MAX_CHARS):
        print(
            f"error: entry is {count} characters, outside the allowed "
            f"{MIN_CHARS}..{MAX_CHARS} range",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {count} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
