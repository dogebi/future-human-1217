#!/usr/bin/env python3
"""Synthesise an original, restrained ambient bed for the 112.47s motion piece:
low A drone, slow minor pad, soft 191.4 BPM pulse + 8th ticks, low thump on scene cuts.
No sampled/copyrighted material. Writes ~/motion-work/bed.wav (48k mono).
"""
import math
import pathlib
import wave
import numpy as np

SR = 48000
DUR = 112.47
OUT = pathlib.Path.home() / "motion-work" / "bed.wav"
SCENE_STARTS = [0, 8, 18, 25, 37, 50, 58, 63, 72, 78, 90, 95, 102, 107]
BPM = 191.4
BEAT = 60.0 / BPM

N = int(SR * DUR)
t = np.arange(N, dtype=np.float64) / SR

# --- low drone (A1/A2 + fifth), slow beating
drone = (
    0.055 * np.sin(2 * np.pi * 55.0 * t) * (0.82 + 0.18 * np.sin(2 * np.pi * 0.055 * t))
    + 0.030 * np.sin(2 * np.pi * 110.0 * t + 0.4)
    + 0.020 * np.sin(2 * np.pi * 82.41 * t + 1.1)
    + 0.012 * np.sin(2 * np.pi * 110.7 * t + 2.0)
)

# --- slow pad: 8-bar-ish chord cycle (Am -> F -> C -> G low voicings), soft swell
chords = [
    (110.00, 130.81, 164.81),
    (87.31, 110.00, 130.81),
    (98.00, 130.81, 164.81),
    (92.50, 123.47, 146.83),
]
pad = np.zeros(N)
seg = 16.0
for k, start in enumerate(np.arange(0, DUR, seg)):
    f0, f1, f2 = chords[k % len(chords)]
    i0 = int(start * SR)
    i1 = min(N, int((start + seg) * SR))
    tt = t[i0:i1] - start
    # gain envelope: swell in, hold, fade out (overlaps next chord)
    env = np.clip(tt / 3.0, 0, 1) * np.clip((seg - tt) / 3.0, 0, 1)
    env = env ** 1.6
    for f, a in ((f0, 0.020), (f1, 0.013), (f2, 0.010)):
        pad[i0:i1] += a * env * (np.sin(2 * np.pi * f * tt + 0.2 * np.sin(2 * np.pi * 0.17 * tt)) + 0.35 * np.sin(2 * np.pi * (f * 2) * tt + 1.0))

# --- pulse: 4/4 soft kick pulses at 191.4 BPM
pulse = np.zeros(N)
beat_idx = 0
while beat_idx * BEAT < DUR:
    bt = beat_idx * BEAT
    i0 = int(bt * SR)
    L = int(0.30 * SR)
    i1 = min(N, i0 + L)
    if i1 <= i0:
        break
    tt = t[i0:i1] - bt
    accent = 1.0 if beat_idx % 4 == 0 else (0.55 if beat_idx % 2 == 0 else 0.38)
    env = np.exp(-tt * 15.0) * (1 - np.exp(-tt * 800.0))
    f = 46.0 + 38.0 * np.exp(-tt * 24.0)
    pulse[i0:i1] += 0.10 * accent * env * np.sin(2 * np.pi * f * tt)
    beat_idx += 1

# --- 8th-note soft ticks (very quiet, filtered sine)
ticks = np.zeros(N)
step = BEAT / 2.0
k = 0
while k * step < DUR:
    st = k * step
    i0 = int(st * SR)
    L = int(0.03 * SR)
    i1 = min(N, i0 + L)
    if i1 <= i0:
        break
    tt = t[i0:i1] - st
    env = np.exp(-tt * 260.0)
    ticks[i0:i1] += 0.012 * env * (np.sin(2 * np.pi * 2300.0 * tt) + 0.4 * np.sin(2 * np.pi * 3200.0 * tt))
    k += 1

# --- low thump at scene cuts
thump = np.zeros(N)
for sc in SCENE_STARTS:
    i0 = int(sc * SR)
    L = int(1.1 * SR)
    i1 = min(N, i0 + L)
    tt = t[i0:i1] - sc
    env = np.exp(-tt * 4.2) * (1 - np.exp(-tt * 120.0))
    thump[i0:i1] += 0.075 * env * np.sin(2 * np.pi * 43.0 * tt)

mix = drone + pad + pulse + ticks + thump

# gentle high-pass / DC removal via simple difference (blocks DC and sub rumble)
mix = mix - np.mean(mix)
# fade in / out
fi = int(1.2 * SR)
fo = int(2.6 * SR)
mix[:fi] *= np.linspace(0, 1, fi) ** 1.5
mix[-fo:] *= np.linspace(1, 0, fo) ** 1.2

peak = float(np.max(np.abs(mix)))
mix = mix / peak * 0.55
pcm = np.int16(np.clip(mix, -1, 1) * 32767)
OUT.parent.mkdir(parents=True, exist_ok=True)
with wave.open(str(OUT), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", OUT, len(pcm) / SR, "s peak_norm", peak)
