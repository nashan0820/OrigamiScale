"""Origami Scale 折纸音阶: reference code for the specification (docs/spec.md).

Run  python origami_scale.py  to print the standard set (32-4096 Hz, 56 notes).
运行 python origami_scale.py，列出标准音集（32–4096 Hz，56 个音）。

(c) 2026 Nashan0820 <nashan0820@gmail.com>. MIT License.
"""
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


if __name__ == "__main__":
    notes, merged = scale()
    for f in notes:
        print("%8.2f Hz" % f)
    print("%d notes" % len(notes))
    for a, b in merged.items():
        print("merged: %.2f -> %.2f Hz" % (a, b))
