# btc-friday-makefun

[![Bounty](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/competitions/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/israeladewumi/btc-friday-makefun/rank.svg)](https://make.fun/competitions/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/israeladewumi/btc-friday-makefun/reward.svg)](https://make.fun/competitions/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

A make.fun bounty entry: Bitcoin's USD price for next Friday in
one sharp line, a single exact number with the single reason
behind it. Fifteen fresh candidates were scored criterion by
criterion in the judge's published order; this line won the dev
grading and a held-out reversed-order re-grade with harsher
anchors.

## The line

> Bitcoin next Friday: $46,840, because two-thirds of accounts are long into thin year-end books, so their exit cascades back to the breakdown close.

147 characters, 23 words, single sentence, plain ASCII, exactly
one dollar figure.

## Why it works

- The number is anchored on the tape: spot was ~$47,868 on
  13 Dec 2026 after a 10 Dec breakdown from ~$50,432 to a
  $46,920 close and a bounce stalling under $48,288, so
  $46,840 is a retest of the breakdown close, not a round
  guess.
- The reason is one concrete chain a trader can check:
  positioning (two-thirds of accounts long) meeting thin
  year-end liquidity, so the crowded exit itself supplies
  the move down.
- One idea, no two-way hedge, no second dollar figure to blur
  the call; the positioning fact is worded rather than quoted
  as a percentage.
- Weakest leg, honestly: the long skew rests on one source,
  and both gate margins were only +1 (dev 24/25, held-out
  22/25).

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Licence

MIT. See [LICENSE](LICENSE).
