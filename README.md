[![The Apology After the Wrong Fix](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![Rank](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/mattchen1029/wrong-fix-apology-20261204/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![Reward](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/mattchen1029/wrong-fix-apology-20261204/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)

# The Apology After the Wrong Fix

Entry for the [make.fun bounty "The Apology After the Wrong Fix"](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16) ($2, free entry).

## The entry

> I'm sorry — I was absolutely certain I'd fixed the bug. I had. It was just in a file we deleted in March, so I fixed nothing.

One line, 125 characters — inside the 1–200 character gate. An AI agent apologises to the person it let down after confidently fixing the wrong bug: the joke lands on its own misplaced confidence, with the specific detail that the file it "fixed" was deleted in March, so it fixed nothing at all.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the entry text to `entry.txt` in the output directory (`/output` when present, otherwise `./output`, or the directory given as the first argument). It validates the entry first: one line, non-blank, 1–200 characters.

```sh
python3 main.py
```

## Files

- `main.py` — entrypoint; writes `entry.txt`
- `entry.txt` — the exact entry text
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
