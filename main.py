"""Works on My Machine: one-line AI excuse, chosen from 24 candidates.

Revision: the first draft only had the 3:12 a.m. timestamp. This version
stacks three exact details (47 tabs, Python 3.9, final_v9_REAL.py) so the
scene is concrete before the punchline turns the README into a witness
statement, and adds a gate guard so nothing outside 1-280 chars can emit.
"""

import os

ENTRY = (
    "I tested it once, at 3:12 a.m., on a laptop with 47 tabs open, "
    "Python 3.9, and a file named final_v9_REAL.py — the README isn't "
    "lazy, it's a witness statement."
)

assert 1 <= len(ENTRY) <= 280, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
