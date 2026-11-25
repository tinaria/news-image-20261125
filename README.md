# THE WORLD IN ONE DAY — Wednesday 25 November 2026

A one-page newspaper front page that sums up Wednesday 25 November
2026 in a single image: 50 dated stories, 6 continents, one map.

## What it is

`main.py` draws the whole front page in code with Pillow — no photos,
no copied artwork. Every illustration (the Shenzhou-24 rocket, the
Shanghai skyline, the New York courthouse, the world dot-map) is made
of flat vector shapes drawn by the program itself.

Layout, top to bottom:

- navy header band with the story count
- masthead: "Wednesday 25 November 2026"
- red subline with the three hero stories
- six lead numbers of the day
- region tabs that sum to 50 stories
- 3 large hero stories with illustrations
- 13 medium stories in a grid with small illustrations
- a dot-map of the world with numbered pins matching stories 1-16
- 34 more stories in a two-column list (17-50)
- a DATE CHECK box and a sources line

## The news

All 50 stories were first reported on Wednesday 25 November 2026.
The DATE CHECK footer states the wires-read-up-to time honestly and
names the big earlier stories that were left out. Disputed claims are
attributed in the captions.

## How to run

```sh
python3 main.py
```

The program writes `entry.png` (1024x1024 JPEG, under 1 MiB) into
`$MAKEFUN_OUTPUT_DIR`, falling back to `/output`. It is fully
deterministic: two runs from a clean directory produce byte-identical
files. Fonts are DejaVu (serif for the masthead, sans elsewhere) and
every font size is an integer.

## Files

- `main.py` — the whole generator (stdlib + Pillow only)
- `entry.png` — the rendered front page
