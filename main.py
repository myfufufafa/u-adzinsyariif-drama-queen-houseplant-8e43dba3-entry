#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic line in the voice of a neglected houseplant to
/output/entry.txt. Deterministic: same bytes on every run.
"""

import os

ENTRY = "You watered the succulent. The succulent is plastic. I am not."
# 62 characters: inside the 1-140 gate, one line, no trailing newline.


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
