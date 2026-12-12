#!/usr/bin/env python3
"""Original procedural soundtrack + SFX for VGC-FT01 (no samples, no external sources).

Writes 48 kHz 16-bit WAVs into assets/audio/. Deterministic (fixed seed).
Music: 120 BPM. Sparse pluck + hats under the problem (0-14.2 s), low drone under
the question (14.2-17.2 s), full bright groove from the solution (17.2 s) to the end,
with a final hit on "Satu design." (27.95 s).
"""
import os
import wave
import numpy as np

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "audio")
rng = np.random.default_rng(20261212)


def write(name, x, peak_db=-3.0):
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    m = np.max(np.abs(x)) or 1.0
    x = x / m * (10 ** (peak_db / 20))
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(OUT, name), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"{name}: {len(x) / SR:.2f}s")


def t_axis(dur):
    return np.arange(int(dur * SR)) / SR


def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def lp_fast(x, fc):
    # vectorised-ish one-pole via scipy-free recursion in blocks (good enough for our lengths)
    return onepole_lp(x, fc)


def hp(x, fc):
    return x - onepole_lp(x, fc)


def env_ad(n, a, d):
    t = np.arange(n) / SR
    e = np.where(t < a, t / max(a, 1e-4), np.exp(-(t - a) / d))
    return e


def note_hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# ---------------------------------------------------------------- instruments
def pluck(midi, dur=0.45, bright=1.0):
    t = t_axis(dur)
    f = note_hz(midi)
    x = (np.sin(2 * np.pi * f * t) + 0.45 * bright * np.sin(2 * np.pi * 2 * f * t) + 0.2 * bright * np.sin(2 * np.pi * 3 * f * t))
    return x * env_ad(len(t), 0.004, 0.16)


def kick(dur=0.35):
    t = t_axis(dur)
    f = 50 + 110 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env_ad(len(t), 0.002, 0.12) + 0.3 * np.sin(2 * np.pi * 2600 * t) * np.exp(-t / 0.004)


def hat(dur=0.06, level=1.0):
    n = int(dur * SR)
    x = hp(rng.standard_normal(n), 7000)
    return level * x * env_ad(n, 0.001, 0.018)


def clap(dur=0.25):
    n = int(dur * SR)
    noise = hp(rng.standard_normal(n), 1200)
    t = np.arange(n) / SR
    e = np.zeros(n)
    for off in (0.0, 0.011, 0.022):
        e += np.where(t >= off, np.exp(-(t - off) / 0.012), 0)
    e += np.where(t >= 0.03, 0.6 * np.exp(-(t - 0.03) / 0.07), 0)
    return noise * e


def bass(midi, dur):
    t = t_axis(dur)
    f = note_hz(midi)
    x = np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)))
    e = np.minimum(1, t / 0.008) * np.exp(-t / (dur * 0.9))
    return x * e


def pad(midis, dur, level=1.0):
    t = t_axis(dur)
    x = np.zeros_like(t)
    for m in midis:
        for det in (-0.08, 0.08):
            f = note_hz(m + det)
            x += np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + np.sin(2 * np.pi * f * t)
    x = lp_fast(x, 1400)
    e = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.3)
    return level * x * np.clip(e, 0, 1)


def place(buf, x, at, gain=1.0):
    i = int(round(at * SR))
    j = min(len(buf), i + len(x))
    if j > i:
        buf[i:j] += gain * x[: j - i]


# ---------------------------------------------------------------- music bed
def music():
    dur = 30.0
    L = np.zeros(int(dur * SR))
    beat = 0.5
    # A: problem world (0 - 14.2): sparse pluck motif + offbeat hats + light kick on 1
    motif = [69, None, 72, None, 76, 74, None, 72]  # A C E D C (8ths)
    t = 0.0
    bar = 0
    while t < 14.2 - 1e-6:
        for k in range(8):
            tt = t + k * beat / 2
            if tt >= 14.2:
                break
            m = motif[k]
            if m is not None and bar % 2 == 0:
                place(L, pluck(m), tt, 0.35)
            elif m is not None:
                place(L, pluck(m - 2), tt, 0.3)
            if k % 2 == 1:
                place(L, hat(), tt, 0.18)
            if k in (0, 4):
                place(L, kick(), tt, 0.5 if k == 0 else 0.35)
        t += 4 * beat
        bar += 1
    # B: question (14.2 - 17.2): low drone, almost silent
    drone = pad([45, 52], 3.1, 0.35)
    place(L, drone, 14.2)
    # C: solution (17.2 - 30): full groove, progression C G Am F (2 bars each chord = 4 s)
    prog = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
    t0 = 17.2
    nbeats = int((30.0 - t0) / beat)
    for b in range(nbeats):
        tt = t0 + b * beat
        chord = prog[(b // 4) % 4]
        place(L, kick(), tt, 0.7)
        if b % 2 == 1:
            place(L, clap(), tt, 0.32)
        place(L, hat(level=1.0), tt + beat / 2, 0.22)
        place(L, bass(chord[0], beat * 0.9), tt, 0.3)
        # bright pluck arpeggio on 8ths
        for k in range(2):
            m = chord[1][(b * 2 + k) % 3] + 12
            place(L, pluck(m, 0.35, 1.2), tt + k * beat / 2, 0.22)
        if b % 4 == 0:
            place(L, pad(chord[1], beat * 4, 0.06), tt)
    # final resolve after the payoff: long chord from 27.95, groove continues lightly underneath
    place(L, pad([60, 64, 67, 72], 2.0, 0.12), 27.95)
    # gentle tail fade
    n = len(L)
    fade = np.ones(n)
    fs = int(29.6 * SR)
    fade[fs:] = np.linspace(1, 0, n - fs)
    L *= fade
    # small stereo width from a short delay on the right channel
    R = np.concatenate([np.zeros(int(0.012 * SR)), L])[:n]
    return np.stack([0.9 * L + 0.1 * R, 0.1 * L + 0.9 * R], axis=1)


# ---------------------------------------------------------------- effects
def whoosh(dur=0.35, f0=600, f1=3500, rev=False):
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    # sweeping band: crossfade two low-passed copies
    lo = onepole_lp(noise, f0)
    hi = onepole_lp(noise, f1) - onepole_lp(noise, f0 * 0.6)
    k = t / dur
    x = (1 - k) * lo + k * hi
    e = np.sin(np.pi * np.clip(k, 0, 1)) ** 1.5
    x = x * e
    return x[::-1] if rev else x


def pop(f=900, dur=0.12):
    t = t_axis(dur)
    fr = f * (1 + 1.2 * np.exp(-t / 0.01))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env_ad(len(t), 0.001, 0.03)


def tick(dur=0.03, f=3200):
    t = t_axis(dur)
    return np.sin(2 * np.pi * f * t) * np.exp(-t / 0.004) + 0.3 * hp(rng.standard_normal(len(t)), 4000) * np.exp(-t / 0.003)


def impact(dur=0.7):
    t = t_axis(dur)
    body = np.sin(2 * np.pi * np.cumsum(45 + 90 * np.exp(-t / 0.05)) / SR) * np.exp(-t / 0.22)
    crack = onepole_lp(rng.standard_normal(len(t)), 2500) * np.exp(-t / 0.03)
    return 0.9 * body + 0.7 * crack


def thunk(dur=0.45):
    t = t_axis(dur)
    body = np.sin(2 * np.pi * np.cumsum(70 + 60 * np.exp(-t / 0.03)) / SR) * np.exp(-t / 0.09)
    knock = onepole_lp(rng.standard_normal(len(t)), 900) * np.exp(-t / 0.02)
    clank = np.sin(2 * np.pi * 1180 * t) * np.exp(-t / 0.05) * 0.25
    return body + 0.6 * knock + clank


def hiss(dur=1.1):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = hp(rng.standard_normal(n), 3000)
    e = np.minimum(1, t / 0.05) * np.exp(-t / 0.45)
    return x * e


def riser(dur=1.5):
    t = t_axis(dur)
    f = 200 * (8 ** (t / dur))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    noise = hp(rng.standard_normal(len(t)), 2000)
    e = (t / dur) ** 2
    return (0.5 * tone + 0.6 * noise) * e


def sequence(times, unit):
    dur = times[-1] + len(unit) / SR + 0.05
    buf = np.zeros(int(dur * SR))
    for tt in times:
        place(buf, unit, tt)
    return buf


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    write("music-bed.wav", music(), peak_db=-3.0)
    write("whoosh-a.wav", whoosh(0.32, 500, 3800), -4)
    write("whoosh-b.wav", whoosh(0.42, 350, 2600), -4)
    write("whoosh-c.wav", whoosh(0.28, 800, 5200, rev=True), -5)
    write("pop-a.wav", pop(950), -5)
    write("pop-b.wav", pop(720), -5)
    write("pop-c.wav", pop(1200), -6)
    write("impact.wav", impact(), -2)
    write("thunk.wav", thunk(), -2)
    write("hiss.wav", hiss(), -9)
    write("riser.wav", riser(1.5), -6)
    write("ticks-counter.wav", sequence([i * 0.16 for i in range(7)], tick()), -9)
    write("ticks-slot.wav", sequence([i * 0.15 for i in range(12)], tick(0.025, 2400)), -13)
    write("ticks-colour.wav", sequence([0, 0.35, 0.7], tick(0.04, 1800)), -8)
