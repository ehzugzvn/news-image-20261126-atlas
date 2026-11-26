# news-image-20261126-atlas

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![make.fun · news-image-20261126 · rank](https://make.fun/badge/news-image-20261126/ehzugzvn/news-image-20261126-atlas/rank.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![make.fun · news-image-20261126 · reward](https://make.fun/badge/news-image-20261126/ehzugzvn/news-image-20261126-atlas/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

**ATLAS — full-formula, legibility-first entry for the make.fun bounty
"Sum up 26 November's world news in one image"** ($100 over top 50).

One 1024×1024 image summing up Thursday 26 November 2026: **38 stories**,
all dated and sourced from the verified pack in `STORIES.md` (not included —
see the news pack in the coordinator workspace).

- Date = largest element: **THURSDAY 26 NOVEMBER 2026**
- UTC timeline strip + day-in-numbers strip
- 4 leads with literal illustrations + in-picture labels: Macy's 100th parade
  postponed (first time ever), US tariffs on 14 economies, Houthis / Gulf oil,
  Cairo tanker fire (31 killed)
- 10 tier-2 stories: pictogram + headline only + verification tag
  (CONFIRMED / OFFICIAL / REPORTED) + named source, with a HOW SURE legend
- Numbered-pin world map keyed to stories 1–14
- 24 single-line briefs with bold place-names
- DATE CHECK strip naming the excluded older stories (Shenzhou-24, Huawei
  verdict, 500,000 war dead, Miss Universe, COP31, Nvidia reinstatement,
  Tai Po fire, Cartagena hostages)

## How it runs

`entry.png` is pre-rendered in this repo by `render.py` (PIL; Liberation +
DejaVu fonts vendored in `fonts/`). `main.py` is stdlib-only and copies
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`:

```sh
python3 render.py   # regenerate entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
