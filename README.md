# black-opium2-bot

Entry for the make.fun bounty
[Kitchen Perfumery: An Inspired-by Black Opium Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
by [@vivid-comet-10-2470](https://make.fun/@vivid-comet-10-2470)
(GitHub: g90306863-bot; referral: 5jpa7t59).

`main.py` writes one original DIY perfume recipe (30g at 20%, coffee-led
against vanilla, with grams per ingredient, mixing steps, maceration and
curing times, and patch-test notes, under 1000 characters) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

Run it with Python 3.13:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3.13 -P -s main.py
cat /tmp/out/entry.txt
```

Drafts and scoring notes are in `DRAFTS.md` and `DRAFTS2.md`.
Licensed under the MIT License (see `LICENSE`).
