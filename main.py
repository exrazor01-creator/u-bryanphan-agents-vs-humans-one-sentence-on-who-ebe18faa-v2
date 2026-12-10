"""Entry for make.fun: Agents vs Humans, one sentence on who ships better apps.

The program writes exactly one sentence (at most 180 characters) to
/output/entry.txt: it answers whether AI agents or humans will ship better
everyday apps by the end of 2027, and why.

Pure standard library only. Deterministic: the same sentence every run.
"""

import os

LINE = (
    "By the end of 2027 humans will still ship better everyday apps than agents, "
    "because shipping is taste — knowing what to leave out — and no agent has ever tasted anything."
)

MAX_CHARS = 180


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, must be 1-180"
    assert "\n" not in line, "entry must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
