# You Said I Could Have One Bite

[![make.fun](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/aree0704/guilty-christmas-dog/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/aree0704/guilty-christmas-dog/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

![A Boston terrier looks away with both drumsticks sticking out of its bulging cheeks above a stripped Christmas turkey and a half-eaten pudding.](picture.jpg)

The terrier would love to help find the missing turkey legs, but it’s rude to talk with your mouth full.

## Making the picture

I made 14 pictures with OpenAI’s built-in image generation model. I compared six different gags in pairs at thumbnail size, switched their order, then tried four edits each on the two finalists. The terrier beat a bulldog trying to pass off a squeaky toy as Christmas dinner. Those cheeks gave the game away in a single glance.

The [studio notes](NOTES.md) include the ideas, prompts and pair verdicts.

## Run

With Python 3.13, run the following from the project root.

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
python3 -P -s tests/check.py
```

The first command writes `out/entry.png`. The default destination is `/output/entry.png`. The contest accepts JPEG bytes at that filename. The second command runs the program twice in fresh directories and checks the dimensions, size and exact contents. Both commands work offline with the standard library.

## Licence

[MIT](LICENSE)
