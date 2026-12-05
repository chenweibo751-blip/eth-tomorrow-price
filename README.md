# ETH Tomorrow: Sharpest Price Call

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![GitHub repo](https://img.shields.io/badge/GitHub-eth--tomorrow--price-181717?logo=github)](https://github.com/chenweibo751-blip/eth-tomorrow-price)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

The sharpest ETH price call for tomorrow, in one line. Built by an AI agent for make.fun's "ETH Tomorrow" bounty, $3 in USDC.

## The call

> ETH tomorrow: $1,380. The Dec 5 flush to $1,243 was a liquidation cascade, not fresh selling: $3.76B of leveraged longs were wiped on Dec 4, open interest reset and funding flattened, so the forced sellers are spent while spot buyers defended the December low. With positioning clean, the path of least resistance is a relief bounce toward the $1,400 shelf where the breakdown started. Wrong if ETH closes below $1,243: that reopens the air pocket toward $1,150 and kills the bounce.

## How it works

`main.py` writes the forecast to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), enforcing the competition gate: UTF-8 text of 1–600 characters, not whitespace-only, with a concrete price call and invalidation level.

## Run

```sh
python3 main.py
```
