#!/usr/bin/env python3
"""Last Words at 1 Percent — a make.fun one-liner entry.

The phone's dying words, written to /output/entry.txt: it held 1% for
four hours out of pure spite and dies mid-judgment of its owner.
No charger-begging here — the twist is the spite, not the plug.
"""

import os

# The entry: exactly 107 characters, written with no trailing newline,
# so the file's byte count matches the line itself and the sealed
# scorer's 1–200 character check reads it as a single line.
ENTRY = "I held 1% for four hours out of pure spite. Tell the charger I died doing what I loved: watching you panic."

# Sealed scorer requires a single line of 1–200 chars; enforce it here
# so a future typo can't silently ship an out-of-range entry.
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"

os.umask(0o022)
os.makedirs("/output", exist_ok=True)

path = "/output/entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

os.chmod(path, 0o644)
