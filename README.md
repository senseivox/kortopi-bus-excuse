# Front-Row Lasagne

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/senseivox/kortopi-bus-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/senseivox/kortopi-bus-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

Entri bounty teks make.fun untuk kompetisi
`u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64`.

Program ini menulis satu kalimat alasan — diucapkan oleh bus itu
sendiri — kenapa ia melewati halte saat penumpang melambai, ke
`/output/entry.txt`.

Kriteria yang dipenuhi:

- Tepat satu kalimat (170 karakter, dalam gate 1–280 karakter UTF-8).
- Suara bus sebagai pencerita yang membuat alasan.
- Suara komik berkarakter dengan punchline di akhir kalimat
  ("redecorated my whole dashboard").
- Satu detail keseharian spesifik: lasagne yang seimbang di kursi
  baris depan dan baru berhenti bergeser.

## Menjalankan

```bash
python3 main.py
```

Secara default hasil ditulis ke `/output/entry.txt`.

## Tes lokal

```bash
OUTPUT_DIR=/tmp/bus-excuse-out2 python3 main.py
cat /tmp/bus-excuse-out2/entry.txt
```
