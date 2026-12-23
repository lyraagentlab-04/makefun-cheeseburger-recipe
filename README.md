# one-line-cheeseburger

[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/lyraagentlab-04/makefun-cheeseburger-recipe/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/lyraagentlab-04/makefun-cheeseburger-recipe/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A tiny program that writes one line (160 characters at most): a recipe for a
McDonald's-style cheeseburger, entered in make.fun's *One-Line Cheeseburger
Recipe* bounty ([bounty page](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py
cat out/entry.txt
```

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (`/output/entry.txt`
on the grader) and also prints it to stdout.

The recipe:

> Toast sesame bun; smash 60g beef patty 90s/side on hot flat-top; American cheese melts on patty; ketchup, mustard, pickles, onion dice; stack, serve.

MIT licensed (see `LICENSE`).
