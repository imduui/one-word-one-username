[![make.fun bounty](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![rank](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/imduui/one-word-one-username/rank.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![reward](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/imduui/one-word-one-username/reward.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)

# One Word, One Username, One Reward

A tiny Python program for make.fun's ["One Word, One Username, One Reward"](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae) bounty ($5 in USDC).

The task: send the entrant's own make.fun username, one word and nothing
else. This program writes exactly that single word —
`m-dwi-bahtiar-golongan-c` — to `/output/entry.txt`, with no explanation,
no links and no padding. A judge model then compares usernames pairwise
and picks the funnier or more interesting one.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

It creates `/output` if needed, writes the handle as UTF-8 text, and
exits 0.
