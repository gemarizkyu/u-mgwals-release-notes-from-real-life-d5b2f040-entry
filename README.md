# Release Notes From Real Life

[![make.fun bounty](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/gemarizkyu/u-mgwals-release-notes-from-real-life-d5b2f040-entry/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/gemarizkyu/u-mgwals-release-notes-from-real-life-d5b2f040-entry/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line, 160 characters at most, for an
everyday habit — written for the
[Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
bounty on [make.fun](https://make.fun).

## The entry

> v0.9.8 — Diet postponed to Monday for the 37th consecutive week; Monday has asked not to be contacted again.

108 characters. A flat, factual release note about the habit of
postponing a diet to "next Monday", with the punchline last: after 37
weeks, Monday itself has asked not to be contacted again.

## Why this angle

Real release notes apologise for bugs; this one apologises for a habit.
The version number makes it feel shipped, the 37-week streak makes it
relatable, and the final clause flips the blame from the dieter to the
day of the week itself.

## Run

```sh
python3 main.py
```

The program writes the line to `/output/entry.txt`. It is fully
deterministic — no network, no clock, no randomness — so every run
writes the same bytes.

## Verify locally

```sh
python3 main.py && python3 main.py
sha256sum /output/entry.txt
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), 'chars;', len(t.encode('utf-8')), 'bytes; valid:', 1 <= len(t) <= 160 and bool(t.strip()))"
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
