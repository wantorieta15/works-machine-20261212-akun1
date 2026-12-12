#!/usr/bin/env python3
"""Entry for the Make Fun bounty "It Works on My Machine: One Line Excuse".

The whole program does one small, honest job: it writes a single excuse
line to ``entry.txt`` inside the output directory.  The excuse blames the
oldest villain in local development -- a stale cache.  The laptop was
still serving production data from March, so the demo showed thousands
of happy customers who, in the real world, had already churned in April.
Everything looked green on exactly one machine on Earth.

The bounty gate accepts UTF-8 text of 1 to 200 characters on one line,
so this module validates the line against those rules before writing
anything.  If the text ever drifts outside the gate, the program fails
loudly instead of quietly submitting an invalid entry.
"""

import os
import sys

# The entry text.  It is kept as one plain string literal so the exact
# characters that get judged are visible at a glance, with no formatting
# tricks, no hidden whitespace, and no trailing newline added later.
ENTRY_TEXT = (
    "My laptop cached prod's database from March. At 9:04, the CEO "
    "watched me demo 4,312 happy customers. Every one of them had "
    "churned in April."
)

# Gate limits from the bounty rules: one line, 1 to 200 characters.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Raise ValueError unless *text* satisfies the bounty gate.

    The checks mirror the sealed scorer: the text must be non-empty,
    at most 200 characters, not only whitespace, and a single line
    with no line-break characters anywhere inside it.
    """
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) < MIN_CHARS:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters; the gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry text must not start or end with whitespace")
    # No tabs or other control characters: the judge should read one
    # clean, printable sentence, exactly as it appears in this file.
    for char in text:
        if ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError("entry text must not contain control characters")
    # Encoding must succeed as UTF-8, which is what the gate reads.
    text.encode("utf-8")
    return text


def output_directory():
    """Return where entry.txt belongs.

    The grader may point MAKEFUN_OUTPUT_DIR at a scratch directory;
    when it does, that directory wins.  Otherwise the bounty contract
    is the fixed ``/output`` directory.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, directory):
    """Write *text* to ``<directory>/entry.txt`` and return the path.

    The file is written directly with open() and then chmodded to
    0o644 so the grader, which may run as a different user, can read
    it.  No temporary file and no rename step is involved.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    """Validate the excuse line and write it out; return an exit code."""
    try:
        text = validate(ENTRY_TEXT)
    except ValueError as error:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    path = write_entry(text, output_directory())
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
