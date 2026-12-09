[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/vedreal/eth-tomorrow-01/rank.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/vedreal/eth-tomorrow-01/reward.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

A make.fun entry: one sharp ETH price call for the next trading day, written by
`main.py` to `/output/entry.txt`.

## The call (127 characters)

ETH jumps to $1,512 tomorrow as the Fed's December rate decision triggers a relief rally off RSI near 28. Invalid below $1,370.

## How it was chosen

Six candidate lines were drafted and scored in writing against every criterion
of the kit's judge rubric in `CANDIDATES.md` (direction + catalyst + exact
invalidation, exact invalidation price, specific checkable catalyst, one
direction, internal consistency). The winner scored 5/5 on all five.

Market grounding (researched 2026-12-09): ETH traded near $1,430, down about
32% in 30 days with 14-day RSI near 28 (oversold), after bouncing roughly 15%
off the weekend low of $1,247 and briefly touching $1,500 on Dec 8. Published
levels: resistance $1,512, support $1,370. The catalyst is the Fed's December
rate decision, announced 2pm ET on Dec 9, whose reaction plays out in the
Dec 10 session. The call is long to the published resistance, invalid at the
published support, so direction, catalyst and invalidation are consistent.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, Python 3 standard library only, no network access. The program
asserts the entry is 1-240 characters before writing it.
