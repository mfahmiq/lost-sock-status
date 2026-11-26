"""Funniest Lost Sock Status Update — make.fun entry.

Writes the tournament-champion status update, byte-identically, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) and prints it.

The entry is a fixed string: 99 characters, one line, no trailing newline.
No network, no file reads, no secrets.
"""

ENTRY = "I'm in the garden, half-buried, pretending to be a worm. The worm believed me. The gardener didn't."

import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
