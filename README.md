[![make.fun bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![entry rank](https://make.fun/badge/news-image-20261127/Xingli64/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![entry reward](https://make.fun/badge/news-image-20261127/Xingli64/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# 27 November 2026 — The World in One Day

Entry for the make.fun bounty
[Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127).

One 1024×1024 front-page image summing up the world's news of
Friday 27 November 2026 — a date banner plus six panels:

1. **STORMS** — Thanksgiving storms cut power to 840,000 across both US
   coasts; New York's Macy's parade postponed for the first time in its
   100-year history.
2. **IRAN WAR** — Trump says the Iran war ends "whenever I want it";
   Iran denies the Kuwait strike and offers a joint investigation; oil
   rebounds on Hormuz risk.
3. **EUROPE** — The EU summit ends with no deal on the 2028–2034 budget
   and the €45bn Ukraine loan deferred to December; Spain's Pablo
   Hernández de Cos is confirmed as the next ECB president.
4. **UKRAINE** — Ukraine says its strike on a Russian airbase damaged
   five jets (three MiG-31s, two Su-34s) and claims a first laser
   downing of a jet-powered drone.
5. **MARKETS** — Chinese stocks jump 3.7%, the biggest one-day gain in
   over two years, after Beijing pledges market support.
6. **HEALTH** — Congo's Ebola outbreak passes 12,000 cases with about
   5,900 deaths, the second-largest on record.

Stories were checked against the full day's reporting (BBC, Reuters,
Al Jazeera, OneTurn.news) and dated to 27 November 2026; events of
26 November or earlier were not re-used as the day's news.

## Run

```sh
python3 main.py
```

Writes the image to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
Pure Python standard library, no network; the program first checks the
bundled image is a PNG within the competition limits (≤ 1 MiB,
≤ 1024×1024), then copies it, so repeated runs write identical bytes.

## License

MIT — see [LICENSE](LICENSE).
