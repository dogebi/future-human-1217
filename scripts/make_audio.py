#!/usr/bin/env python3
"""Typing-only soundtrack for the 112.47s motion piece.

No drone, no pad, no BGM, no continuous pulse — just a short 'ta/da' key click for
each character actually typed on screen (same timings/rates as motion/index.html,
zh render). Deterministic (seeded). Writes ~/motion-work/typing.wav.
"""
import pathlib
import sys
import wave

import numpy as np

BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts"))
import make_motion as MM  # noqa: E402  (reuse language data + timeline)

SR = 48000
DUR = MM.DURATION
OUT = pathlib.Path.home() / "motion-work" / "typing.wav"
LANG = "zh"


def typing_events():
    """Return sorted absolute times of visible typed characters, with char info."""
    ev = []
    for sc in MM.DATA[LANG]:
        if sc["kind"] == "counter":
            continue
        for li, ln in enumerate(sc["lines"]):
            cls = ln["cls"] or ""
            if "pill" in cls:
                continue
            if sc["id"] == "s14":
                # s14 line 0 uses dt 0.5 in the HTML build; line 1 is the pill
                dt = 0.5
            else:
                dt = ln["dt"]
            rate = 42.0 if "row" in cls else 24.0 if ("big" in cls or "huge" in cls) else 28.0
            for k, ch in enumerate(ln["text"]):
                t = sc["at"] + dt + (k + 1) / rate
                if ch in " \u3000":
                    continue  # spaces have no visible glyph / no key click
                ev.append((t, li, k, ch))
    ev.sort(key=lambda x: x[0])
    # keep clicks at least 32 ms apart (avoid machine-gun buzz when lines type fast)
    out = []
    last = -1.0
    for t, li, k, ch in ev:
        if t < last + 0.032:
            t = last + 0.032
        out.append((t, li, k, ch))
        last = t
    return out


def make_click(rng, variant=0):
    """One short typewriter-ish click (~45 ms): thock + noise tick + small metal ping."""
    L = int(0.045 * SR)
    tt = np.arange(L, dtype=np.float64) / SR
    n = rng.standard_normal(L)
    kernel = np.ones(18) / 18.0
    hp = n - np.convolve(n, kernel, mode="same")
    if variant == 0:
        f_thock, f_ping, a_ping = 150.0, 1900.0, 0.22
    else:
        f_thock, f_ping, a_ping = 172.0, 2350.0, 0.17
    pitch = 0.92 + rng.random() * 0.16
    amp = 0.55 + rng.random() * 0.35
    env_thock = np.exp(-tt * 95.0)
    env_noise = np.exp(-tt * 700.0)
    env_ping = np.exp(-tt * 420.0)
    click = (
        0.80 * env_thock * np.sin(2 * np.pi * f_thock * pitch * tt)
        + 0.55 * env_noise * hp
        + a_ping * env_ping * np.sin(2 * np.pi * f_ping * pitch * tt)
    )
    gate = np.clip(tt / 0.0015, 0, 1)  # tiny attack to avoid digital pop
    return (amp * gate * click * 0.42).astype(np.float64)


def main():
    rng = np.random.default_rng(20271217)
    events = typing_events()
    N = int(SR * DUR)
    mix = np.zeros(N, dtype=np.float64)
    for idx, (t, li, k, ch) in enumerate(events):
        i0 = int(t * SR)
        variant = (k + li) % 2 if ch not in "，。、；：？！…”』」）" else 0
        clk = make_click(rng, variant)
        if ch in "，。、；：？！…”』」）":
            clk *= 0.72
        i1 = min(N, i0 + len(clk))
        if i1 > i0:
            mix[i0:i1] += clk[: i1 - i0]

    peak = float(np.max(np.abs(mix))) or 1.0
    mix = mix / peak * 0.55
    pcm = np.int16(np.clip(mix, -1, 1) * 32767)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote", OUT, "events", len(events), "peak_norm", round(peak, 4),
          "first", round(events[0][0], 2), "last", round(events[-1][0], 2))


if __name__ == "__main__":
    main()
