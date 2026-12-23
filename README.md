# Clearly Not Me

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/Alim-14-code/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d-r1/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/Alim-14-code/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d-r1/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

A ginger cat sits upright with neat paws and huge wide innocent eyes glancing pointedly away, while a tipped deep-blue mug spills glossy coffee pooling toward the camera on a light wood table against a warm wall. Soft window light, generous negative space, zero text — pure plausible deniability.

## Run

```bash
# Uses MAKEFUN_OUTPUT_DIR if set, else OUTPUT_DIR, else /output
python3 main.py
```

Output: `entry.png` (PNG, ≤1024×1024, ≤1 MiB) written to the chosen output directory.

## Verify

```bash
MAKEFUN_OUTPUT_DIR=/tmp/test python3 main.py
file /tmp/test/entry.png
```

The script validates the bundled PNG (magic bytes, IHDR dimensions, size limit) before copying.