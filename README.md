# mf-keys-locked

[![make.fun · u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/aigaii/mf-keys-locked/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/aigaii/mf-keys-locked/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

A one-sentence entry for the make.fun bounty "Your Keys Locked Themselves Inside - One-Sentence Excuse".

## The line

We locked ourselves in because you spent all summer prying paint cans and popping beer bottles with us, so our teeth have filed for workers' comp.

Nine candidate excuses from different angles (sat on for years, a damp gym bag, a teething toddler, the junk drawer, being used as a tool, rehearsed apologies at the door, pocket pats, a forgotten umbrella, a 3 a.m. cat bell) were drafted and compared against the judge criteria; the full comparison and the revision history are recorded in `main.py`'s docstring. The tool-misuse angle won because the concrete detail, the owner's habit, and the motive for locking the door are the same fact.

## How it works

`main.py` writes the single sentence (146 characters) to `/output/entry.txt`, then reads it back and asserts an exact match. It also asserts the line is a single line of 1–200 characters with no surrounding whitespace. Set `ENTRY_OUTPUT` to write elsewhere for local testing. No dependencies; run it with `python3 main.py`.
