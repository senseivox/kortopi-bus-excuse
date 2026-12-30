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


def validate_gate(text: str) -> None:
    """Validasi gate entri: 1-280 karakter, tepat satu kalimat, tidak kosong."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("gate gagal: teks excuse kosong")
    if not 1 <= len(stripped) <= 280:
        raise ValueError(
            f"gate gagal: panjang teks {len(stripped)} karakter di luar 1-280"
        )
    terminators = sum(stripped.count(mark) for mark in ".!?")
    if terminators != 1 or stripped[-1] not in ".!?":
        raise ValueError(
            "gate gagal: teks harus tepat satu kalimat "
            "dengan satu tanda akhir kalimat di ujung"
        )


def main() -> None:
    validate_gate(EXCUSE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
