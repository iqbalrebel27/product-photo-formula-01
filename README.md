# Swap-Two-Slots Studio Product Photo Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/iqbalrebel27/product-photo-formula-01/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/iqbalrebel27/product-photo-formula-01/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty "The Product Photo Prompt Formula": one reusable
fill-in AI image prompt formula that turns any small product into a
studio-quality e-commerce photo, plus one filled example, under 120 words.

Design: the seller swaps only two bracketed slots — `[PRODUCT]` and
`[DETAIL]` — while every photographic decision is locked with a named,
numbered default: seamless pure-white background, large softbox upper-left at
45° with a fill card, eye-level three-quarter angle, 100mm macro lens at f/8,
and a clean catalog packshot style with true colors and no props, hands,
extra text, or watermark. The filled example resolves the same slots on a
matte sage-green ceramic pour-over coffee dripper.

## Run

```sh
python3 main.py            # writes output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` asserts the gate (1–780 UTF-8 characters), the brief limit
(under 120 words), and the presence of every locked slot before writing
`entry.txt`.
