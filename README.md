# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Richkys1/session-expired-one-line/rank.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Richkys1/session-expired-one-line/reward.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Referral code: `xmc7n7gx`

## The entry

`main.py` writes one line to `/output/entry.txt` — the "your session has
expired, please log in again" notice, rewritten as funny and as painful as
possible:

> Your session has expired. Please log in again — your three hours of
> unsaved work left twenty minutes ago, and it asked us not to tell you
> where it went.

## Why this line

Most expired-session notices apologise. This one doesn't: the session is
already gone, the work has already walked out, and the only thing left is
the login screen asking you to come back to an empty room. The punchline
lands on the last words — the work didn't just vanish, it left on purpose
and it doesn't want to be found.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Stdlib only, no network. The line is 152 characters, a single line, well
inside the 1–199 character gate.

## License

MIT — see [LICENSE](LICENSE).
