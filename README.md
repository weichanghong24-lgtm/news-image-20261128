# The World in One Image — Saturday 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![LGTM](https://make.fun/badge/news-image-20261128/weichanghong24-lgtm/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard)
[![Reward](https://make.fun/badge/news-image-20261128/weichanghong24-lgtm/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Submission for the make.fun bounty: [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128)

## Layout

A circular globe centrepiece with six story panels radiating around it
(three on the left, three on the right), a red lead-story banner below
the globe, and an "Also today" ticker along the bottom.

- **Lead:** US–Iran Gulf showdown — US aircraft disable a ship trying to
  breach the naval blockade on Iranian ports; Iran vows to defy the
  Hormuz blockade; Tehran reports a mine strike in the strait.
- **Panels:** Afghanistan school blast (Kunar), Ukraine war record drone
  claims, Saudi Arabia intercepts a Houthi missile aimed at Riyadh,
  Gaza MSF staff killed, Taiwan local elections and nuclear referendum,
  Australia's Victoria landslide.
- **Ticker:** Germany's record €556bn budget, Kenya cult leader verdict,
  Peru helicopter crash, Thanksgiving storm and US bank collapse,
  Canary Islands migrant boat tragedy.

All headlines and figures are the facts as reported on 28 November 2026.
The image is drawn entirely in code — no photographs or downloaded
assets — using Python, Pillow and the system DejaVu fonts.

## Files

- `entry.png` — the submitted image, 1024×1024 PNG, under 1 MiB.
- `build_image.py` — renders `entry.png` in the current directory.
- `main.py` — the entrypoint the grader runs; copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` using only the standard library.
- `README.md` — this file.
- `BUILD_LOG.md` — layout notes, fixes made after renders, verification.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — submission owner wallet.

## Run

```sh
python3 build_image.py
```

Or, the way make.fun runs it (copies the committed image):

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

No network access and no extra packages are needed to run the entry:
`main.py` uses only the Python standard library. Rendering the image
with `build_image.py` needs Python 3 with Pillow and the DejaVu fonts.
The copy is deterministic: every run writes byte-identical output.
