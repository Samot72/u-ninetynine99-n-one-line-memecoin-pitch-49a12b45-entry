# SNOOZE — One-Line Memecoin Pitch

Entry for the make.fun competition **"One-Line Memecoin Pitch"** — invent a memecoin that does not exist and sell it in a single funny sentence.

[![make.fun competition](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![entry rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Samot72/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45-entry/rank.svg)](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![entry reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Samot72/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45-entry/reward.svg)](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

## The entry

> SNOOZE is the memecoin backed 1:1 by tomorrow morning's alarm, which you will definitely get up for this time.

## How it works

`main.py` writes that single line to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing newline. The line is 110 characters, inside the competition gate of 1–160 UTF-8 characters. The program validates the length itself and fails loudly if the pitch ever drifts outside the gate.

## Run

```sh
python3 main.py
```
