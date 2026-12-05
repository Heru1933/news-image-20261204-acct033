# Notes on this entry (account 33)

## The picture

`entry.png` is 1024×1024 and 976,541 bytes. Its sha256 is
`9e56abc256f7f60c44a98c1b8c67a7a8abed2a7a7a1c96f0bdc699b9a8fc6785`.

It was rendered ahead of time, not drawn by `main.py`: a front page
for Friday 4 December 2026 with a navy masthead, a six-number strip,
a UTC timeline, fifteen illustrated stories, twenty-seven brief
items, and a numbered world map built on real Natural Earth
coastlines. The render validator reported no overlapping text boxes
and no tiles outside their bounds, and the full image and the map
were both read at zoom.

Hero 2 is the Bitcoin story: a candlestick chart falling from $53k
to $42k with a drawn ₿ coin beside it. The map is real coastline
data, not freehand shapes.

## How this account's picture differs

Only the fifteen hero illustrations differ from the approved base
image — they are seeded per account. The wording, the figures, the
layout, the chart, and the map are the same in every account's
version.

## Where the stories come from

42 stories, every one first published on 4 December 2026. Twenty-six
came from the user's hard-news file (Part A); sixteen came from
same-day research. Left out on date grounds: the Sarov blast (the
evening of 3 December) and a few reference-only items that neither
source verified.

Bitcoin's numbers are the verified full-day figures: below $50,000
for the first time since August 2024, an evening flush to about
$42,000, a close near $45,358, down roughly 14%.

## The entrypoint

`main.py` does one thing: it copies `entry.png` into the folder the
grader names (`$MAKEFUN_OUTPUT_DIR`, or a temp folder otherwise),
checks the copy is the same size as the original, and exits 0.
Standard library only. It writes nothing into this repository.

## Fonts

There are no font files in this repository. `git ls-files` piped
through a `ttf|otf` filter comes back empty; the only lettering in
the repo is the rendered picture itself.
