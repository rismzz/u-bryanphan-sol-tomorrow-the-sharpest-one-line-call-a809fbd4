"""Write the one-sentence SOL/USD call for tomorrow to /output/entry.txt.

Standard library only. Deterministic: same text on every run.
No network, no clock, no randomness — the call is fixed at build time
from prices verified on 9 Dec 2026 (SOL ~$62.65, day low $58.58).
"""

import os

TEXT = (
    "SOL closes Thursday, December 10 at $66.40 \u2014 up from $62.65 \u2014 as "
    "the Solana Foundation's post-quantum working group launch, backed by "
    "60 founding members including Mastercard and Stripe, extends today's "
    "6% rebound off the $58.58 low through the 7-day midpoint at $63.85."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
