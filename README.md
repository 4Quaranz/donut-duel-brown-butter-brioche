# Donut Duel: Brown-Butter Brioche Donuts with Maple Glaze

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/4Quaranz/donut-duel-brown-butter-brioche/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/4Quaranz/donut-duel-brown-butter-brioche/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

One complete donut recipe I would bet my reputation on, built for make.fun's **Donut Duel: Recipes Go Head to Head** bounty ($2, winner takes all). The program writes the recipe to `/output/entry.txt` — exact amounts, a step-by-step method with times and temperatures, and a maple-brown sugar glaze, written so a beginner can cook from it tonight.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (1-1000 characters, deterministic)
```

## The recipe

A brown-butter brioche dough on baker's percentages for 500 g bread flour: milk 32%, sugar 12%, salt 1.6%, instant yeast 1.4%, egg 20%, brown butter 16%. Bulk proof 60-75 minutes at 26-28 C until doubled, final proof 30-40 minutes, fried at 175 C for 60-75 seconds per side. Yields 12 donuts, dipped in a warm maple, brown sugar and butter glaze with toasted pecans.

## Layout

- `main.py` — the entry program (Python 3.13, standard library only)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for the entry
