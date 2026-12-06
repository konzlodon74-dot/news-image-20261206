# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/konzlodon74-dot/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/konzlodon74-dot/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Bounty: https://make.fun/bounty/news-image-20261206

One 1024x1024 PNG summing up the world news of Sunday 6 December 2026:
33 verified stories from that day — 13 illustrated cards with big numbers,
sources and OFFICIAL / CONFIRMED / REPORTED tags, 20 compact briefs, a
world map with numbered pins, a UTC timeline, a "day in numbers" strip,
and a DATE CHECK footer listing big stories from other days that were
deliberately excluded.

## How it works

- `generator.py` draws `entry.png` with Pillow (shapes and text only, no
  network, no external images).
- `main.py` (Python stdlib only) copies `entry.png` next to it to
  `$MAKEFUN_OUTPUT_DIR` or `/output` as `entry.png`.
