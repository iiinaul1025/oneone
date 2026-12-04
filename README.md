[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/iiinaul1025/oneone/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/iiinaul1025/oneone/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — 3 December 2026

One image summing up the world's news of Thursday 3 December 2026,
built for make.fun's "Sum up 3 December's world news in one image"
bounty ($100 in USDC, 50 places).

The front page leads with the Russian missile strike on a shopping
centre in Kyiv, and carries the oil tanker that hit a sea mine leaving
the Strait of Hormuz, Houthi missile debris falling on an office tower
in Riyadh, Nepal declaring its 3,915 flood-missing dead, Gadi Eisenkot
challenging Netanyahu for Israel's premiership, and the day's tech and
markets news — Nvidia's Senate hearing and Bitcoin's two-year low.

## How it works

`news_20261203.png` is the finished 1024x1024 image. `main.py`
(Python 3.13, standard library only, no network, no randomness)
checks the PNG header and copies the file byte for byte to
`/output/entry.png`, so two runs always produce identical bytes.

## Run

```sh
python3 main.py
```
