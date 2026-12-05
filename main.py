#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning the entrant wishes
they could send back to themselves moments before one specific trade — a 100x
long opened at 2:47 a.m. that liquidates four minutes later.

The line is assembled deterministically from its parts (no network, no input,
no randomness), so every run produces byte-identical output.
"""

import os

# --- The trade, as fixed facts -------------------------------------------
TRADE = {
    "leverage": 100,          # 100x long
    "opened_at": "2:47 a.m.",  # when the trade was opened
    "liquidated_at": "2:51",   # when it was liquidated
    "loss_usd": 800,          # dollars gone
}

# --- The line, assembled from its parts ----------------------------------
ADDRESS = "Future you here:"
SETUP = (
    f"the {TRADE['leverage']}x long you open at {TRADE['opened_at']} "
    f"gets liquidated at {TRADE['liquidated_at']}"
)
PUNCHLINE = (
    f"four minutes, ${TRADE['loss_usd']} gone, "
    "and the chart never even blinked."
)

LINE = f"{ADDRESS} {SETUP} \u2014 {PUNCHLINE}"


def main() -> None:
    # Self-check against the competition gate: one line, 1-280 chars.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
