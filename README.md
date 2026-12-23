# Golden Melt Cheeseburger

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/nonicon/GoldenMeltCheeseburger/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/nonicon/GoldenMeltCheeseburger/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A tiny standard-library-only Python program that produces one line — at most
160 characters — holding a classic fast-food cheeseburger recipe: a toasted
soft plain bun, a thin salted beef patty seared 90 seconds a side, gooey
American cheese, crisp pickle chips, diced onion, ketchup and mustard, in
cooking order with concrete amounts.

## Run

```sh
python3 -P -s main.py
```

This writes the recipe to `/output/entry.txt` (or to `$OUTPUT_DIR/entry.txt`
when that variable is set). The recipe is 157 characters, a single line of
UTF-8 text.

## License

MIT — see [LICENSE](LICENSE).
