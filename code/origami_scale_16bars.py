# -*- coding: utf-8 -*-
"""Falling Paper 《落纸》
Origami Scale (折纸音阶), two voices, 16 bars, 4/4, 72 BPM.

Uses only the standard library. Run:  python origami_scale_16bars.py
Writes origami_scale_16bars.wav (44.1 kHz, 16-bit, stereo) and origami_scale_16bars_events.csv

只用标准库。运行：python origami_scale_16bars.py
输出 origami_scale_16bars.wav（44.1 kHz、16 bit、立体声）和 origami_scale_16bars_events.csv

(c) 2026 Nashan0820 <nashan0820@gmail.com>. Code: MIT. The composition: CC BY-SA 4.0.
"""
import math
import struct
import wave

SR, BPM, BEATS = 44100, 72, 4
BEAT = 60.0 / BPM
OUT = "origami_scale_16bars"

# ---------- 1. Tuning ----------
R = 256.0
Q = math.sqrt(2)
RATIO = {1: 1.0, 2: 9 / 8, 3: 1 + Q / 8, 4: (1 + Q) / 2,
         5: 5 / 4, 6: 1 + Q / 4, 7: 3 / 2, 8: 1 + Q / 2}
WHITE = {1, 2, 5, 7}


def parse(name):
    """'W1@4' / 'r4@4' -> (degree, zone). W = white, r = red; also checks that they match."""
    deg, zone = int(name[1]), int(name[3:])
    assert name[0] == ("W" if deg in WHITE else "r"), "wrong side (W/r): " + name
    return deg, zone


def freq(name):
    deg, zone = parse(name)
    return R * RATIO[deg] * 2.0 ** (zone - 4)


def step_index(name):
    """Degree and zone on one line; neighboring degrees differ by 1."""
    deg, zone = parse(name)
    return zone * 8 + deg


# ---------- 2. Score ----------
CHORDS = [["W1@3", "W7@3", "W5@4"],            # 2:3:5
          ["W1@3", "W7@3", "W2@4"],            # 4:6:9
          ["W5@3", "W1@4", "W7@4"],            # 5:8:12
          ["W1@3", "W5@3", "W7@3", "W1@4"]]    # 4:5:6:8

# One row per bar: (note, length in beats), 4 beats in total
MELODY = [
    # A: the theme falls from the major third to the root
    [("W5@4", 1.5), ("r4@4", .25), ("r3@4", .25), ("W2@4", 1), ("W1@4", 1)],
    [("W2@4", 1), ("W5@4", 1), ("W7@4", 2)],
    [("W1@5", 1.5), ("r8@4", .5), ("W7@4", 2)],
    [("W7@4", 1.5), ("r6@4", .5), ("W5@4", 2)],
    # B: the same steps, climbing
    [("W5@4", .75), ("r6@4", .25), ("W7@4", .75), ("r8@4", .25), ("W1@5", 2)],
    [("W2@5", 1.5), ("W1@5", .5), ("W7@4", 2)],
    [("W1@5", 1), ("W2@5", .75), ("r3@5", .125), ("r4@5", .125), ("W5@5", 2)],
    [("W5@5", 1.25), ("r4@5", .25), ("r3@5", .25), ("W2@5", .25), ("W1@5", 2)],
    # C: the highest point, with the most red notes
    [("W7@5", 1.5), ("r6@5", .5), ("W5@5", 2)],
    [("W5@5", .5), ("r4@5", .25), ("r3@5", .25), ("W2@5", 1),
     ("W1@5", .75), ("r8@4", .25), ("W7@4", 1)],
    [("W7@4", .75), ("r8@4", .25), ("W1@5", 1), ("W2@5", .75),
     ("r3@5", .125), ("r4@5", .125), ("W5@5", 1)],
    [("W7@5", .75), ("r6@5", .25), ("W5@5", 1), ("W1@5", 2)],
    # D: the theme returns and completes the descent
    [("W5@4", 1.5), ("r4@4", .25), ("r3@4", .25), ("W2@4", 1), ("W1@4", 1)],
    [("W2@4", 1), ("W5@4", 1), ("W7@4", 1.5), ("r8@4", .5)],
    [("W1@5", .75), ("r8@4", .25), ("W7@4", .75), ("r6@4", .25), ("W5@4", 2)],
    [("W5@4", .5), ("r4@4", .25), ("r3@4", .25), ("W2@4", 1), ("W1@4", 2)],
]


def melody_events():
    ev = []
    for b, bar in enumerate(MELODY):
        pos = 0.0
        for name, dur in bar:
            ev.append(dict(bar=b + 1, pos=pos, name=name, f=freq(name), dur=dur))
            pos += dur
    return ev


def check(ev):
    """Check every composition rule; raise an error if one is broken."""
    assert len(MELODY) == 16
    for b, bar in enumerate(MELODY):
        assert abs(sum(d for _, d in bar) - BEATS) < 1e-9, "bar %d is not 4 beats long" % (b + 1)
        assert bar[0][0][0] == "W", "a bar must start on a white note"
    for chord in CHORDS:
        assert all(n[0] == "W" for n in chord), "the accompaniment uses white notes only"
    for i in range(0, 16, 4):                                   # each four-bar phrase
        assert MELODY[i][0][0][1] in "157" and MELODY[i + 3][-1][0][1] in "157"
    for i, e in enumerate(ev):
        assert parse(e["name"])[1] in (4, 5), "the melody stays in zones 4 and 5"
        if e["name"][0] == "r":
            assert e["pos"] % 1 != 0, "a red note may not fall on a beat: %s" % e
            assert e["dur"] <= .5, "a red note may not be long"
            a, c = step_index(ev[i - 1]["name"]), step_index(ev[i + 1]["name"])
            s = step_index(e["name"])
            assert (a - s, s - c) in ((1, 1), (-1, -1)), "a red note must pass by step in one direction"
    degs = [parse(e["name"])[0] for e in ev]
    for a, b, c in zip(degs, degs[1:], degs[2:]):
        assert (a, b, c) not in ((3, 4, 3), (4, 3, 4)), "no turning back and forth between degrees 3 and 4"
    return True


def write_table(ev, path):
    with open(path, "w", encoding="utf-8-sig") as fh:
        fh.write("bar,meter,beat,voice,chord (white),note,frequency (Hz),length (beats)\n")
        for b in range(16):
            ch = CHORDS[b % 4]
            label = " + ".join(ch)
            for j, n in enumerate(ch):                          # chord notes enter every half beat and last to the end of the bar
                fh.write("%d,4/4,%g,accompaniment,%s,%s,%.4f,%g\n"
                         % (b + 1, 1 + j * .5, label, n, freq(n), 4 - j * .5))
            for e in ev:
                if e["bar"] == b + 1:
                    fh.write("%d,4/4,%g,melody,%s,%s,%.4f,%g\n"
                             % (b + 1, e["pos"] + 1, label, e["name"], e["f"], e["dur"]))


# ---------- 3. Synthesis ----------
def add_note(L, Rr, t0, dur, f, amp, pan, partials, attack, release, decay, f_from=None, glide=0.0):
    """A sine plus a few overtones; higher ones fade faster. f_from: slide in from that frequency."""
    n0, n, nr = int(t0 * SR), int(dur * SR), int(release * SR)
    na, ng = max(1, int(attack * SR)), int(glide * SR)
    gl, gr = amp * math.cos(pan * math.pi / 2), amp * math.sin(pan * math.pi / 2)
    phase, w, two_pi = 0.0, 1.0 / SR, 2 * math.pi
    lr = math.log(f_from / f) if f_from else 0.0
    sin, exp = math.sin, math.exp
    k_env = exp(-w / decay)
    k_par = [exp(-w * r / 0.9) for r, _ in partials]
    env, par = 1.0, [a for _, a in partials]
    rs = [r for r, _ in partials]
    idx = range(len(rs))
    for i in range(n + nr):
        fi = f * exp(lr * (1 - i / ng)) if f_from and i < ng else f
        phase += two_pi * fi * w
        s = 0.0
        for j in idx:
            s += par[j] * sin(phase * rs[j])
            if rs[j] > 1:
                par[j] *= k_par[j]
        g = env
        if i < na:
            g *= 0.5 - 0.5 * math.cos(math.pi * i / na)
        if i >= n:
            x = 1 - (i - n) / nr
            g *= x * x
        env *= k_env
        p = n0 + i
        if p < len(L):
            L[p] += s * g * gl
            Rr[p] += s * g * gr


def render(ev):
    total = int((16 * BEATS * BEAT + 3.0) * SR)
    L, Rr = [0.0] * total, [0.0] * total
    # Accompaniment: a held bass note, then the chord as a broken arpeggio
    for b in range(16):
        ch = CHORDS[b % 4]
        for j, n in enumerate(ch):
            off = j * 0.5 * BEAT
            add_note(L, Rr, b * BEATS * BEAT + off, BEATS * BEAT - off, freq(n),
                     0.105 if j == 0 else 0.085, 0.3 + 0.4 * j / (len(ch) - 1),
                     [(1, 1.0), (2, 0.16)], 0.12 if j == 0 else 0.05, 0.4, 5.0)
    # Melody: 45 ms slides into and out of red notes
    for i, e in enumerate(ev):
        t = ((e["bar"] - 1) * BEATS + e["pos"]) * BEAT
        prev = ev[i - 1] if i else None
        slide = prev and "r" in (prev["name"][0], e["name"][0])
        accent = 1.0 if e["pos"] in (0.0, 2.0) else (0.72 if e["name"][0] == "r" else 0.88)
        add_note(L, Rr, t, e["dur"] * BEAT, e["f"], 0.30 * accent, 0.5,
                 [(1, 1.0), (2, 0.24), (3, 0.10)], 0.030, 0.4 if e["name"][0] == "W" else 0.12,
                 2.2, prev["f"] if slide else None, 0.045 if slide else 0.0)
    # A faint left/right echo; the two delay times are √2 apart
    dl, dr = int(0.331 * SR), int(0.331 * Q * SR)
    for i in range(total):
        if i >= dl:
            L[i] += 0.16 * L[i - dl]
        if i >= dr:
            Rr[i] += 0.16 * Rr[i - dr]
    return L, Rr


def save(L, Rr, path):
    peak = max(max(abs(x) for x in L), max(abs(x) for x in Rr))
    g = 0.89 / peak * 32767
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        for i in range(0, len(L), 8192):
            buf = []
            for a, b in zip(L[i:i + 8192], Rr[i:i + 8192]):
                buf.append(int(a * g))
                buf.append(int(b * g))
            w.writeframes(struct.pack("<%dh" % len(buf), *buf))


if __name__ == "__main__":
    events = melody_events()
    check(events)
    print("All rules passed: %d melody notes, %d of them red"
          % (len(events), sum(e["name"][0] == "r" for e in events)))
    write_table(events, OUT + "_events.csv")
    print("Rendering, this can take up to a minute...")
    save(*render(events), OUT + ".wav")
    print("Done: %s.wav" % OUT)
