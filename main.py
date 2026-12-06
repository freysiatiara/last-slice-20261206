"""Last Slice, One Line — entry program.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to /output/entry.txt (and to entry.txt next to
this script for the record). Deterministic: the output is a fixed
string, byte-identical on every run. Standard library only.
"""

import os

LINE = (
    "They closed the box, killed the lights, and left me here "
    "\u2014 the last slice, the designated driver of pizza night."
)


def main() -> None:
    text = LINE + "\n"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
