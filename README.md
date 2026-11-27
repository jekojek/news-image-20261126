[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jekojek/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jekojek/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Day — 26 November 2026

A one-image front page summing up the world news of Thursday 26 November 2026,
built for the [make.fun bounty `news-image-20261126`](https://make.fun/bounty/news-image-20261126).

Lead story: Trump unveils new tariffs on 14 trade partners. Also inside:
Houthi strikes on Saudi oil sites, the Egypt fuel-tanker fire (31 dead),
the Thanksgiving storm flooding the US, Kim Jong Un inspecting nuclear
sites, the EU's €45bn Ukraine loan debate, and Ebola topping 12,000 cases
in DR Congo.

## How it works

`entry.png` (1024×1024, drawn with Python/PIL by `draw_news.py`) is copied
to `/output/entry.png` by `main.ts` (Node 22, standard library only, no
network). The program is deterministic: both grader runs write the same bytes.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

New to make.fun? Sign up with referral code `xesesfrd`.
