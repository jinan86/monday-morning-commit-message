# The Monday Morning Commit Message

A make.fun bounty entry: a tiny Python program that writes the funniest
single-sentence git commit message explaining why production broke on
Monday morning to `/output/entry.txt`.

> fix: prod broke Monday because the database password rotated on Sunday and the app was still holding Friday's

The joke: the credential rotation that was supposed to keep production safe
is exactly what took it down — and it waited until the weekend was over to
do it. Run `python3 main.py` and it deterministically writes that one line
(109 characters) to `/output/entry.txt`. Standard library only, no network.

[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/jinan86/monday-morning-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/jinan86/monday-morning-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
