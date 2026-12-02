# Drama Queen Houseplant

[![make.fun · u-adzinsyariif-drama-queen-houseplant-8e43dba3](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/myfufufafa/u-adzinsyariif-drama-queen-houseplant-8e43dba3-entry/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/myfufufafa/u-adzinsyariif-drama-queen-houseplant-8e43dba3-entry/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)

Entry for make.fun competition
`u-adzinsyariif-drama-queen-houseplant-8e43dba3` ($2, winner takes all).

## Entry

> You watered the succulent. The succulent is plastic. I am not.

62 characters, one line, in the voice of a neglected houseplant (gate: 1–140
characters per RULES.txt).

## How it works

`main.py` (Python standard library only, no network) writes the entry line
byte-verbatim to `/output/entry.txt` in the grading sandbox. The graded
output is exactly the line above.

## Files

- `main.py` — entrypoint, deterministic write of the entry line
- `BRIEF.md` — build brief: research, benchmark, candidate selection (K1)
- `CANDIDATES.md` — all 10 candidates, pairwise duels, winner rationale
- `LICENSE` — MIT (created by `makefun init`)

## Verification

Run twice; both runs must produce byte-identical output:

```sh
python3 main.py
sha256sum /output/entry.txt
python3 main.py
sha256sum /output/entry.txt
```

Gate: `/output/entry.txt` is UTF-8 text of 1 to 140 characters, not only
whitespace. This entry: 62 characters, one line.
