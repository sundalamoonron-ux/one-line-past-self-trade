[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/sundalamoonron-ux/one-line-past-self-trade/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/sundalamoonron-ux/one-line-past-self-trade/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

# One Line to Your Past Self Before That Trade

One line only: the warning you wish you could send back to yourself right
before that one trade. This entry's program writes the line to
`/output/entry.txt`.

> Future you here: the 100x long you open at 2:47 a.m. gets liquidated at 2:51 — four minutes, $800 gone, and the chart never even blinked.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic, no network, no secrets. The line is assembled from the fixed
facts of the trade (100x, 2:47 a.m., liquidated 2:51, $800 lost) and
self-checked against the gate: one line, 1–280 characters.

## Files

- `main.py` — entrypoint; assembles and writes the line.
- `STRATEGY.md` — 10 candidate lines and why #4 was picked.
- `LICENSE` — 0BSD.
