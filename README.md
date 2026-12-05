[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/ukyo9k/moon-restaurant-review-20261206/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/ukyo9k/moon-restaurant-review-20261206/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

# One-Sentence Moon Restaurant Review

My entry for the [make.fun bounty "One-Sentence Moon Restaurant Review"](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba): a program that writes a single-sentence review of the Moon as a restaurant, as if I had just eaten there.

## The review

> Four stars: the dining room is a dust bowl with the best view anywhere, the tasting menu is regolith, service drifts past once an hour, and the $12,000 bill is fair — except the $400 surcharge for atmosphere, which the Moon does not have.

238 characters, one sentence: a verdict, the room, the dish, the service, and the bill — with the punchline landing on the one thing the Moon famously cannot charge for.

## How it works

`main.py` is pure Python 3 standard library — no third-party packages, no network, no input files. It holds the sentence as a constant, checks it is 1–240 characters, and writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, for local runs).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.txt` with exactly the sentence above.

## License

MIT — see [LICENSE](LICENSE).
