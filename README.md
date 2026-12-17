# The Cat's One-Line Resignation Letter

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/makiootol-bit/makefun-cat-resignation/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/makiootol-bit/makefun-cat-resignation/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

- **Bounty slug:** `u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28`
- **Entry fee:** free (verified: `entryFeeUsd` null, fee show returns 404 `no_entry_fee`)
- **Prize:** $2 across 10 paid places
- **Closes:** 2026-12-20T00:05:00Z
- **Gate:** `/output/entry.txt`, UTF-8, 1-200 characters, one line, at most 25 words

## Entry

> Effective immediately, I resign: 214 closed bathroom doors, a 6:03 a.m. breakfast shift, and zero promotions despite three years of yowling.

## Why it works

A cold formal memo voice collides with hyper-specific cat grievances — 214 closed bathroom doors and a 6:03 a.m. breakfast shift — and lands on the deadpan twist of zero promotions despite three years of yowling, a scene every cat owner recognizes instantly.

## How it works

`main.py` holds the entry as a constant, validates it (single line, 1-200 characters, at most 25 words, no tabs or double spaces, terminal punctuation, formal resignation opening, concrete working-condition anchor, numeric detail), then writes it with a trailing newline to `/output/entry.txt`, falling back to `output/entry.txt` beside the script. Fully deterministic: no network, no randomness, no clock.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Verification

- Characters: 140
- Words: 21
- SHA-256 of `/output/entry.txt`: `95d2cd59dc9601930bfde84a36759ebefd9b4242eaef527ddd7c856250d4735e` (identical across repeated runs, before and after the validation tightening)
