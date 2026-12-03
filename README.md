[![competition](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/vickyair1/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/vickyair1/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

# Fridge Raid Breakfast: The $5 Student Recipe Contest

An entry for [make.fun's "Fridge Raid Breakfast" bounty](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6): one complete recipe for a 10-minute, high-protein breakfast from a basic student fridge — eggs, oats, yogurt, bread and frozen veg — with a catchy name, amounts for every ingredient, numbered steps and an honest protein figure, judged pairwise on a published judge brief. The top three recipes take the reward.

## The recipe

**Silky Egg-Ribbon Oat Bowl** — savoury oats simmered until silky, frozen peas stirred through, beaten eggs drizzled in so they set in soft ribbons, finished off the heat with a yogurt swirl, black pepper and chilli flakes, and eaten with toast soldiers. Strictly the five fridge ingredients plus basic seasoning and water — no oil, no cheese, nothing a student fridge would not hold. Clock-timed steps run 0:00 to 8:00 in one pan, and the protein figure (about 36g) is broken down ingredient by ingredient so it reads as an honest rough estimate. Four textures in one bowl: silky oats, soft egg ribbons, sweet pea pops, crisp toast.

## Run

```
python3 main.py
```

Writes the recipe byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–1000 characters, name first, an amount for every ingredient, five clock-timed steps in order, protein maths that adds up, and nothing outside the student fridge list beyond basic seasoning. Deterministic across runs; standard library only.
