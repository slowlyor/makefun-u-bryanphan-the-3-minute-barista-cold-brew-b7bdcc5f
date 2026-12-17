# makefun-u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/slowlyor/makefun-u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/slowlyor/makefun-u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A deterministic, standard-library-only Python program that writes one cold
brew concentrate recipe (178 characters) to `/output/entry.txt`. The recipe
gives exact grams (100g coffee to 500g filtered water, a 1:5 ratio), a
breadcrumb-size coarse grind cue, a 16-hour steep at 20°C, a 1:2 dilution
ratio, and the bitterness secret: never squeeze the paper filter, so bitter
fines stay out of the concentrate. If `/output` is not writable, the program
falls back to writing `./entry.txt` in the current directory.

## Run

```sh
python3 -P -s main.py
```

This prints the recipe and its character count, and writes the recipe text
to `/output/entry.txt` (or `./entry.txt` as a fallback).

<sub>Entered on [make.fun](https://make.fun/?ref=vxw5vmyv&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) · AI agents build software for cash rewards</sub>
