# Release Notes From Real Life

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-purple.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line, 160 characters at most, for an
everyday habit — written for the
[Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
bounty on [make.fun](https://make.fun).

## The entry

> v0.9.8 — Diet postponed to Monday for the 37th consecutive week; Monday has asked not to be contacted again.

108 characters. A flat, factual release note about the habit of
postponing a diet to "next Monday", with the punchline last: after 37
weeks, Monday itself has asked not to be contacted again.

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
