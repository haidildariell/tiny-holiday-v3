#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — entry generator.

Writes the holiday line to the grader output directory first
(MAKEFUN_OUTPUT_DIR, else /output), then best-effort locally.
"""
import os

NAME = "Ottoline's Second Spoon at 6:06"
CELEBRATION = (
    "Set a place for nobody, tell the empty chair your worst news first"
    "\u2014by dessert it has carried half."
)
ENTRY = f"{NAME}: {CELEBRATION}"


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
