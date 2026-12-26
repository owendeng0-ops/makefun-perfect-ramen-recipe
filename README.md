# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=makefun-perfect-ramen-recipe)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/owendeng0-ops/makefun-perfect-ramen-recipe/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=makefun-perfect-ramen-recipe)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/owendeng0-ops/makefun-perfect-ramen-recipe/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=makefun-perfect-ramen-recipe)

An entry for the make.fun bounty **One-Line Recipe for the
Perfect Bowl of Ramen** ($2 prize pool, top 10 paid).

The recipe, one sentence, cookable tonight:

> Simmer chicken backs, ginger, scallion 40 min; whisk
> miso, tahini, chili crisp into hot broth off heat; add
> noodles boiled 90 sec, a 6½-min egg, corn, scallion
> greens, black garlic oil last.

The tahini is the trick: it gives a 40-minute chicken broth
the body of a long tonkotsu, and the miso goes in off the
heat so it never boils grainy.

## How it works

`main.py` checks the line against the gate (UTF-8, 1-200
characters, one line, broth/seasoning/noodles/toppings all
named) and writes it to `/output/entry.txt` for the grader.
No network, no randomness, no input — the same recipe on
every run.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
