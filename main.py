"""Last Cookie Excuse: A One-Line Comedy Bout — make.fun entry.

Writes one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt). Stdlib only, no network.
"""

import os
import sys

# Beat one: the cookie saw the other eleven go. Beat two: the witness
# gets eaten before it can tell Grandma.
LINE = (
    "The last Christmas cookie saw me eat the other eleven, "
    "so I ate the witness before it told Grandma."
)

MAX_CHARS = 120


def validate(text):
    """Mirror the sealed gate: UTF-8 text, 1-120 chars, not only whitespace."""
    if not text or not text.strip():
        return False, "empty or whitespace-only"
    if len(text) > MAX_CHARS:
        return False, "over %d characters" % MAX_CHARS
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "not UTF-8"
    if "\n" in text or "\r" in text:
        return False, "must be a single line"
    return True, "ok"


def main():
    ok, reason = validate(LINE)
    if not ok:
        print("gate check failed: %s" % reason, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("round-trip check failed: file differs from the line",
              file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
