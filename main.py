#!/usr/bin/env python3
"""Entry untuk make.fun 'One-Line Cheeseburger Recipe'.

Menulis SATU baris (<=160 karakter) berisi resep cheeseburger ala McDonald's
ke /output/entry.txt (atau $MAKEFUN_OUTPUT_DIR/entry.txt di luar grader),
sekaligus mencetaknya ke stdout. Stdlib saja, offline, deterministik.
"""
import os
import sys

RECIPE = (
    "Toast sesame bun; smash 60g beef patty 90s/side on hot flat-top; "
    "American cheese melts on patty; ketchup, mustard, pickles, onion dice; "
    "stack, serve."
)


def main():
    line = " ".join(RECIPE.split())
    assert 1 <= len(line) <= 160, len(line)

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(line)
    except OSError:
        # di luar grader tanpa /output yang bisa ditulis: tetap cetak ke stdout
        pass
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
