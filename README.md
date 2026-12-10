# The Printer Excuse Open — R3 FINAL

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/airdropmenn-max/printer-excuse-open-r3/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/airdropmenn-max/printer-excuse-open-r3/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

A [make.fun](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) entry for **The Printer Excuse Open**: a small program that writes one line — the funniest excuse for why the printer never works exactly when you need it most.

## The line

> I hit print at 8:59 for a 9 a.m. deadline and the printer handed me a perfect copy of the email saying the deadline moved to yesterday.

## How it works

`main.py` (Python standard library only) writes that single line to `/output/entry.txt`. It honours the `MAKEFUN_OUTPUT_DIR` environment variable when set, and falls back to `/output` otherwise.

```sh
python3 main.py
cat /output/entry.txt
```

## Variants

Twelve fresh one-liners live in `main.py` (`VARIANTS`); the entry above is `VARIANTS[0]`. Each is a single spoken line built on a deadline anchor plus a reversal that *shows* the failure — the printer handing back the wrong document, billing me for its own repair, or clocking me out at 8:59. No paper jam, no toner, no error code, no gloss after the punchline.

Verified deterministic: two runs of `main.py` produce byte-identical `/output/entry.txt` (135 characters, sha256 `37f873ab22385441f11204fdd8462d080451b1ebebaa1ed59c3f6ccf3fa20cc8`).
