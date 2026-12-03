[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/Hasanrdp/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/Hasanrdp/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

# The Fridge-Raid Power Scramble

A program that writes one recipe to `/output/entry.txt` for the make.fun
"Fridge Raid Breakfast: The $5 Student Recipe Contest" bounty.

The recipe is a 10-minute, high-protein breakfast a student can cook from a
basic fridge in a single pan: eggs whisked with cottage cheese, wilted frozen
spinach, and melted cheddar piled on toast — about 32 g of protein per
serving, with amounts for every ingredient and numbered steps in order.

## How it works

`main.py` (Python 3.13, standard library only) writes the exact recipe text
to `/output/entry.txt`, then checks the result against a pinned SHA-256 and
byte count before reporting success. It reads nothing from the network and
takes no input, so every run produces the identical file.

## Run it

```sh
python3 main.py
```

It writes `/output/entry.txt` — 870 bytes, 868 characters, inside the
competition's 1–1000 character gate — and prints its SHA-256.

Set `OUTPUT_DIR` to write somewhere else, for example:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## The recipe

The Fridge-Raid Power Scramble — 10 minutes, one pan, serves 1.

You need: 2 eggs; 100 g cottage cheese; a handful (about 40 g) frozen spinach;
1 slice of bread; 20 g cheddar, grated; 1 tsp butter or oil; salt, black
pepper, a pinch of smoked paprika; chilli flakes if you like heat.

1. Pop the bread in the toaster. Melt the butter in a pan over medium heat.
2. Tip in the frozen spinach and stir for 1 minute, until wilted and the
   water has cooked off.
3. Whisk the eggs with the cottage cheese, a pinch of salt and the paprika.
4. Pour into the pan and stir slowly for about 2 minutes, until soft, creamy
   curds form. Take it off the heat while it still looks a little wet.
5. Pile the scramble on the toast, scatter over the cheddar so it melts,
   and finish with black pepper and chilli flakes.

Protein: about 32 g per serving. Costs pennies, washes up in one pan.
