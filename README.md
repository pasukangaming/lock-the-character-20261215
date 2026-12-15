# Lock the Character, Lock the Look

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/pasukangaming/lock-the-character-20261215/rank.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/pasukangaming/lock-the-character-20261215/reward.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

An entry for the make.fun bounty
**[Lock the Character, Lock the Look](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)**.

One dense, reusable AI-video formula (under the 1,000-character gate) that
keeps an original animated character — Pip — recognizable in every shot:
a frozen reference sheet and identity anchors, a shot-prompt template with
negative prompt, concrete lock settings (image-ref strength, LoRA weight,
seed rule, CFG, denoise), end-frame continuity, a single locked voice with
lip-sync to final audio, fixed mix levels in LUFS, finish/export defaults,
and a three-line troubleshooting checklist.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local test
```

Stdlib only. The program asserts the entry is 1–1000 characters before
writing it as UTF-8 text (locally verified: 996 characters).
