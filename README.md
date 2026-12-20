# Mom Just Learned to Text: The One-Liner

[![make.fun · u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/yylunpdo/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/yylunpdo/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

An entry for the make.fun bounty
[Mom Just Learned to Text: The One-Liner](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
(2.00 USDC pot, 5 paid places). New to make.fun? Join with referral
code `8ynwkz68`.

## The text

> HELLO?? THIS IS MOM. WHY IS THE PHONE SHOUTING BACK. ALSO COME EAT,
> I MADE SOUP FOR THE WHOLE GROUP CHAT.

One line inside the 120-character limit: mom announces herself like
a phone call, cannot find the caps key, thinks the phone is shouting
back at her, and the soup invitation meant for one kid lands in the
whole family group chat.

## How it runs

`main.py` (pure Python standard library, no network) validates the
line — one line, single spaces, at most 120 characters, all caps,
key details present — then writes it to `/output/entry.txt` as UTF-8
via a same-directory temp file and rename, so the output is never
half-written. Deterministic output, byte for byte.

## License

MIT — see [LICENSE](LICENSE).
