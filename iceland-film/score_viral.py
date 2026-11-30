#!/usr/bin/env python3
"""Stems for the 30 s TikTok cut: tiktok/assets/audio/music.wav and ambience.wav.

Same instruments and key as score.py (D minor, 100 BPM), re-arranged on the 50-beat cut:
hook 0-2.4, journey 2.4-21.6 building, a held breath at 21.2, the drop at 21.6 (beat 36),
then thinning into the aurora so the end can loop back to the hook.
Sound effects (impacts, whooshes, riser) are NOT here: they are clips in the HyperFrames
project, on their own lane, so they can be moved there.
"""
import os
import wave

import numpy as np

import score as S

BEAT = S.BEAT
TOTAL = 50 * BEAT                       # 30.0 s
DROP = 36 * BEAT                        # 21.6 s
S.DUR = TOTAL + 0.4
S.N = N = int(S.DUR * S.SR)
place, pad, keys, drum, tick, note, env, t_axis = S.place, S.pad, S.keys, S.drum, S.tick, S.note, S.env, S.t_axis
HERE = os.path.dirname(os.path.abspath(__file__))


def music_stem():
    music = np.zeros((2, N)); drums = np.zeros((2, N))
    bar = 4 * BEAT
    chords = [(50, 57, 62, 65), (46, 53, 58, 62), (53, 57, 60, 65), (48, 55, 60, 64)]
    roots = [38, 34, 41, 36]
    for b in range(13):
        at = b * bar
        if at >= TOTAL:
            break
        after = at >= DROP - .01
        level = .22 if b == 0 else (.46 if after else .24 + .02 * b)
        ch = chords[b % 4] + ((chords[b % 4][1] + 12, chords[b % 4][3] + 12) if after else ())
        place(music, pad(ch, bar * 1.6, min(.25 + .07 * b, 1.0)), max(at - .25, 0), level)
        if b >= 1:
            sub = np.sin(2 * np.pi * note(roots[b % 4]) * t_axis(bar * 1.05)) * env(bar * 1.05, .08, .5)
            place(drums, sub, at, .34 if after else .2)
    motif = [(0, 69), (1.5, 65), (2, 62), (3, 64), (4, 65), (5.5, 62), (6, 58), (7, 60),
             (8, 69), (9.5, 72), (10, 65), (11, 67), (12, 64), (13.5, 67), (14, 60), (15, 62)]
    for start_bar, vel, octave in ((1, .34, False), (5, .44, False), (9, .62, True)):
        for bt, m in motif:
            at = start_bar * bar + bt * BEAT
            if at > TOTAL - 1.6 or (not octave and at >= DROP - .7):
                continue
            place(music, keys(m, vel=vel), at, .5, pan=-.15)
            if octave:
                place(music, keys(m + 12, vel=vel * .55), at, .5, pan=.25)
    for b in range(4, 36):                              # pulse builds from the title to the drop
        at = b * BEAT
        if at >= DROP - .45:
            break
        g = .2 + .45 * (b - 4) / 32
        if b % 2 == 0:
            place(drums, drum(), at, g * .8)
        if b % 4 == 3 and b > 14:
            place(drums, drum(.5, 150, 70), at + .5 * BEAT, g * .45)
        for sub in (0, .5):
            place(drums, tick(), at + sub * BEAT, g * .16, pan=.4 if sub else -.4)
    for b in range(36, 46):                             # payoff groove 21.6-27.6
        at = b * BEAT; k = b - 36
        fade = 1.0 if b < 42 else .55
        if k % 4 in (0, 2):
            place(drums, drum(.9, 110, 46), at, .78 * fade)
        if k % 8 in (3, 7):
            place(drums, drum(.5, 150, 70), at + .5 * BEAT, .4 * fade)
        for sub in (0, .5):
            place(drums, tick(), at + sub * BEAT, .1 * fade, pan=.4 if sub else -.4)
    mix = S.reverb(music, 3.4, .5) + S.reverb(drums, 1.8, .14)
    t = np.arange(N) / S.SR
    mix *= 1 - .95 * np.clip((t - (DROP - .4)) / .04, 0, 1) * np.clip((DROP - t) / .02, 0, 1)
    mix *= np.clip((TOTAL - t) / 1.4, 0, 1) ** 1.3      # out by 30.0 for a clean loop
    return mix


def ambience_stem():
    t = np.arange(N) / S.SR

    def window(a, b, ramp=.5):
        return np.clip((t - a) / ramp, 0, 1) * np.clip((b - t) / ramp, 0, 1)
    amb = np.zeros((2, N))
    lfo = .55 + .45 * np.sin(2 * np.pi * .13 * t + 1) * np.sin(2 * np.pi * .05 * t)
    for c in range(2):
        amb[c] += S.band_noise(S.DUR, 180, 900, .5)[:N] * lfo * .05
        water = S.band_noise(S.DUR, 90, 6000, .55)[:N]
        amb[c] += water * (window(0, 1.2, .05) * .5 + window(15.0, 16.2, .12) * .4
                           + window(18.6, DROP - .4, .8) * .42 + window(DROP, 24.6, .1) * .55) * .16
    amb *= 1 - .95 * window(DROP - .4, DROP, .03)
    amb *= np.clip((TOTAL - t) / .6, 0, 1)
    return amb


def write(path, x, peak_db):
    x = x / (np.abs(x).max() + 1e-9) * 10 ** (peak_db / 20)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(S.SR)
        w.writeframes((x.T * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    out = os.path.join(HERE, "tiktok", "assets", "audio")
    os.makedirs(out, exist_ok=True)
    m = music_stem()
    m = np.tanh(m / (np.abs(m).max() + 1e-9) * 2.0) / np.tanh(2.0)
    write(os.path.join(out, "music.wav"), m, -1.5)
    write(os.path.join(out, "ambience.wav"), ambience_stem(), -6.0)
    print("wrote music.wav and ambience.wav", f"{N / S.SR:.2f}s")
