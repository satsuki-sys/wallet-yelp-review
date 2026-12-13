"""Your Wallet's One-Line Yelp Review of Your Spending.

Entry for the make.fun bounty of the same name. The reviewer is the
wallet itself: five years into the job, fond of its owner, and very
tired of watching him spend. Running this module writes the wallet's
one-line Yelp-style review to /output/entry.txt.
"""

import os

# The review. One star, because the wallet has seen things: a cloud
# plan renewed for years to store photographs of receipts, a 2 a.m.
# air fryer, and tipping habits that treat rent as a suggestion.
ENTRY = (
    "★☆☆☆☆ Five years with this man: a $24/month cloud plan storing "
    "photos of receipts, a $189 air fryer at 2 a.m., and tipping like "
    "rent is optional; exhausted, still fond, do not recommend."
)


def main() -> None:
    """Write the wallet's review as a single line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
