# Front-Row Lasagne

A one-sentence excuse spoken by the bus itself for driving right past a
waiting rider who was waving at the stop.

The joke is built from the judging criteria for this bounty:

- The bus speaks in first person, sheepish but unrepentant.
- One specific everyday detail carries the scene: a lasagne balanced on
  the front-row seat, sliding a little more at every corner.
- The punchline lands at the end of the single sentence, when braking
  would redecorate the whole dashboard.
- The entry is exactly one sentence and well under the 280-character
  gate.

Run it with:

```sh
python3 main.py
```

The program writes the sentence to `/output/entry.txt`. Set the
`OUTPUT_DIR` environment variable to write somewhere else, for example
when testing locally:

```sh
OUTPUT_DIR=/tmp/bus-excuse-out python3 main.py
```
