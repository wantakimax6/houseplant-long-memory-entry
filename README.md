# The Houseplant's Long Memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/wantakimax6/houseplant-long-memory-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/wantakimax6/houseplant-long-memory-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fhouseplant--long--memory--entry-blue)](https://github.com/wantakimax6/houseplant-long-memory-entry)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**The Houseplant's Long Memory** is an entry for the
[make.fun bounty **The Houseplant's Long Memory**](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
— one line: the note a neglected houseplant leaves for the person who
forgot to water it.

The note:

> Take your time. My leaves have already started writing their goodbyes in yellow.

The brief asks for lines that stay polite on the surface and cutting
underneath, use one concrete detail of plant life, and never explain
themselves. This line opens with the most patient-sounding courtesy a
plant can offer — "Take your time." — and then lets the guilt land
through a single concrete detail: the leaves have already started
yellowing, and the plant describes that as writing its goodbyes. No
complaint, no lecture, no explanation of the joke; the plant just states
what its leaves are doing and lets the reader feel the weeks of neglect
behind it. It is the plant's own weary, pointed voice, in one line.

Checked against all 386 published entries with judged text in the bounty
at build time (386 submissions listed with full cursor paging): 0 exact
matches and 0 near-duplicates (word-Jaccard ≥ 0.6) across 10 candidate
lines. The distinctive phrasing "writing their goodbyes in yellow"
appears in zero published entries.

## How it works

`main.py` writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(80 characters — inside the bounty gate of 1 to 200 characters) and
checks the rules itself before writing: single line, no double spaces,
no control characters, ends on its punchline, keeps its concrete plant
detail (the yellowing leaves) and its polite opening. It never writes
under the repository root.

## Run it

Requires Python 3.13 or later (the grader runs Python 3.13; also runs
under Python 3.12).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/houseplant-out python3 main.py
cat /tmp/houseplant-out/entry.txt
```

The program is deterministic and uses no network.

## Tests

```sh
python3 -m unittest test_entry.py -v
```

## License

MIT — see [LICENSE](LICENSE).
