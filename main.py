"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the wallet mood of the day.

Chosen emoji: U+1F4B8 MONEY WITH WINGS (💸).

Why: it is the single most iconic broke-wallet emoji in trader culture --
money literally flying out of the wallet. It needs zero interpretation: every
trader reads it in half a second as "my money is gone". It is funny because
it is the exact gag every broke trader has lived, and painfully accurate
because that is precisely what a bleeding wallet looks like today: cash with
wings, headed somewhere that is not back here.
"""

import os

EMOJI = "\U0001F4B8"  # 💸 MONEY WITH WINGS

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
