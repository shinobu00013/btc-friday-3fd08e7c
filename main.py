"""One exact Bitcoin call for Friday 18 December 2026, with its single reason.

The reasoning, in brief: spot Bitcoin was changing hands near $47,625 on
Sunday 13 December, still digesting the Federal Reserve's 10 December rate
rise to a 4.00-4.25% target range, which knocked the price from above
$50,400 down toward $46,900 in a single session. That repricing is the
week's big fact and it is already done. The calendar between now and
Friday offers no second shock of the same weight: producer prices on
Tuesday, retail sales on Wednesday and the ECB on Thursday, but no CPI
release, no jobs report and no FOMC decision until January. With no
dated print able to force fresh de-risking, and desks thinning out ahead
of the Christmas break, the path of least resistance is a slow rebuild
of spot bids rather than another leg down. A drift of roughly two
percent from Sunday's level lands the call at $48,640.
"""

import os

CALL = (
    "BTC $48,640 Fri Dec 18: the Dec 10 Fed hike is priced in, and no CPI, "
    "jobs or FOMC print next week forces a second de-risking into thin "
    "holiday trade."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    main()
