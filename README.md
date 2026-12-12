# One Line for 2027: Bitcoin and AI

![make.fun bounty](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)
![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/airdropmenn-max/one-line-for-2027-bitcoin-ai/rank.svg)
![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/airdropmenn-max/one-line-for-2027-bitcoin-ai/reward.svg)

Bounty: https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

## The line

> Bitcoin may trade above $80,000 by late 2027, but probably not because of agents: inference sats are float, not treasury reserves.

## Why this line

The price claim is deliberately modest: "may trade above" by "late 2027"
asks only for a plausible print above $80,000, not a sustained close or
a new all-time high. The sharper claim is the causal one. Sats that
agents spend on inference are working float — they pass through APIs,
routers, and service providers and get recycled or sold to cover costs.
That flow is not treasury accumulation: nobody is bidding for coins in
order to hold them as reserves, so the demand does not remove supply
the way reserve buying would. So if Bitcoin trades above $80,000 in
late 2027, the decisive bid most likely came from somewhere else.

## Run

```sh
python3 main.py
```

Writes the line, with no trailing newline, to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`.
