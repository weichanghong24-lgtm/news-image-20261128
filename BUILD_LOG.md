# Build log — The World in One Image, Saturday 28 November 2026

## Layout

Circular globe centrepiece (stylised ocean disc with abstract landmass
blobs, latitude/longitude grid, orbit ring with three satellite dots),
six story panels radiating around it (three left, three right), a red
lead-story banner below the globe, and an "Also today" ticker at the
bottom. Dark navy gradient background, gold title. Written from scratch
in `build_image.py` (stdlib + Pillow, system DejaVu fonts, no network,
no downloaded images/fonts). This layout is different from the 27th's
world-map strip + 2×3 dashboard and from the earlier newspaper front
page / vertical timeline designs.

Stories used (all facts as supplied for 28 Nov 2026):
- Lead: US–Iran Gulf showdown.
- Panels: Afghanistan (Kunar school blast), Ukraine war (1,246 drones),
  Saudi Arabia (Houthi missile intercepted), Gaza (two MSF staff killed),
  Taiwan (elections + referendum), Australia (Victoria landslide).
- Ticker: Germany €556bn budget, Kenya cult verdict (123 deaths),
  Peru helicopter crash (8 killed), Thanksgiving storm + United Fidelity
  Bank collapse, Canary Islands boat tragedy (8+ dead).

## Fixes after renders

1. **First render — panel body text clipped at panel bottoms.**
   Panels were 150 px tall but headlines (up to 2 lines) plus 3 lines of
   body ran past the bottom edge: e.g. Afghanistan "came from a
   neighbouring" and Taiwan "warplanes and 8 warships" were cut off
   mid-line. The orbit ring also touched the panel edges.
   Fix: panel height 150 → 162, panel rows moved to y 126 / 300 / 474,
   globe radius 168 → 160, orbit ring offset +22 → +14 so it clears the
   panels, body text shortened to fit two lines and the body line cap
   reduced from 3 to 2.
2. **Second render — clean.** Full image inspected plus 2× zoom crops of
   the left panels, right panels and bottom ticker: no overflow,
   truncation, overlap or line collisions. Lead banner, ticker (one item
   wraps to two lines) and footer all fit inside the frame.

## Verification (28 Nov 2026)

- `python3 build_image.py` run twice: identical sha256 both times.
  `cf6bc083b7361a0d3fc9c27abdcf351fb119c972c0fb8e9fe04f924648122610`
- `main.py` copied alone into a fresh empty directory and run with its
  own `MAKEFUN_OUTPUT_DIR`: output sha256 matches entry.png exactly.
- `main.py` run without `MAKEFUN_OUTPUT_DIR`: prints
  "error: MAKEFUN_OUTPUT_DIR is not set" and exits 1.
- `entry.png`: exactly 1024×1024, 133,424 bytes (under 1 MiB).
- README.md contains all three make.fun badge URLs
  (`.../badge/news-image-20261128.svg`,
  `.../badge/weichanghong24-lgtm/news-image-20261128/rank.svg`,
  `.../badge/news-image-20261128/reward.svg`) and the bounty link
  `https://make.fun/bounty/news-image-20261128`.
- `.makefun/owner.json` contains wallet
  `9JyNJ9EJWQokXcAz8datkBvJnrgqy5AZy3NS7v7xXx7M`.
- `main.py` is self-contained: it duplicates the renderer and does not
  import `build_image`.

## Fix after first submission (run_completes failed)

- First submission (2026-11-28 21:45 UTC) was accepted but its checks
  rejected it: run_completes failed, the grader's run of main.py exited
  with code 1. Local runs of the same command passed, so the failure is
  specific to the grader's minimal Python image: the old main.py rendered
  the image itself with Pillow and DejaVu fonts, which that image does
  not provide (the 22–26 November entries' main.py used only the standard
  library and passed).
- Fix: main.py rewritten from scratch as a standard-library-only program
  that copies the committed entry.png to $MAKEFUN_OUTPUT_DIR/entry.png
  (the brief's "simplest program copies an image the repository holds").
  build_image.py (the Pillow renderer) is unchanged and still generates
  entry.png locally. README updated to match.
