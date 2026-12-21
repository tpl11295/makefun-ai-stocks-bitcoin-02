"""One-line prediction for the make.fun bounty
'AI Stocks or Bitcoin: One Line, One Year Out'.

Writes the entry line (180 characters, at the bounty gate) to
/output/entry.txt.
"""

import os

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: Nvidia sells the "
    "shovels before anyone finds gold \u2014 Bitcoin is the gold-rush bet, "
    "AI stocks are the toll road every prospector pays."
)


def main():
    # Bounty gate: the line must be 180 characters or fewer. Fail loudly
    # instead of submitting an over-long line.
    assert len(LINE) <= 180, f"line is {len(LINE)} chars, over the 180 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
