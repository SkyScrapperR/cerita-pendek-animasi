#!/usr/bin/env python3
"""Entry for make.fun: "Cerita Pendek Terbaik untuk Animasi AI".

Writes one short story in Indonesian (739 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The story is written to be judged as a complete short story: one vivid
character (Pak Darmo, the man who mends the sky), a concrete visual
premise (a torn sky, a needle, thread of lightning), and a turn that
lands (he leaves the hole shaped like his late wife's smile unpatched).
"""

import os
import sys

STORY = (
    "Setiap fajar, Pak Darmo memanjat bukit dengan jarum sebesar tombak "
    "dan benang dari kilat. Langit di atas kampungnya sudah tua: robek "
    "di sana-sini, dan hujan bocor lewat lubang-lubangnya. Ia menambal "
    "satu demi satu, seperti dulu ia menambal baju anaknya.\n"
    "\n"
    "Suatu pagi, ia menemukan sobekan berbentuk senyum istrinya, Ratna, "
    "yang meninggal empat puluh tahun lalu. Dari balik sobekan itu, "
    "Ratna sedang menyiram bunga kenanga di taman yang tumbuh di atas "
    "awan.\n"
    "\n"
    "Pak Darmo menurunkan jarumnya. Ia tidak menambal lubang itu. Ia "
    "mengikatkan pita merah pada pergelangan tangannya, dan menyelipkan "
    "ujung lainnya ke dalam sobekan.\n"
    "\n"
    "Sejak hari itu, hujan tak pernah lagi bocor di atas atap rumahnya "
    "\u2014 karena dari sisi lain langit, ada yang menahannya."
)


def main() -> int:
    if not (1 <= len(STORY) <= 1000):
        print(f"story length {len(STORY)} out of range 1-1000", file=sys.stderr)
        return 1
    if STORY != STORY.strip():
        print("story has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the story, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    # Read back and verify: the file must hold exactly the story.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != STORY:
        print("entry.txt does not match the story after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
