"""Thumbnails A/B/C for Works Town Ep. 4 (Yallourn) in the locked style (wt_style.py; fonts from klaude/workstown-title/fonts), per the thumbnail plan.
A: THEY DUG / IT UP. over the SEC's 1948 view of Yallourn (Three Decades, 1949, public domain); the bottom fades to black like the open cut; tag 1983.
B: THE HOUSE / GOT OUT. over a real Yallourn house now at Old Gippstown, Moe (photo: Old Gippstown, CC0), house on the right, roof warmed.
C: THE TOWN / WAS HERE. over Yallourn W behind the mine ground (photo: Stephen Edmonds, CC BY-SA 2.0 — credit in the description); tag 2028."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); os.chdir(H)
F = os.path.join(H, '..', '..', 'workstown-title', 'fonts')
import wt_style as S, tag as TG
S.ANTON = os.path.join(F, 'Anton-Regular.ttf'); S.STAMP = os.path.join(F, 'texgyreadventor-bold.otf'); TG.STAMP = S.STAMP
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
os.makedirs('out', exist_ok=True)
CAP = 'YALLOURN, VIC · 1921–1983'
def fit(name, fx=.5, fy=.5, z=1.0):
    im = Image.open(f'../assets/{name}.jpg').convert('RGB'); r = S.W / S.H
    w, h = (im.width, round(im.width / r)) if im.width / im.height < r else (round(im.height * r), im.height)
    w, h = round(w / z), round(h / z); x0, y0 = round((im.width - w) * fx), round((im.height - h) * fy)
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((S.W, S.H), Image.LANCZOS)
def sharpen(im): return im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
def grade(im, mode):
    a = np.asarray(im).astype(np.float32) / 255; g = a.mean(2, keepdims=True)
    if mode == 'cool': a = g * np.array([.86, .95, 1.08]) * 1.0
    elif mode == 'warm': a = a * np.array([1.06, 1.0, .9])
    else: a = .06 + a * .94   # neutral, lifted shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def tagged(c, text, x=48, y=478, d=150):
    t = TG.tag(d, text, seed=3, size=.42 if len(text) <= 2 else .3, font=S.STAMP).convert('RGBA'); c = c.convert('RGBA')
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); mk = t.split()[3].filter(ImageFilter.GaussianBlur(12)); sh.paste((0, 0, 0, 170), (x + 14, y + 22), mk); c.alpha_composite(sh); c.alpha_composite(t, (x, y))
    return c.convert('RGB')
def pit(im, start=.62):   # the bottom third sinks into black, as if eaten from below
    a = np.asarray(im).astype(np.float32) / 255; h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    k = np.clip((y - start) / (1 - start), 0, 1) ** 1.3; return Image.fromarray((np.clip(a * (1 - .94 * k), 0, 1) * 255).astype(np.uint8))
def warm_roof(im, amt=1.12):
    a = np.asarray(im).astype(np.float32) / 255; r, g, b = a[..., 0], a[..., 1], a[..., 2]; m = np.clip((r - b - .12) * 4, 0, 1)[..., None]
    a = a * (1 - m) + np.clip(a * np.array([amt, 1.0, .9]), 0, 1) * m; return Image.fromarray((a * 255).astype(np.uint8))
# A — THEY DUG IT UP.
a = sharpen(S.pop(fit('c_aerial48', .5, .3, 1.0), color=1.02, contrast=1.08)); a = pit(a, .6); a = S.grad(a, top=330, tmax=150, left=720, lmax=170, bottom=0, bmax=0)
a, _ = S.words(a, [[('THEY DUG', S.WHITE)], [('IT UP.', S.BRASS)]], 48, 60, 560, start=170); a = tagged(a, '1983', x=47, y=478); S.finish(a, CAP, 'out/thumb_A.jpg')
# B — THE HOUSE GOT OUT.
b = warm_roof(sharpen(S.pop(fit('c_gipps', .28, .45, 1.05), color=1.06, contrast=1.06))); b = S.grad(b, left=760, lmax=235, bottom=260, bmax=190)
b, _ = S.words(b, [[('THE HOUSE', S.WHITE)], [('GOT OUT.', S.BRASS)]], 48, 60, 560, start=160); S.finish(b, CAP, 'out/thumb_B.jpg')
# C — THE TOWN WAS HERE.
c = sharpen(S.pop(fit('c_edmonds', .7, .6, 1.0), color=.96, contrast=1.1)); c = grade(c, 'neutral'); c = S.grad(c, top=300, tmax=160, left=760, lmax=200, bottom=240, bmax=170)
c, _ = S.words(c, [[('THE TOWN', S.WHITE)], [('WAS HERE.', S.BRASS)]], 48, 60, 560, start=160); c = tagged(c, '2028', x=47, y=478); S.finish(c, CAP, 'out/thumb_C.jpg')
for k in 'ABC': Image.open(f'out/thumb_{k}.jpg').resize((360, 203), Image.LANCZOS).save(f'out/phone_{k}.png')
print('thumbs A B C')
