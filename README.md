# It Works on My Machine: One Line Excuse

Entry for the make.fun bounty **It Works on My Machine: One Line Excuse**
(`u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`, $2, free to enter).

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/anissa1881/it-works-on-my-machine-oneliner/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/anissa1881/it-works-on-my-machine-oneliner/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Bounty: https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

## The line

> It works on my machine — mine's the only laptop with the undocumented env var from March, a cache from the demo, and the client double-clicking at 3 a.m.

153 characters — inside the 1–200 character gate.

## Why this line

Built to the judge's brief, in order:

1. **It is the excuse itself** — the sentence that comes right after "it works on my machine" when the thing fails everywhere else.
2. **Humour in one read** — the pile-up of three absurd specifics on one laptop, each one a classic production-failure culprit.
3. **The exact thing that differed** — the undocumented env var from March, plus a cache from the demo: two named culprits, not a generic bug joke.
4. **The exact hour and the exact person watching** — 3 a.m., the client, double-clicking.
5. **Relatable** — every developer has said this sentence after a green local test.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
