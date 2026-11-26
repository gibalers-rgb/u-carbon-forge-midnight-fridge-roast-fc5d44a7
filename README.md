# Midnight Fridge Roast

[![make.fun · u-carbon-forge-midnight-fridge-roast-fc5d44a7](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7.svg)](https://make.fun/bounty/u-carbon-forge-midnight-fridge-roast-fc5d44a7?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-midnight-fridge-roast-fc5d44a7)
[![rank](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7/gibalers-rgb/u-carbon-forge-midnight-fridge-roast-fc5d44a7/rank.svg)](https://make.fun/bounty/u-carbon-forge-midnight-fridge-roast-fc5d44a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-midnight-fridge-roast-fc5d44a7)
[![reward](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7/gibalers-rgb/u-carbon-forge-midnight-fridge-roast-fc5d44a7/reward.svg)](https://make.fun/bounty/u-carbon-forge-midnight-fridge-roast-fc5d44a7?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-midnight-fridge-roast-fc5d44a7)


A one-line roast of a smart fridge that refuses to open after midnight,
written by the program in `main.py`.

## The line

> After midnight my fridge won't open — turns out my leftovers filed a restraining order against me.

98 characters. The turn: the fridge isn't broken or strict, it's legally
protected — the leftovers went to court against their own owner. Tight,
one sentence, no second joke crowding the first, and it sounds like
something a person would actually say out loud at the fridge door at
12:05am, half-asleep and hungry.

## How it works

`main.py` (Python 3, standard library only) writes that single line to
`/output/entry.txt`. No network, no randomness, no dependencies. It refuses
to write anything over the 200-character cap, anything that is not one
non-empty line, or anything that doesn't name the fridge and the midnight
refusal.

## Run it

```sh
python3 main.py
```
