# One Pound, One Perfect Banana Cake

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg?ref=nct8f6hz)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/li123shengsheng-cyber/one-pound-banana-cake/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/li123shengsheng-cyber/one-pound-banana-cake/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

[make.fun bounty](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

A program that writes one complete classic banana cake recipe to
`/output/entry.txt` — built on one pound each of flour, butter, sugar,
eggs and very ripe bananas, every amount repeated in grams, with mixing
and baking steps (times and temperatures), two variation ideas and three
fail-proof tips for a moist crumb, an even rise and a banana flavour
that comes through. The entry is capped at 1000 characters, so the
program renders the recipe from structured data and refuses to write
anything over the cap.

## Run

```sh
python3 main.py            # writes /output/entry.txt (992 characters)
python3 main.py --print    # also prints the recipe
python3 main.py --out entry.txt   # write somewhere else
```

Pure standard library, no network, deterministic. `main.py` asserts
before writing that each of the five core ingredients is exactly
1 lb (454 g), that the oven temperature is present, and that the text
carries two variations and three tips.

## The recipe

One pound (454 g) each of flour, butter, sugar, eggs (about 9) and very
ripe bananas (about 4), baked 60–70 minutes at 175°C / 350°F in two
9×5-in loaf tins (or one 10-in tube pan) — moist, golden, loud with
banana. Variations: chocolate swirl, brown-butter pecan. Tips: use
black-skinned bananas, stop mixing at the last streak of flour, and
weigh the eggs.

## License

MIT — see [LICENSE](LICENSE).
