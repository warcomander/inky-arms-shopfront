"""Inky Arms, No. 8 — a stationery shop whose building is the octopus.

The portrait shopfront (600 by 800) is painted with an image model; the
shop name and the door number are then set crisply onto the sign board
and the round plaque so both stay legible at thumbnail size. Eight arms,
number eight: the pen, the envelope and the ink bottle say what is sold
before a word is read. This program writes that picture to
/output/entry.png, byte for byte, on every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "shopfront.jpg")
GATE_BYTES = 1_048_576  # the picture gate: a whole JPEG of at most 1 MiB


def main() -> None:
    size = os.path.getsize(PICTURE)
    if not 0 < size <= GATE_BYTES:
        raise SystemExit(f"shopfront.jpg is {size} bytes, outside the gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(PICTURE, "/output/entry.png")
    print(f"Inky Arms, No. 8: shopfront ({size} bytes) written to /output/entry.png")


if __name__ == "__main__":
    main()
