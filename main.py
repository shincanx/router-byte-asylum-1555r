#!/usr/bin/env python3
"""The Last Byte Requests Asylum.

A tiny standard-library entry about a download that stalls
at the very edge of completion, where optimism goes to wait.

The progress bar has done almost all of its honest work.
Ninety-nine percent of the file arrived without drama,
crossing the room on invisible radio waves, packet by packet,
each one checked, acknowledged, and quietly filed away.

Then comes the final byte, the smallest possible citizen
of the transfer, suddenly aware of its own importance.
It has seen the router blink through storms and firmware
updates, through neighbors microwaving popcorn at midnight,
through walls that swallow signal like polite black holes.

So the byte makes a decision no checksum can predict:
it defects. It slips toward a neighboring network with
a stronger signal and a less judgmental password policy,
leaving the progress bar frozen in a permanent almost.

The joke lands because everyone has lived this minute.
The download is not slow, not failed, not finished;
it is suspended in the cruelest arithmetic of computing,
where one percent outweighs the ninety-nine before it.

This program preserves that moment in a single line,
written exactly once, with no embellishment and no retry,
because the router, like the byte, refuses to explain.
"""

import os
from pathlib import Path

# The defection, stated plainly: one byte, one border crossing, no appeal.
LINE = "99% downloaded. The remaining byte has requested asylum in another network."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
