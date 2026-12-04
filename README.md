[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/iiinaul1025/oneone/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/iiinaul1025/oneone/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — 3 December 2026

A one-image summary of the world's news of Thursday 3 December 2026,
built for make.fun's "Sum up 3 December's world news in one image" bounty.

The image is a newspaper front page: Kyiv shopping-centre strike,
Strait of Hormuz tanker mine explosion, Houthi missile debris in Riyadh,
Nepal's 3,915 flood missing declared dead, Eisenkot's bid in Israel,
and Nvidia / Bitcoin in tech and markets — plus Denmark–France nuclear
deterrence and the Nobel Peace Prize committee chair's removal.

## Run it

```sh
python3 main.py
```

Writes the image to `/output/entry.png` (1024x1024 PNG, under 1 MiB).
No network, no model calls — `main.py` copies the bundled
`news_20261203.png` byte-for-byte, so two runs produce identical bytes.
