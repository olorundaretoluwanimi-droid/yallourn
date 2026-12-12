#!/usr/bin/env python3
"""Score, foley and narration for Works Town Ep. 4, "They Dug Up This Australian Town for the Coal Under It" (Yallourn) → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (original, written in code; F major / D minor, 66 BPM): ONE score on ONE continuous bar grid from the first note to the credits.
  Each chapter has its own colour (instruments and voicing) but the chord of every bar comes from one global timeline, so when a
  chapter changes, the old colour fades out over two bars while the new one fades in on the same chords: no stops, no silences,
  never two tunes at once. The chapter cards are silent (no voice), so the chapter's tune starts on the card's downbeat.
  Cold open: D minor cellos. 1 the model town: warm piano and strings, the theme. 2 the Commission's town: harp, clarinet. 3 the notice:
  a low D drone, sparse piano, a far horn. 4 the houses leave: a moving piano pulse. 5 the last house: solo piano. 6 now: the theme again, quieter.
Sound marks (synthesised, the Works Town family): soft shutter on photos, paper for quote cards, low thump on chapter cards, stamps, room tone,
  the Works Town ident under the title. No engine or truck sounds (user: leave them out).
Balance: every voice line levelled alike (narrator and the quote voices); score evened (−4/+3 dB) and ducked under speech."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
from scipy.signal import fftconvolve
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(44); np.random.seed(44)
BPM = 66; BEAT = 60 / BPM; BAR = 4 * BEAT
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'F': ('F1', ['A3', 'C4', 'F4']), 'Dm': ('D2', ['A3', 'D4', 'F4']), 'Bb': ('Bb1', ['F3', 'Bb3', 'D4']), 'C': ('C2', ['G3', 'C4', 'E4']),
      'Gm': ('G1', ['G3', 'Bb3', 'D4']), 'Am': ('A1', ['A3', 'C4', 'E4']), 'A': ('A1', ['A3', 'C#4', 'E4'])}
PROG = {'maj': ['F', 'Dm', 'Bb', 'C'], 'maj2': ['F', 'Am', 'Bb', 'C'], 'min': ['Dm', 'Bb', 'Gm', 'A'], 'drone': ['Dm', 'Dm', 'Bb', 'Dm'], 'solo': ['Dm', 'Bb', 'F', 'C']}
TUNE = [(0, 'F4', 1), (1, 'A4', 1), (2, 'C5', 2), (4, 'D5', 1), (5, 'C5', 1), (6, 'A4', 2), (8, 'Bb4', 1), (9, 'A4', 1), (10, 'G4', 2), (12, 'F4', 3)]
TUNE_MIN = [(0, 'D4', 1), (1, 'F4', 1), (2, 'A4', 2), (4, 'Bb4', 1), (5, 'A4', 1), (6, 'F4', 2), (8, 'G4', 1), (9, 'F4', 1), (10, 'E4', 2), (12, 'D4', 3)]
title = next(s for s in SC if s['type'] == 'title'); endcard = next(s for s in SC if s['type'] == 'end')
tags = [s for s in SC if s['type'] == 'tag']; VW = lambda i: VO[i]['t']
G0 = VW('h01') - BEAT          # the grid starts a beat before the first line and never moves
def bar_at(t): return int(np.floor((t - G0) / BAR + 1e-6))
def bt(i): return G0 + i * BAR
# colour spans: (name, start, end); start/end snapped to bar lines; the colour's tune starts on the first bar of its span
spans = [('hook', G0, title['t0'] - .4)] + [(s['chap'], tags[i]['t0'], tags[i + 1]['t0'] if i + 1 < len(tags) else endcard['t0'] + 14) for i, s in enumerate(tags)]
COL = {'hook': 'min', 'c1': 'maj', 'c2': 'maj2', 'c3': 'drone', 'c4': 'min', 'c5': 'solo', 'c6': 'maj'}
snap = lambda t: bar_at(t + BAR * .5)   # nearest bar line
SP = [(n, snap(a) if n != 'hook' else 0, snap(b)) for n, a, b in spans]
def chord(i):
    for n, b0, b1 in SP:
        if b0 <= i < b1: return PROG[COL[n]][(i - b0) % 4]
    return 'F'
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, fade=1.0, **k):
    if fade > .01: ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v * (.55 + .45 * fade), pan=pan, gain=g * fade, **k))
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
XF = 2   # bars of crossfade either side of a chapter change
def fader(i, b0, b1, first, last):
    fi = 1.0 if first else clamp01((i - (b0 - XF) + .5) / (2 * XF))
    fo = 1.0 if last else clamp01(((b1 + XF) - i - .5) / (2 * XF))
    return min(fi, fo)
def clamp01(v): return max(0.0, min(1.0, v))
def tune(i0, inst, minor=False, v=.42, g=.13, pan=0, tr=0, fade=1.0):
    for b, p, n in (TUNE_MIN if minor else TUNE): E(bt(i0) + b * BEAT, inst, oc(p, tr) if tr else p, n * BEAT * .95, v, pan, g, fade)
for k, (name, b0, b1) in enumerate(SP):
    first, last = k == 0, k == len(SP) - 1
    lo, hi = (b0 if first else b0 - XF), (b1 if last else b1 + XF)
    if name == 'hook': hi = bar_at(title['t0'] - .4) + 1
    for i in range(lo, hi):
        t = bt(i)
        if t < G0 - .01 or t > DUR - 2: continue
        f = fader(i, b0, b1, first, last)
        if name == 'hook' and t + BAR > title['t0']: f *= clamp01((title['t0'] - .3 - t) / BAR)   # breathes out into the ident (no hard stop)
        bb, cc = CH[chord(i)]
        if name == 'hook':
            E(t, 'cellos', low(bb), BAR + .3, .26, -.2, .085, f, attack=1.0); E(t, 'violas', cc[1], BAR + .3, .18, .2, .045, f, attack=1.2)
            if i % 2 == 1: E(t + 2 * BEAT, 'piano', cc[2], BEAT * 2, .18, .15, .06, f)
        elif name in ('c1', 'c6'):   # warm piano arpeggio and strings (the theme's colour); quieter in 6
            q = .8 if name == 'c6' else 1.0
            for j, p in enumerate([low(bb)[:-1] + '2', cc[0], cc[1], cc[2], cc[1], cc[0]]): E(t + j * BEAT * 2 / 3, 'piano', p, BEAT * 1.4, .2, .1, .055 * q, f)
            E(t, 'cellos', low(bb), BAR + .3, .24, -.2, .07 * q, f, attack=1.0); E(t, 'violins', cc[2], BAR + .3, .16, .25, .035 * q, f, attack=1.4)
        elif name == 'c2':   # harp and violas, lighter
            for j, p in enumerate([low(bb)[:-1] + '3'] + cc): E(t + j * BEAT * .5, 'harp', p, BEAT * 2.5, .26, .2, .08, f)
            E(t, 'violas', cc[1], BAR + .3, .2, -.2, .05, f, attack=1.0); E(t, 'cellos', low(bb), BAR + .3, .2, -.25, .055, f, attack=1.0)
        elif name == 'c3':   # the notice: a low drone, sparse piano
            E(t, 'contrabass', 'D2', BAR + .3, .3, 0, .14, f, attack=1.4); E(t, 'cellos', 'A2', BAR + .3, .26, -.2, .11, f, attack=1.4); E(t, 'violas', cc[1], BAR + .3, .18, .2, .05, f, attack=1.6)
            if i % 2 == 0: E(t + BEAT, 'piano', cc[2], BEAT * 3, .2, .15, .08, f)
        elif name == 'c4':   # the houses leave: a moving piano pulse
            for j in range(8): E(t + j * BEAT / 2, 'piano', cc[j % 3], BEAT * .4, .16, .15, .042, f)
            E(t, 'cellos', low(bb), BAR + .3, .24, -.2, .07, f, attack=.8)
        elif name == 'c5':   # the last house: solo piano
            E(t, 'piano', low(bb)[:-1] + '2', BAR * 1.2, .26, 0, .12, f); E(t, 'cellos', low(bb), BAR + .3, .18, -.2, .05, f, attack=1.4)
            E(t + 2 * BEAT, 'piano', cc[2], BEAT * 2.5, .2, .15, .08, f)
    # each colour's tune on the card downbeat (the card has no voice), once more later in long chapters
    if name == 'c1': tune(b0, 'flute', v=.4, g=.12); tune(b0 + 12, 'piano', v=.32, g=.1)
    elif name == 'c2': tune(b0, 'clarinet', v=.4, g=.12); tune(b0 + 12, 'flute', v=.34, g=.09)
    elif name == 'c3': tune(b0 + 1, 'horn', minor=True, v=.32, g=.09, tr=-1)
    elif name == 'c4': tune(b0, 'clarinet', minor=True, v=.36, g=.1); tune(b0 + 14, 'violas', minor=True, v=.3, g=.07)
    elif name == 'c5': tune(b0, 'piano', minor=True, v=.3, g=.1)
    elif name == 'c6':
        tune(b0, 'piano', v=.32, g=.11)
        te = bar_at(endcard['t0']) + 1; tune(te, 'horn', v=.34, g=.1, tr=-1); [E(bt(te + 4), 'piano', p, 7, .26, .1, .09) for p in ('F2', 'C4', 'F4', 'A4')]
ev = [e for e in ev if e['t'] < DUR - 1]
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.65, mix=.24)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (6 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
i0, i1 = int((title['t0'] - .6) * SR), int((title['t0'] + 8.0) * SR); ff = int(.6 * SR)   # under the ident the ident is the only music: a short fade, never a cut
mus[i0:i0 + ff] *= np.linspace(1, 0, ff)[:, None]; mus[i0 + ff:i1] = 0
# ── sound marks and foley ──
fx = np.zeros((N, 2), np.float32)
def clink(v=1.0):   # the brass tag catching on its nail
    n = int(1.2 * SR); tt = np.arange(n) / SR; r = np.random.default_rng(7); s = np.zeros(n)
    for f, a, dc in [(1870, 1.0, .5), (3240, .7, .34), (4960, .5, .24), (6710, .3, .16), (2410, .35, .4)]: s += a * np.sin(2 * np.pi * f * tt + r.uniform(0, 6)) * np.exp(-tt / dc)
    s += 1.4 * hp(r.standard_normal(n), 3000) * np.exp(-tt / .004); return (s / np.abs(s).max() * v).astype(np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
def card_thump(v=1.0): return (thump(.6, 70) * v).astype(np.float32)
for c in CU['cues']:
    if c['k'] == 'card': add(fx, card_thump(.5), c['t'] + .05, .1, 0)
    elif c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
I_, isr = sf.read(os.path.join(D, '../workstown-title/audio/ident.wav')); I_ = soxr.resample(I_, isr, SR) if isr != SR else I_
I_ = I_.astype(np.float32) if I_.ndim == 2 else np.repeat(I_[:, None], 2, 1).astype(np.float32)
add(fx, I_[:, 0], title['t0'], .42, -.1); add(fx, I_[:, 1], title['t0'], .42, .1)
fx += np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
# ── narration ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
h7 = VO['h07']; i0, i1 = int(h7['t'] * SR), int((h7['t'] + h7['d'] + .2) * SR); fx[i0:i1] *= .55   # the ident under "This is Works Town."
out = mus * 14.0 + fx * .7 + voc
if os.environ.get('STEM'): sf.write(os.path.join(D, 'out/stem_bed.wav'), (mus * 14.0 + fx * .7).astype(np.float32), SR)
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('parts under voice: music', round(db((mus * 14)[vm]), 1), 'fx', round(db((fx * .7)[vm]), 1)); print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 14 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 14)[~vm]), 1))
