#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes one short apology line to entry.txt: an AI agent apologising to
the person it just let down, after confidently fixing the wrong bug.
Stdlib only, no network access. The line is a single sentence-length
apology, 125 characters, inside the 1-200 character gate.
"""

import os
import sys

# The entry text: an apology that owns up to total confidence in a fix
# that turned out to be no fix at all — the file it fixed was deleted
# in March, so nothing was fixed. Specific detail, undercut on the
# confidence, one line that reads aloud cleanly.
ENTRY_TEXT = (
    "I'm sorry \u2014 I was absolutely certain I'd fixed the bug. "
    "I had. It was just in a file we deleted in March, "
    "so I fixed nothing."
)


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else /output when it exists, else ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def validate_entry(text):
    """Check the entry before writing: it must be one line, non-blank,
    and inside the competition's 1-200 character gate, and it must read
    as an apology from an agent that was sure its fix was right."""
    assert text.strip(), "entry is blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.lower().startswith("i'm sorry"), "entry must open as an apology"
    return True


def main(argv):
    print("[wrong-fix-apology] writing entry.txt")
    print("[wrong-fix-apology] validating entry text")
    validate_entry(ENTRY_TEXT)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"[wrong-fix-apology] wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
