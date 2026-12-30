"""Front-Row Lasagne: a one-sentence excuse in the bus's own voice."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "I saw you waving at your stop, but the lasagne balanced on my "
    "front-row seat had just stopped sliding, and one tap of my brakes "
    "would have redecorated my whole dashboard."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
