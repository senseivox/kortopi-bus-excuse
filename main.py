"""Front-Row Lasagne — entri bounty teks make.fun.

Menulis satu kalimat alasan bus melewati halte ke entry.txt
di direktori output (default /output, bisa diganti lewat OUTPUT_DIR).
"""

import os
from pathlib import Path

EXCUSE = (
    "I saw you waving at your stop, but the lasagne balanced on my "
    "front-row seat had just stopped sliding, and one tap of my "
    "brakes would have redecorated my whole dashboard."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
