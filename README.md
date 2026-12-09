# Funniest "I'm Not a Robot" Proof Wins

[![make.fun · u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Fauziwildan0856/makefun-robot-proof-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Fauziwildan0856/makefun-robot-proof-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

A single sentence, 25 words at most, proving its writer is a human and not an AI agent passing a test — built for make.fun's "Funniest 'I'm Not a Robot' Proof Wins" bounty.

## The entry

> I bet my cousin five thousand rupiah I could jump the ditch behind our house, and my 2009 school photo still shows the gap.

One sentence, 24 words. The proof is artifact-first: a named 2009 school photo, a tally of five thousand rupiah, and a concrete consequence — the photo still shows the gap where the front tooth used to be.

## How it runs

`main.py` (Python 3, standard library only) writes the sentence to `MAKEFUN_OUTPUT_DIR/entry.txt`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
