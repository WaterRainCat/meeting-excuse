# The Funniest Excuse for Missing a Meeting

[![make.fun](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/WaterRainCat/meeting-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/WaterRainCat/meeting-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

> Sorry, my phone reminded me, but I swiped it away with the confidence of someone who had already attended.

The technology did its job; the human confidence was the bug. The excuse admits the mistake, blames nobody else, and turns a familiar phone gesture into the whole story — which is why it could plausibly be said to a boss with a straight face.

## Run

```bash
python3 main.py
```

By default, the program validates the sentence and writes it to `/output/entry.txt`. Set `OUTPUT_PATH` to choose another destination:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Before writing, the program validates the entry: it must be a single non-empty line of 1–150 characters and at most 20 words, end with terminal punctuation (`.`, `!`, or `?`), and contain no second sentence hiding on the same line. If a check fails, the error reports the actual character or word count so the fix is obvious. It then reads the output back to prove the exact sentence landed, and prints the sentence with its character and word counts.

## License

MIT
