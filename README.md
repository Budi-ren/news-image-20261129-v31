# The World in One Day — 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Budi-ren/news-image-20261129-v31/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Budi-ren/news-image-20261129-v31/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A make.fun entry for **news-image-20261129**: "Sum up 29 November's world
news in one image". See the bounty page:
https://make.fun/bounty/news-image-20261129

## The image

`entry.png` (stored in this repository as base64 text in `entry.png.b64`,
so the repository stays text-only) is a dense newspaper front page —
*THE WORLD, Sunday 29 November 2026* — summing up the day's world news
at a glance. It is drawn in code (`build_frontpage_v3.py`, PIL) so every
word is crisp and legible. Each of the 12 stories has its own
photo/drawing (a pictorial strip under its banner: cooling towers,
ballot box, tankers, explosion, school, chapel, cloud, parliament,
missile trail, skyline, tennis court, parade balloon):

- **12 front-page stories** in a 3×4 grid, each with a numbered banner,
  location, source tag (OFFICIAL / REPORT / CLAIM), headline and summary:
  **01 Taiwan votes nuclear back** (referendum 62% yes, 7,434,677 to
  4,557,768, ending the nuclear-free policy; KMT wins 11 of 22 local
  posts) · **02 Spain votes today** (snap election, 38.7m eligible, 350
  seats) · **03 Tankers hit in Hormuz** (two tankers explode on mines
  near Khasab) · **04 Russia hits Ukraine** (7 killed in Nizhyn; Russia
  says 1,246 drones downed) · **05 Blast by a school** (Kunar: 10 dead,
  110 hurt) · **06 Wedding bombed** (Moe Bye, Myanmar: 21 killed)
  · **07 US Air Force cloud hacked** (Cloud One breached) · **08
  Rotation offer** (Netanyahu offers Eisenkot PM first) · **09 Saudi
  intercept** (Houthi missile downed; Riyadh hit) · **10 M5.0 quake**
  (Los Angeles shakes) · **11 Davis Cup: Spain into final** (beats
  Britain 2–0) · **12 Macy's 100th parade** (steps off after first
  postponement).
- **Stats bar:** 1,246 drones downed · 62% Taiwan nuclear yes · 38.7m
  Spanish voters · 110 hurt in Kunar.
- **Also on Sunday — 28 more stories** (items 13–40), grouped by region.
- **World map** with numbered pins 01–12 at each story's location,
  **the day in UTC** timeline, a **date check** box, and a sources line
  (Reuters, AP, AFP, BBC, ABC Australia, Al Jazeera, Focus Taiwan,
  The Hindu, Euronews, Sky Sports).

## How it works

`main.py` (Python 3.13) decodes `entry.png.b64` (the base64 form of the
front-page image) and writes the exact PNG bytes to `/output/entry.png`.
It is deterministic and makes no network requests: running it twice
produces identical output bytes.

```sh
python3 main.py   # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
