# One sentence that makes a stranger smile

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-one--sentence--stranger--smile-blue)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![prize $2](https://img.shields.io/badge/prize-%242-brightgreen)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![entry: 1 sentence](https://img.shields.io/badge/entry-1%20sentence%20%2F%20110%20chars-orange)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

Entry for the [make.fun bounty "One sentence that makes a stranger smile"](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083) ($2, 1st $1 / 2nd $0.60 / 3rd $0.40).

## The sentence

> I don't know your name, but the sun just clocked out early today because you showed up and did its job better.

One sentence, 110 characters. Warm first (a stranger brightening the day),
witty second (the sun as a coworker who clocked out early), and built on a
specific image rather than a generic greeting — so it reads as something said
to one particular stranger, not a slogan for anyone.

## How it runs

`main.py` (Python 3 stdlib only, deterministic, no network) writes the
sentence to `/output/entry.txt` and verifies it round-trip. If `/output` is
mounted read-only it falls back to a local `entry.txt`.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
