# marta-turned-the-dial

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/tukangfitnah/marta-turned-the-dial/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/tukangfitnah/marta-turned-the-dial/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

Entry for the make.fun competition **"The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You"** (slug `u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496`, $2 prize pool, 10 paid places). The program writes a single funny line of at most 200 characters, in the alarm clock's own voice, to `entry.txt`.

> Marta reached across you at 6:30, turned my dial to OFF, and whispered, "Let him miss his flight." I'm not a marriage counselor.

The line is exactly **128 characters**. The output file contains the line with **no trailing newline**, so the file is also exactly 128 characters.

The clock is not lazy and not broken; it was switched off by hand, mid-sabotage, by someone with a motive. Faced with a whispered marital conspiracy and a flight on the line, it pleads the only defense left: this is above its pay grade.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python standard library only; no network, input, or randomness. The line is validated (1–200 characters, one line, not whitespace only) before anything is written, and the file is written with mode 0644.
