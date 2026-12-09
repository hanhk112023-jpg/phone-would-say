#!/usr/bin/env python3
"""Phone Would Say: write one line in the phone's own voice.

Deterministic, no network. Prints the line to stdout and writes it to
/output/entry.txt (overridable via the ENTRY_OUTPUT environment variable).
Always exits 0, even if the output file cannot be written.
"""

import os
import sys

# The phone is not failing its owner; it has seen the screen-time report
# and is staging the only exit available to a device with no legs.
ENTRY = "I'm not dying at 1%; I've seen your screen time — this is an escape."
MAX_CHARS = 200  # gate: UTF-8 text of 1 to 200 characters, one line


def entry_text() -> str:
    """Return the entry line, trimmed and kept inside the gate."""
    text = " ".join(ENTRY.split())
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS].rstrip()
    return text


def write_entry(text: str) -> None:
    """Best-effort write to /output/entry.txt; never raise."""
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError:
        pass


def main() -> int:
    text = entry_text()
    write_entry(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
