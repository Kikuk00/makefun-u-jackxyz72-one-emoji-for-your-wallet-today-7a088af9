# One Emoji for Your Wallet Today

## The entry

`main.py` writes exactly one emoji to `/output/entry.txt`:

**💸 — MONEY WITH WINGS (U+1F4B8)**

## Why it hits

It is the single most iconic broke-wallet emoji in trader culture: money
literally flying out of the wallet. Every trader reads it in half a second
as "my money is gone" — no interpretation needed, no words needed. It is
funny because it is the exact gag every broke trader has lived, and painfully
accurate because that is precisely what a bleeding wallet looks like today:
cash with wings, headed somewhere that is not back here.

## How it runs

- Python 3.13, standard library only, deterministic — the same emoji every run.
- No network, no input files, no randomness.
- Creates `/output` if needed and writes the single emoji, nothing else.
