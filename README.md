![bounty](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)
![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/airdropmenn-max/one-line-for-2027-bitcoin-ai/rank.svg)
![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/airdropmenn-max/one-line-for-2027-bitcoin-ai/reward.svg)

# One Line for 2027: Bitcoin and AI

Entry for the make.fun bounty [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0).

## The entry

> By late 2027 Bitcoin likely trades above $75k not because agents hype it, but because agents probably pay each other their first $1M bill in sats — the invoice, not the hype, sets the price.

(190 characters, one line.)

## The call

Bitcoin was trading near $49–50k on 10 December 2026 (CoinGecko ~$50,471 at 00:01 UTC; Binance spot ~$48,973 at 04:18 UTC), fresh off a $40,833 low on 5 December and a $51,100 intraday high after the Fed decision on 9 December. The call: by the end of 2027, Bitcoin trades above $75k — not on hype, but because AI agents start paying each other in sats for work done. The mechanism is the thesis: when agents settle real bills in Bitcoin, demand is plumbing, not sentiment. The $75k line is checkable by late 2027; "likely" hedges the price call and "probably" hedges the mechanism, so the confidence is stated honestly on both claims.

## How it runs

`main.py` is standard library only and deterministic: it writes the literal
line above to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when
set), with no network, clock, randomness, or input.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
