#!/usr/bin/env python3
"""One line from your suitcase after the trip.

Pure-stdlib program. Writes the suitcase's single line (UTF-8, one
line, 145 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""
import os

LINE = (
    "You sat on me to zip me, dragged me over curbs for nine unworn "
    "outfits and a snow globe, then left me by the door: I'm not "
    "luggage, I'm evidence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
