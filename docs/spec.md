# Origami Scale Specification

[中文](spec.zh-CN.md) · Version 1.0 · © 2026 Nashan0820 (nashan0820@gmail.com) · [CC BY-SA 4.0](../LICENSE)

The Origami Scale (折纸音阶) turns the folding of an A4 sheet into pitch: **pitch = root + the paper’s long side**. Each fold shrinks the long side to 1/√2, and the note moves one step closer to the root.

The scale extends up and down by ×2 and ÷2, and neighboring notes the ear cannot tell apart are merged. Under this specification, the standard set from 32 to 4096 Hz has 56 notes.

The English and Chinese versions are both official. If they ever differ, the formulas and the reference code decide.

## Three principles

- **Uneven**: within one sheet, each step is √2 times as wide in Hz as the one below it. The bottom step is fixed at R/8.
- **Self-similar**: shrink the scale to 1/√2 around the root, and every note lands on the next note down.
- **Good to the ear**: two folds halve the sheet exactly and √2 cancels out, so every other fold gives a whole-number ratio.

## 1. The basic scale: one sheet, ten notes

![An A4 sheet folded eight times, each piece marked with its fold number and frequency](../diagrams/folded-sheet.svg)

The root is R = 256 Hz, and the full sheet’s long side is 2R = 512 Hz. The fold number k runs from 0 to 8, plus the root itself:

```math
f_k = R\left(1 + 2\cdot 2^{-k/2}\right),\quad k = 0,1,\dots,8;\qquad f_{\text{root}} = R
```

| Fold | Frequency (Hz) | Ratio to root | Cents | Side |
|---|---|---|---|---|
| 0 (full sheet) | 768.00 | 3 | 1902.0 | white |
| 1 | 618.04 | 1+√2 | 1525.9 | red |
| 2 | 512.00 | 2 | 1200.0 | white |
| 3 | 437.02 | 1+√2/2 | 925.9 | red |
| 4 | 384.00 | 3/2 | 702.0 | white |
| 5 | 346.51 | 1+√2/4 | 524.1 | red |
| 6 | 320.00 | 5/4 | 386.3 | white |
| 7 | 301.25 | 1+√2/8 | 281.8 | red |
| 8 | 288.00 | 9/8 | 203.9 | white |
| root | 256.00 | 1 | 0 | white |

- **White notes** (even folds and the root) form the whole-number ratios 8∶9∶10∶12∶16∶24. Use them for harmony.
- **Red notes** (odd folds) are irrational ratios containing √2. Use them for passing notes, slides and color.
- **Stop at fold 8**: the last 32 Hz stays unfolded, which leaves a 9/8 whole tone. For finer folds, see the micro-fold layer in section 2.

## 2. Extending the scale: change the paper, ×2 each way

To go up a layer, take paper two sizes larger (×2). To go down a layer, take paper two sizes smaller (÷2). Fold k of sheet n is:

```math
f(n,k) = 2^{n}\cdot 256\left(1 + 2\cdot 2^{-k/2}\right),\quad n \in \mathbb{Z}
```

![The extension in both directions, sheet n from −4 to +3](../diagrams/extension.svg)

1. **The step is always ×2, never ×√2.** Only a difference of two paper sizes (two folds) cancels √2 and keeps white notes on white notes.
2. **Duplicate notes count once.** Fold 0 of sheet n equals fold 4 of sheet n+1, and fold 2 of sheet n equals the root of sheet n+1. The frequencies are identical.
3. **Stop at 32 Hz below and 4096 Hz above.** Melodic pitch is hard to follow below about [30 Hz](https://www.pdn.cam.ac.uk/node/469), and for pure tones above about [4–5 kHz](https://pmc.ncbi.nlm.nih.gov/articles/PMC3088642). Notes beyond the range still follow the formula, but use them only as sound effects.
4. **Use only the part of each sheet inside the range.** Covering 32–4096 Hz takes eight sheets, n = −4 to +3.

### Once extended, the octave closes

Every complete octave contains the same eight degrees, repeating at 2∶1:

| Degree | Ratio to octave start | Cents | Origin (fewest folds) | Side | To next degree (cents) |
|---|---|---|---|---|---|
| 1 | 1 | 0.0 | fold 2 | white | 203.9 |
| 2 | 9/8 | 203.9 | fold 8 | white | 77.9 |
| 3 | 1+√2/8 | 281.8 | fold 7 | red | 44.1 |
| 4 | (1+√2)/2 | 325.9 | fold 1 | red | 60.4 |
| 5 | 5/4 | 386.3 | fold 6 | white | 137.8 |
| 6 | 1+√2/4 | 524.1 | fold 5 | red | 177.9 |
| 7 | 3/2 | 702.0 | fold 0 | white | 223.9 |
| 8 | 1+√2/2 | 925.9 | fold 3 | red | 274.1 |

### Two optional layers

- **Micro-folds (inward)**: keep folding the same sheet from fold 9. The notes approach the root but never pass below it, so this layer adds density, not range. Add folds one at a time until a new note is closer to the previous fold than the threshold T in section 3. With a 256 Hz root, this ends at fold 15 (258.83 Hz).
- **Transposition (×3, ÷3)**: multiply or divide the whole scale by 3, and the three copies join end to end. A few notes match standard notes exactly. The rest are at least 20 cents away and cannot be merged, so this layer counts as a transposition and stays outside the standard set.

## 3. Merging: if the ear cannot tell, it is one note

Two notes merge when their frequency difference is smaller than the threshold T. T depends on the sound and on the frequency f, taken from the lower of the two notes:

| Sound | Threshold T | Crossover |
|---|---|---|
| Complex tones (instruments, voice) | 1 Hz or 5 cents, whichever is larger | about 346 Hz |
| Pure tones (sine waves) | 3 Hz or 10 cents, whichever is larger | about 518 Hz |

The pure-tone row follows common [hearing data](https://en.wikipedia.org/wiki/Just-noticeable_difference): about 3 Hz below 500 Hz, and about 0.6% (10 cents) above 1000 Hz. The complex-tone row is a convention of this specification, because the ear is more sensitive to complex tones.

### Procedure

1. **Remove duplicates**: notes with exactly the same frequency count as one.
2. **Set priority**: white notes come before red notes. On the same side, fewer folds come first. If still tied, the lower frequency comes first.
3. **Add notes in order**: keep a note if it is at least T away from every note already kept. Otherwise merge it into the nearest kept note.
4. **Never average**: a merged note takes the kept note’s original frequency, so every note can still be computed from the formula.
5. **No chains**: compare only with kept notes. A≈B and B≈C does not merge A with C.
6. **Keep the degree numbers**: a merged degree can still be written in a score. It sounds at the kept note’s frequency.

### Exception: do not merge notes that sound together

Two notes that seem identical one after the other still produce [beats](https://en.wikipedia.org/wiki/Just-noticeable_difference) when they sound together, at a rate equal to their frequency difference. 37.66 and 38.63 Hz together pulse about once a second. To use this effect in a piece, mark the notes as a “beating pair” and keep both.

### Results

The narrowest pair is degrees 3 and 4. They are always 44.1 cents apart, but the difference in Hz halves with each octave down, so merging happens only at the very bottom.

| Sound | Notes merged | Notes left |
|---|---|---|
| Complex tones (standard) | 37.66 → 38.63 | 56 |
| Pure tones | 37.66 → 36; 38.63 → 40; 77.25 → 80 | 54 |
| No merging | none | 57 |

These are practical thresholds for ordinary listeners, not the limits of hearing. Sensitive listeners can tell apart about [1–3 cents](https://arxiv.org/pdf/2307.00084), and in low notes rich in overtones a 44-cent difference may be audible in the upper partials. For strict work, use the unmerged set of 57 notes.

## 4. The standard set: 32–4096 Hz, 56 notes

Merged with the complex-tone threshold. Values are in Hz, rounded to two decimals. Degrees 1, 2, 5 and 7 are white; 3, 4, 6 and 8 are red.

| Zone | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1 | 32.00 | 36.00 | merged into 4 | 38.63 | 40.00 | 43.31 | 48.00 | 54.63 |
| 2 | 64.00 | 72.00 | 75.31 | 77.25 | 80.00 | 86.63 | 96.00 | 109.25 |
| 3 | 128.00 | 144.00 | 150.63 | 154.51 | 160.00 | 173.25 | 192.00 | 218.51 |
| 4 | 256.00 | 288.00 | 301.25 | 309.02 | 320.00 | 346.51 | 384.00 | 437.02 |
| 5 | 512.00 | 576.00 | 602.51 | 618.04 | 640.00 | 693.02 | 768.00 | 874.04 |
| 6 | 1024.00 | 1152.00 | 1205.02 | 1236.08 | 1280.00 | 1386.04 | 1536.00 | 1748.08 |
| 7 | 2048.00 | 2304.00 | 2410.04 | 2472.15 | 2560.00 | 2772.08 | 3072.00 | 3496.15 |
| 8 | 4096.00 |  |  |  |  |  |  |  |

## 5. Notation and files

- **In a score**: degree@zone. 301.25 Hz is written 3@4, and the 256 Hz reference is 1@4.
- **By origin**: [sheet, fold]. The same 301.25 Hz is [0, 7]. 309.02 Hz comes from the sheet two sizes smaller and is written [−1, 1].
- **Western note names are only approximate**: 256 Hz is about 38 cents below C4 at A=440, so do not mix the two systems.

### Scala tuning file

The eight-note form repeats at the octave and is stored as .scl, with the reference set to 256 Hz. The merging rule depends on frequency, which .scl cannot express, so the playing software has to apply it. The file is [`tuning/origami-scale-octave.scl`](../tuning/origami-scale-octave.scl).

```text
! origami-scale-octave.scl
!
Origami Scale, octave form: A4 folds closed under x2 and /2; period 2/1; base 256 Hz
 8
!
 203.91000
 281.80870
 325.86396
 386.31371
 524.10215
 701.95500
 925.86396
 2/1
```

### Reference code

This Python extends and merges the scale. The defaults give 56 notes, `hz=3, cents=10` gives 54, and `hz=0, cents=0` gives 57. The same code is in [`code/origami_scale.py`](../code/origami_scale.py).

```python
from math import sqrt

def scale(lo=32, hi=4096, hz=1, cents=5):
    notes = {}
    for n in range(-12, 13):                # sheet number 纸号
        R = 256 * 2.0**n
        for k in list(range(9)) + [None]:   # folds 0-8 and the root 折 0–8 与底音
            f = R if k is None else R * (1 + 2 * 2**(-k/2))
            if lo - 1e-9 <= f <= hi + 1e-9:
                rank = (0 if k is None else k % 2, 99 if k is None else k)
                key = round(f, 6)           # same frequency, one note 同频归一
                notes[key] = min(rank, notes.get(key, rank))
    kept, merged = [], {}
    for f in sorted(notes, key=lambda f: (notes[f], f)):
        near = min(kept, key=lambda g: abs(g - f), default=None)
        T = 0 if near is None else max(hz, min(f, near) * (2**(cents/1200) - 1))
        if near is not None and abs(near - f) < T:
            merged[f] = near
        else:
            kept.append(f)
    return sorted(kept), merged
```

## 6. Relation to earlier work

A first search found no identical scale, but several of its parts have clear precedents. The search was limited, so this should not be called “the first”.

| Precedent | In common | Different |
|---|---|---|
| Harmonic series, just intonation | The white notes are its 8∶9∶10∶12 | No red notes |
| [Bohlen–Pierce scale](https://en.wikipedia.org/wiki/Bohlen%E2%80%93Pierce_scale) | One sheet also spans 3∶1 | Divides 3∶1 into 13 steps |
| [833 cents scale](https://en.wikipedia.org/wiki/833_cents_scale) | Generated from one irrational ratio, with attention to combination tones | Uses the golden ratio and repeats every 833 cents |
| [Silver-ratio scale](https://yahootuninggroupsultimatebackup.github.io/tuning/topicId_83213.html) (2009 forum post) | Also “1 plus a shrinking geometric amount” | Generated by √2−1, with different notes |
| [√2 timbres](https://en.xen.wiki/w/User:Arseniiv/Timbres) | Uses powers of √2 and 1+√2 | Applies them to overtones, not to a scale |

## 7. Still to verify

- [ ] Listening test: play degrees 3 and 4 of zone 1 one after the other as pure tones, plucked strings and long notes, and check whether listeners really cannot tell them apart
- [ ] Complex-tone threshold: use results from several listeners to keep 1 Hz and 5 cents, or tighten them
- [ ] Ask the microtonal community whether an identical scale already exists
