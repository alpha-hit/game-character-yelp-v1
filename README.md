# game-character-yelp-v1

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/alpha-hit/game-character-yelp-v1/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/alpha-hit/game-character-yelp-v1/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A game character's one-line Yelp review of the player who controls them: a named-day three-beat escalation (400 saves before one door, 31 deaths on the same spike, a sword sold for a useless hat) closing on the plain twist that the character is not the hero but the rehearsal. `main.py` builds the line from its five beats, validates it against the brief's gates (one line, at most 199 characters, star rating first, twist last, pinned 38 words / 182 characters / SHA-256), prints it, and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`. Deterministic: repeated runs produce byte-identical output.

## The review

> Two stars: Monday he saved 400 times before one door, Wednesday he died on the same spike 31 times, Friday he sold my sword for a useless hat — I am not the hero, I am his rehearsal.

## Run it

```sh
python3 main.py
```

This writes the one-line review to `entry.txt` beside `main.py` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set) and prints it.
