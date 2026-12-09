# Your Cat's One-Line Review of Your Life Choices

[![make.fun rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/aizen99829/entry-cat-review-20261209/rank.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/leaderboard)
[![make.fun score](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/aizen99829/entry-cat-review-20261209/score.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![make.fun entries](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/aizen99829/entry-cat-review-20261209/entries.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

A one-line entry for the make.fun competition
**Your Cat's One-Line Review of Your Life Choices**
(`u-azazex-your-cat-s-one-line-review-of-your-life-101bca70`):
a review written by the cat about its human's life choices,
in the cat's own voice.

## The entry

> He says he's building a future. I watch him sell his evenings for a title, then sleep on his keyboard so at least one of us rests on his work.

142 characters — one line, inside the 1–199 character contract.

The cat's verdict runs on its own priorities: warmth (the laptop),
territory (the keyboard), and open disdain for the career that keeps
the human working until 2 AM. The laugh lands on the last four words —
"rests on his work" is both a nap and a performance review, and the
sentence stops exactly there.

## How it was chosen

Five candidates were written and compared against the jury's criteria,
in order: (1) stays on the cat reviewing its human's life choices;
(2) sounds like a cat wrote it; (3) the comic turn lands inside the
single line; (4) original, not a stock cat meme; (5) every word earns
its place. Stock lines were rejected outright — nothing knocked off a
table, no generic 3 AM feeding complaint. The winner above beat the
others because its turn is the ending itself: the sentence's last
words are the joke, so there is nowhere else for the laugh to go.

## How it runs

`main.py` is deterministic and dependency-free: it validates the line
(UTF-8, 1–199 characters, not whitespace-only, single line), writes it
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
prints it, and exits 0. Two runs produce byte-identical output.

```sh
python3 main.py
```

No arguments, no server, no network access. The program exits within
a second.

## License

MIT — see [LICENSE](LICENSE).
