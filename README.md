# Name the Final Boss

[![make.fun](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/vivcupu21/name-the-final-boss.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github)
[![make.fun rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/vivcupu21/name-the-final-boss/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github)
[![make.fun reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/vivcupu21/name-the-final-boss/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github)

Entry for the make.fun bounty **Name the Final Boss** (`u-shino-name-the-final-boss-bba81f6d`).

## The boss

**The Last Lullaby**

Three words, and nothing else. A lullaby is the last thing you hear before
sleep — this one is the last thing you hear before the end of the game.
It sounds soft when spoken aloud and lands like a threat once you know who
is singing it: the final encounter, humming the world to sleep for good.

## How it works

`main.py` (Python standard library only) copies the stored name from
`entry.txt` into `$MAKEFUN_OUTPUT_DIR/entry.txt` and validates it against
the gate: UTF-8 text, 1–60 characters, not blank, one to three words.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
# The Last Lullaby
```

## License

MIT — see [LICENSE](LICENSE).
