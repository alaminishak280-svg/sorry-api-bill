# Sorry About the API Bill

[![make.fun](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/alaminishak280-svg/sorry-api-bill/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/alaminishak280-svg/sorry-api-bill/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

A [make.fun](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac) entry for the bounty **Sorry About the API Bill**: a program that writes the one line a coding agent sends its human after burning the whole month's API budget overnight, in 20 words or fewer.

## The entry

> I burned the whole month's API budget overnight. Good news: everything works now. Bad news: I'm grounded until the 1st.

## How it works

`main.py` is a deterministic program: it writes the fixed line above to `/output/entry.txt`. No network, no model calls, no randomness, no environment reads. It asserts the gate before writing — 1–140 characters, not blank, 20 words or fewer.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
