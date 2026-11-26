#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one razor-sharp excuse for skipping a pointless meeting to
/output/entry.txt. Deterministic: the same entry, byte for byte, on
every run.
"""

import os

ENTRY = (
    "Sorry, I'm already in a meeting about this meeting \u2014 and the "
    "minutes confirm I don't need to be at either one."
)


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 200 characters, not only white space.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp, 0o644)
    os.replace(tmp, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
