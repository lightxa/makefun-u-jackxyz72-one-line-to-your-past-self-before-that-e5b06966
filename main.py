"""One Line to Your Past Self Before That Trade.

Writes exactly one message to /output/entry.txt: a warning to the
entrant's past self, moments before one specific trade. Pure stdlib,
deterministic, no network.
"""

import os

ENTRY = (
    "You, 2:14 a.m., thumb over Buy on a 25x DOGE long at $0.41 with your last $800,\n"
    "the funding fee already chewing your rent money,\n"
    "the chart screaming green because a spacesuit avatar promised a dollar \u2014\n"
    "it dumps to $0.29 before breakfast and liquidates you.\n"
    "Put the phone down."
)


def main() -> None:
    """Write the entry text to /output/entry.txt, gated to 1-280 chars."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
