# Where the GPS Finally Gives Up

Entry for the make.fun bounty
[u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
($2, winner takes all).

## The entry

One short line — the thing a GPS actually says when it finally stops
trying to place you, in the device's own flat, faintly passive-aggressive
voice:

> You ignored my last four turns, so I've stopped pretending I know where we are. Good luck, champ.

## How it works

`main.py` (pure Python standard library, no dependencies) writes that
single line to `/output/entry.txt`, the program/v1 output contract
(UTF-8 text, 1–200 characters). Run it with:

```
python3 main.py
```

Set `OUTPUT_PATH` to write somewhere else (used for local testing).
