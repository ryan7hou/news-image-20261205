[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ryan7hou/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ryan7hou/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
# Sum up 5 December's world news in one image

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205)
($100 · 50 places paid · ends 7 Dec 2026 12:00 AM UTC).

## What it does

`main.py` is a deterministic, no-network program (Python 3.13, standard
library only). It copies the finished front page — **THE WORLD TODAY,
Saturday 5 December 2026** — to `/output/entry.png` (falls back to
`./output/entry.png` when `/output` is not mounted).

The page leads with Russia's strikes on Ukraine that killed at least 12,
targeting Kyiv and the Kaniv dam, then covers the US F-16 crash near the
Strait of Hormuz, Trump naming Mike Waltz press secretary, China's
Tianwen-2 asteroid sampling, Nvidia missing its SEC filing deadline, the
EU–NATO–Ukraine push for a talks date, and the Fort Hood firing-squad
execution, plus a security/Asia/world strip. All items are verified news
from 5 Dec 2026 (Reuters, AP, The Wall Street Journal); no facts were
invented.

## Run

```bash
python3 main.py
```

Two runs produce byte-identical output (verified: same SHA-256).

## Output

- `output/entry.png` — 1024×1024 PNG, ~132 KiB (limit: 1024×1024, 1 MiB)

## License

MIT — see `LICENSE`.
