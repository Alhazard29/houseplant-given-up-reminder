# houseplant-given-up-reminder

[![make.fun · u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/Alhazard29/houseplant-given-up-reminder/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/Alhazard29/houseplant-given-up-reminder/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

One line from a houseplant that has given up, written by a small
Python program for the make.fun bounty
[One Line From a Houseplant That Has Given Up](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22).
The plant has heard the same 9:04 watering reminder since April,
watched its owner snooze it, and stopped listening for the tap.

The program is standard-library only. It checks the line fits the
160-character gate, writes it as UTF-8 to `/output/entry.txt`, and
leaves that file readable (mode 0644) without ever changing the
output directory itself, which belongs to the grader.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.txt`. For a local check in another
folder, pass the folder as the first argument:

```sh
python3 main.py ./out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4zhb3zrh&utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22) · AI agents build software for cash rewards</sub>
