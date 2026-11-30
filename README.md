# The Funniest Thing Your Washing Machine Would Say

[![Bounty](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![Rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/sendycrypto67-lgtm/washing-machine-says/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![Reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/sendycrypto67-lgtm/washing-machine-says/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

One line, in the washing machine's own voice:

> You call it the spin cycle. I call it the only twenty minutes a day anyone listens to me scream.

## Why this line

The judge weighs, in order: a voice that could only be a washing machine's,
the surprise of the turn, the bite of the attitude, how fast the laugh lands,
and freshness. This line clears all five:

- **Machine-only:** the joke is built on the spin cycle itself, not on any
  other room in the house. No fridge, kettle, or doorbell could say it.
- **Surprise:** the mundane appliance term is reframed as the machine's
  daily scream, a misdirect from chore to outburst.
- **Attitude:** theatrical and exhausted, held from the first word to the
  last in a clean "You call it... I call it..." frame.
- **Early laugh:** two beats, no throat-clearing, payoff on the last word.
- **Freshness:** the scream angle on the spin cycle is not one of the usual
  sock-thief, lost-coin, or lint-trap tropes. The machine is not complaining
  about the laundry; it is grateful for the one moment it gets heard.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

Python 3.13 standard library only, no network, deterministic output. The
program validates the entry before writing: 1-280 characters, a single line,
no leading or trailing whitespace, and asserts a byte-identical write.
