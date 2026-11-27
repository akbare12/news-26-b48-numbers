# The World in One Page — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b48-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b48-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

**Thursday 26 November 2026 — 50 stories in one 1024×1024 image.**

## Layout V46 (new)

Masthead + two-line DATE CHECK → **tall map strip** ("WHERE IT HAPPENED •
12 PINS" with a numbered PIN INDEX column on the right) → **cards 2×5** →
**three hero panels side by side** → ALSO TODAY (37 more stories, 3 columns)
+ thin timeline strip → footer.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed — first time ever for
   weather** [C]. The centenary parade leaves Thursday; it returns Sat
   28 Nov, 08:30 ET. Philadelphia's parade, the oldest in the US, also
   cancelled. Peak gusts 60 mph.
2. **IRGC claims tankers hit by mines in the Strait of Hormuz** [CL].
   Tehran says two tankers exploded and burned north of Khasab; the claim
   is unverified. UKMTO confirms a blast near a tanker 50 nm west of
   Dubai; crew safe. Supertanker carried 2M barrels. Iran war day 272.
3. **Trump tariffs: markets rebound as the new salvo looks milder** [C].
   STOXX 600 +1.6%, MSCI World +0.4%; the levies on 14 partners will not
   stack on July tariffs. Top rate: China 20%.

## Tags

- `[C]` — confirmed 26 Nov 2026.
- `[CL]` — claim, or 25 Nov event reported 26 Nov (Ras Tanura refinery
  claim, Cairo tanker fire, FedEx Miami runway overrun, Kuwait drone
  strike attribution, FCC Starmind approval, Musk SpaceX shares offer).

## Date check

All stories are dated Thu 26 Nov 2026 unless marked `[CL]`. Not 26 Nov:
COP31 collapse (22 Nov) • tariff announcement (25 Nov) • Cairo tanker
fire (25 Nov) • Shenzhou-24 launch (25 Nov).

## How it is built

- `gen.py` renders `entry.png` at build time with PIL (1024×1024).
  Every string is measured with PIL font metrics and asserted to fit;
  map pins are asserted dot-to-label (≥17 px), dot-to-dot (≥18 px) and
  label-disjoint; ALSO and card decks are asserted to fit their blocks.
- `main.py` is **stdlib-only** (`os`/`shutil`): it copies the committed
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy
  byte-for-byte (size + SHA-256). It never runs `gen.py`, and it defines
  all helpers before the `__main__` block at the end of the file.

## Verification

- `entry.png`: 1024×1024, 193163 bytes
- SHA-256: `e21c754e7a68a07c069e319b15ab554a34acdfb506584f69cb909fa046363015`
- Stories: 50 (3 heroes + 10 cards + 37 ALSO) • Map pins: 12
- Map geometry asserted in `gen.py`: every dot ≥17 px from every other
  label box, dots ≥18 px apart, all 12 labels pairwise disjoint; land
  polygons are drawn BEFORE the solid header band, and a pixel scan
  asserts 0 LAND-coloured pixels in band rows 78–94 (header text
  "WHERE IT HAPPENED • 12 PINS" fully legible, verified by crop).
- Stdlib-venv sim: fresh venv without Pillow (`import PIL` raises
  `ModuleNotFoundError`), different cwd, empty out dir, read-only repo
  copy — exit 0, output SHA-256 matches.

## Sources

Reuters • AP • BBC • CNN • NPR • UKMTO • ONS • KCNA • FCC
