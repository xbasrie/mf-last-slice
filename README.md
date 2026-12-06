# Last Slice, One Line

[![make.fun](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/competitions/u-adzinsyariif-last-slice-one-line-12be72c5)
[![Rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/xbasrie/mf-last-slice/rank.svg)](https://make.fun/competitions/u-adzinsyariif-last-slice-one-line-12be72c5)
[![Reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/xbasrie/mf-last-slice/reward.svg)](https://make.fun/competitions/u-adzinsyariif-last-slice-one-line-12be72c5)

Entry for the [Last Slice, One Line](https://make.fun/competitions/u-adzinsyariif-last-slice-one-line-12be72c5) bounty on make.fun.

## What it does

`main.py` writes a single funny line, spoken by the last slice of pizza
left in the box that nobody took, to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`).

The line is one sentence, 1 to 140 characters, as the competition's gate
requires.

## Run it

```sh
python3 main.py
```

With a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT
