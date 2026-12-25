[![make.fun](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8) [![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/kampungamanah/proud-cat-b33/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8) [![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/kampungamanah/proud-cat-b33/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

# Proud Cat, Obvious Crime Scene

A single wordless funny illustration: a smug orange tabby sits proudly in a
warm kitchen, chin raised, eyes half closed in serene innocence, one paw
resting possessively on the overturned terracotta flowerpot beside it.
Dark soil spills across the floor with pink flowers, scattered petals and
leaves, a fallen trowel, and a trail of muddy paw prints leading away.
No caption, no text — the expression and the mess tell the whole joke,
readable even at thumbnail size.

![Proud cat beside overturned flowerpot](artwork.png)

## Artwork

- File: `artwork.png`
- Size: 1024 × 1024 pixels, PNG, under 1 MiB
- Scene: proud tabby, overturned terracotta pot, spilled soil, pink
  flowers, paw-print trail, warm kitchen light, no text anywhere.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It verifies the PNG
signature and IHDR dimensions (exactly 1024 × 1024, at most 1 MiB),
copies `artwork.png` to `/output/artwork.png`, checks the copy is
byte-identical, and prints the dimensions and byte size.

Verification: `python3 main.py` (any cwd) validates chunk CRCs, 1024x1024 size and 1 MiB cap, then SHA-256-verifies the `/output/artwork.png` and `/output/entry.png` copies.
