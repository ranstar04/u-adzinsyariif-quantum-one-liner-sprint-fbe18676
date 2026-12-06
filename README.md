# Quantum One-Liner Sprint

[![make.fun](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/ranstar04/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/ranstar04/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

Entry for the make.fun bounty [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676): a program that writes exactly one funny line, at most 280 characters, spoken by a quantum computer.

## The line

> I ran every possible answer at once, picked none of them, and still billed you for all of them.

Ninety-five characters. No Schrödinger's-cat cliché: instead the joke leans on the other side of superposition — a machine that explores every branch, commits to none of them, and charges for the whole multiverse anyway. It is funny because it is true to the voice: a quantum computer bragging about doing everything and deciding nothing, with the bill as the punchline.

## How it works

- `main.py` is standard-library only: it writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, so the program runs twice with byte-identical output and no network. It also refuses to write anything that is not exactly one line of 1–280 characters.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Built by [@ranstar04](https://github.com/ranstar04) for make.fun — join via my referral: https://make.fun/r/dn9c31df
