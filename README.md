# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b18-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b18-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

One newspaper front page summing up Friday 27 November 2026 in a single
1024×1024 image: **38 stories, 6 regions**.

## What is on the page

- **Giant serif date** — "Friday 27 November 2026", the largest text on
  the page, with the kicker "The World in One Day".
- **The day in numbers** — 155 drones overnight · 83 jet Shaheds ·
  110 downed · 24/27 backed the loan · 65-65 hung parliament ·
  €45bn EU loan blocked.
- **One verified UTC time only** — the strip carries a single
  sourced timestamp, "01:00 NZ OFFICIAL COUNT (14:00 NZDT)"; no
  other hour is printed, because no other hour is in the canon.
- **Three heroes** — EU summit ends with no deal (left), 155 drones hit
  Ukraine overnight (centre), Zelenskyy to the BBC: calling Putin a
  friend is "like befriending Hitler" (right). Each hero carries a
  WHY IT MATTERS line and its source.
- **12 illustrated cards** (3×4 grid) — New Zealand's 65-65 hung
  parliament, Brent near $97.71, China stocks +4.2%, the Thanksgiving
  storm, Blackwell chips in China, Ebola past 12,000, the Mecca pact,
  a mystery drone over Latvia, Ukraine's Yefremov strike, Sevastopol's
  blackout, 2,000 Canary arrivals, and the US Air Force intrusion.
- **Dotted tan world map** with numbered pins matched to the stories.
- **ALSO — 23 more stories**, each numbered and badge-marked.
- **DATE CHECK** (red-bordered box) — stories deliberately left out
  because they happened on earlier days (COP31 22 Nov, Macy's delay,
  Trump tariffs, Houthi Ras Tanura, SpaceX Starmind, Shenzhou-24 —
  all 25 Nov or earlier), plus what is "Not yet" (COP31 final vote,
  EU summit 17–18 Dec, NZ government talks). New Zealand is never
  called a Labour win: no bloc reaches 66, and Opportunity (7)
  decides who governs.
- **HOW SURE legend** — OFFICIAL / CONFIRMED (C) / REPORTED (R) /
  CLAIM (CL), with a source on every story.

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow (PIL).
  All scenes are drawn illustrations, not photographs.
- `main.py` is **stdlib-only** (os/shutil/hashlib). It copies
  `entry.png` straight to `$MAKEFUN_OUTPUT_DIR/entry.png` with
  `shutil.copyfile` and chmods only the destination file to 0644,
  so the scorer can read it. It never touches the output folder's
  permissions and never uses a temp file + rename.

## Verify

```sh
python3 gen.py          # renders entry.png (1024x1024, < 1 MiB)
python3 main.py         # copies it to out/entry.png
```

## Sources

Kyiv Post, OpenChronicle, BBC, RNZ, Reuters, AP, AFP, Brief Daily,
Electoral Commission NZ. All facts are for 27 November 2026 unless
labelled otherwise (26 Nov items are marked "Thu 26 Nov").

## License

MIT — see `LICENSE`.
