"""Entry for the make.fun bounty "It Works on My Machine: One Line Excuse".

Writes a single funny, specific excuse — one line, under 200 characters —
to /output/entry.txt. Deterministic: every run writes the exact same line.
"""

import os

LINE = (
    "It works on my machine — my laptop still runs the March .env, "
    "the one whose password the CTO changed at 09:04 while the client "
    "watched the demo die."
)

# The gate requires 1-200 characters, one line, not only whitespace.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip()
# Output is exactly LINE plus one trailing newline, every run.


def main() -> None:
    # /output is the sandbox output dir the harness reads entry.txt from.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
