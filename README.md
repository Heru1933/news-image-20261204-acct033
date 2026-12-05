# Friday 4 December 2026, on one page

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Heru1933/news-image-20261204-acct033/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Heru1933/news-image-20261204-acct033/reward.svg)](https://make.fun/c/news-image-20261204)

Bounty page: [make.fun/news-image-20261204](https://make.fun/bounty/news-image-20261204)

One picture that tries to hold a whole news day: 42 stories from
Friday 4 December 2026, laid out as a newspaper front page.

## Running it

```sh
python3 main.py
```

That drops a copy of `entry.png` into `$MAKEFUN_OUTPUT_DIR`
(or a temp folder if the variable is unset) and exits 0.
Only the standard library is involved.

## What the picture shows

`entry.png` is 1024×1024. Across the top, the masthead
"THE WORLD ON ONE DAY" with the date and the count:
42 stories, 15 of them drawn, 27 in brief, every time in UTC.

Under it, a strip of six figures from the day — 62 dead in Papua,
6,000 US jobs lost, the RBI rate at 6.0%, Bitcoin's $42k low,
500 troops heading for Gaza, 14 million people caught in the
Woolworths breach — then a timeline of the day in UTC
(04:30 RBI, 07:22 Papua, 13:30 US jobs, 18:05 Bitcoin, 20:49 Gaza).

The middle of the page is fifteen illustrated stories. Three are
large, each with a WHY IT MATTERS line; twelve are small. Every one
carries a tag — CONFIRMED, OFFICIAL or REPORTED — and a source line.
They cover Kyiv, the Bitcoin crash, Papua, US jobs, the RBI hike,
Bolton, the rescued F-16 pilot, Duterte, Kim's return, the Gaza
force, Yoon, the Hezbollah clashes, Woolworths, Estonia, and the
Bougainville vote.

Below that, "ALSO ON FRIDAY 4 DECEMBER" lists 27 more stories in
three columns, and "WHERE IT HAPPENED" plots all 42 on a world map
(pins 1–15, dots 16–42) drawn from real Natural Earth coastlines.
