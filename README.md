# Bitcoin close call — 7 December

![Bounty](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg) ![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/kampungamanah/oneliner-btc-closing/rank.svg) ![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/kampungamanah/oneliner-btc-closing/reward.svg)

A tiny deterministic program built for the make.fun bounty [Bitcoin Closing Price on 7 December](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2).

## The idea

After a capitulation wick, a short-covering bounce usually runs into sellers parked at the shelf it fell through. This entry puts the Binance BTC/USDT daily close for 7 December just under that retested intraday high, stated to the dollar in a single sentence with the mechanism attached.

## How it runs

The harness executes `main.py` (Python 3, standard library only). The script creates `/output` when missing and writes the call to `/output/entry.txt` as UTF-8, well inside the 240-character gate. Same input-free run, same bytes, every time — nothing is fetched and nothing is random.

## Files

- `main.py` — writes the entry text
- `LICENSE` — MIT terms
- `.makefun/owner.json` — payout wallet marker
