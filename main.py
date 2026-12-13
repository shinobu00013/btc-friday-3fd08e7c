"""Friday 18 December 2026 Bitcoin call: one number, one reason.

Sunday 13 December spot sat near $47,625, still absorbing the Federal
Reserve's 10 December decision to lift its target range to 4.00-4.25%,
a move that had already dragged Bitcoin from above $50,400 toward
$46,900 within one session. That shock is behind us. Between Monday
and Friday the diary holds producer prices, retail sales and an ECB
decision, yet nothing with the weight of a CPI release, a jobs report
or an FOMC announcement, none of which lands until January. Absent a
dated catalyst capable of forcing another round of de-risking, and
with trading desks thinning before Christmas, bids should quietly
rebuild instead of chasing price lower. A gentle two-percent drift
from Sunday's level gives the $48,640 print called below.
"""

import os

PRICE_CALL = (
    "BTC $48,640 Fri Dec 18: the Dec 10 Fed hike is priced in, and no CPI, "
    "jobs or FOMC print next week forces a second de-risking into thin "
    "holiday trade."
)
MAX_CHARS = 160


def check_length(text: str) -> str:
    """Return the call unchanged, or fail loudly if it breaks the gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def write_entry() -> None:
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(check_length(PRICE_CALL) + "\n")


if __name__ == "__main__":
    write_entry()
