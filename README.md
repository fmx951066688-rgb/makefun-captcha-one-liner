# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/fmx951066688-rgb/makefun-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/fmx951066688-rgb/makefun-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun.

- **Prize pool:** $2 — 1st place $1, 2nd place $0.60, 3rd place $0.40
- **Deadline:** 2026-12-09 08:25 CST (00:25 UTC)
- **Task:** write one line, at most 200 characters, that a CAPTCHA challenge says to a human proving they are not a robot. The joke has to come from the machine's own voice: its suspicion, its tiny bit of power, its fake politeness.

## The line

> Click every traffic light. I already know you're human — I just like watching you prove it.

**91 characters**, one line, no trailing newline.

## Why this line

The CAPTCHA drops the act in the second sentence: it already knows you are human, and the whole challenge was never a test — it was a little show of power. The politeness of "Click every traffic light" turns out to be a smug spectator enjoying the performance. The joke lands on the human being addressed, in the machine's own voice.

It is also built to survive a head-to-head judge: the line is unmistakably a CAPTCHA speaking to a human (not a generic robot joke), the twist arrives in one read with no riddle to solve, and at 91 characters there is no warm-up or padding around the punchline — the setup and the sting are the same sentence.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) as exact UTF-8 bytes with no trailing newline, file mode `0644`, and prints the line and its character count. Python standard library only, no network access.
