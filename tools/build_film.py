#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json (scenes, voice starts, subtitles, credits) and audio/cues.json.
Works Town Ep. 4, Yallourn: cold open (the attic house drawn, stripped, cut in four, trucked away; still standing; the hole; Yallourn W);
the Works Town title ("This is Works Town." starts 1.2 s into the clip, as the tag lands); then six chapters.
Chapter cards are SILENT: each holds CARD_HOLD s on its own (music only), then the chapter's first line starts on its own shot.
Quote cards are read aloud by a second voice: the card comes up, the words start VQ_LEAD s later, the card holds a little after.
Shot values: a dict (one scene for the line), or cont(...) to keep the previous scene and add items/keys. 'at': seconds after the line starts, or a negative fraction of it."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.path.join(D, 'audio/vo/dur.json')))
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 16.0, 1.2
PRE_CARD, CARD_HOLD, VQ_LEAD, VQ_TAIL = 0.6, 4.8, 1.1, 1.6
QUIET = {'h03', 'h05', 'a02', 'a11', 'b07', 'b10', 'c04', 'c07', 'd05', 'd08', 'e02', 'e05', 'f04', 'f09', 'z01'}
PAUSE = {'h02': .5, 'h03': .6, 'c07': 1.0, 'e02': .8, 'z01': 1.0}

def I(k, **o): return dict(k=k, **o)
def cont(**k): return dict(cont=True, **k)
def ST(text, at=.3, x=1540, y=200, s=60, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=110, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def pr(img, tag, cap, **k): return dict(type='print', img=img, tag=tag, cap=cap, **k)
def hero(img, tag, cap=None, **k): return dict(type='hero', img=img, tag=tag, cap=cap, box=FULL, **k)
def pair(Lp, Rp, tag, **k): return dict(type='pair', L=Lp, R=Rp, tag=tag, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
FULL = [0, 0, 1920, 1080]
SLV = lambda acc, who='PHOTOGRAPHER UNKNOWN': f'{who} · STATE LIBRARY VICTORIA {acc} (OUT OF COPYRIGHT)'
T = {  # source tags (State Library Victoria accession numbers; Commons authors and licences)
 's_ie5737317': SLV('H2014.957/26', 'REGINALD FULFORD (COMP.)'), 's_ie5724370': SLV('H2014.957/23', 'REGINALD FULFORD (COMP.)'), 's_ie1866162': SLV('H2014.957/27', 'REGINALD FULFORD (COMP.)'),
 's_ie1504153': SLV('H2009.18/880'), 's_ie20609374': SLV('H2018.71/2'), 's_ie1414606': SLV('H2009.18/641'), 's_ie1286758': SLV('H2009.18/1043'), 's_ie1481566': SLV('H2009.18/1042'),
 's_ie20614471': SLV('H2001.25/566', 'VALENTINE PUBLISHING CO.'), 's_ie1126163': SLV('H93.475/2984'), 's_ie1395473': SLV('H2009.92/17'), 's_ie1273431': SLV('H2009.18/252'), 's_ie1342205': SLV('H2009.18/251'),
 's_ie1480402': SLV('H2009.18/331'), 's_ie1481878': SLV('H2009.18/324'), 's_ie1336959': SLV('H2009.92/10'), 's_ie1468300': SLV('H2009.18/339'), 's_ie1346115': SLV('H2009.18/221'),
 's_ie1329561': SLV('H2009.18/122'), 's_ie1331719': SLV('H2009.18/194'), 's_ie1300327': SLV('H2009.18/318'), 's_ie1542304': SLV('H2009.18/568'), 's_ie1366944': SLV('H2009.18/204'),
 's_ie1442638': SLV('H2009.18/375'), 's_ie1342058': SLV('H2009.18/201'), 's_ie1326675': SLV('H2009.92/27'), 's_ie1491056': SLV('H2009.18/302'), 's_ie1447756': SLV('H2009.18/311'),
 's_ie1480108': SLV('H2009.18/508'), 's_ie1482004': SLV('H2009.18/319'), 's_ie1441918': SLV('H2009.18/323'), 's_ie1441558': SLV('H2009.18/321'), 's_ie1453967': SLV('H2009.18/313'),
 's_ie1286621': SLV('H2009.18/232'), 's_ie1441972': SLV('H2009.18/1052'), 's_ie1366800': SLV('H2009.18/235'), 's_ie20617151': SLV('H2001.25/561', 'VALENTINE PUBLISHING CO.'), 's_ie751932': SLV('H34910/3'),
 's_ie1265461': SLV('H2009.18/914'), 's_ie1442452': SLV('H2009.18/915'), 's_ie1326635': SLV('H2009.92/6'), 's_ie1366968': SLV('H2009.18/334'), 's_ie1274305': SLV('H2009.18/219'), 's_ie1415962': SLV('H2009.18/200'),
 'c_aerial48': 'SEC, "THREE DECADES" (1949) · WIKIMEDIA COMMONS (PUBLIC DOMAIN)', 'c_ywjoel': 'PHOTO: JOEL200716 (CC BY 4.0)', 'c_csiro46': 'PHOTO: MALCOLM PATERSON, CSIRO (CC BY 3.0)',
 'c_ywwong': 'PHOTO: MARCUS WONG (CC BY-SA 3.0)', 'c_ys68b': 'PHOTO: MICHAELDISTEL (CC BY-SA 4.0)', 'c_gipps': 'PHOTO: OLD GIPPSTOWN (CC0)', 'c_gippsa': 'PHOTO: MATTINBGN (CC BY 3.0)',
 'c_edmonds': 'PHOTO: STEPHEN EDMONDS (CC BY-SA 2.0)', 'c_obdredge': 'SEC, "THREE DECADES" (1949) · WIKIMEDIA COMMONS (PUBLIC DOMAIN)',
}
P = lambda img, cap, **k: pr(img, T[img], cap, **k)
H = lambda img, cap=None, **k: hero(img, T[img], cap, **k)
side = lambda img, cap, **k: dict(img=img, cap=cap, **k)
HOUSE = lambda **k: dict(type='house', keys=k.pop('keys', {}), **k)
VCARD_IMG = {'b08': 's_ie1126163', 'c08': 's_ie1482004', 'd10': 's_ie1342058', 'f06': 's_ie20609374'}
# chapter → (title, year on the card, place line, chip text)
CH = {'c1': ('A town on its own fuel', '1921', 'LATROBE VALLEY', 1), 'c2': ("The Commission's town", '1930s – 1950s', 'THE GARDEN TOWN', 2),
      'c3': ('The notice', 'OCTOBER 1961', 'THE ANNOUNCEMENT', 3), 'c4': ('The houses leave', '1975', 'REMOVALS BEGIN', 4),
      'c5': ('The last house', '1984', 'THE TOWNSHIP FIELD', 5), 'c6': ('Where the houses went', 'NOW', 'GIPPSLAND', 6)}
CHIP = {k: (f'CHAPTER {v[3]} · {v[0].upper()}', v[1]) for k, v in CH.items()}
WALL = lambda photos, tag, **k: dict(type='wall', tag=tag, photos=photos, cam=[[0, 960, 540, 1.0, 0], [12, 970, 525, 1.05, 0]], **k)
ph = lambda img, x, y, w, h, r, at, cap, **k: dict(img=img, x=x, y=y, w=w, h=h, r=r, at=at, cap=cap, **k)
S = {
 # ── cold open ──
 'h01': HOUSE(keys=dict(draw=0)), 'h02': cont(), 'h03': HOUSE(keys=dict(stand=0), items=[ST('STILL STANDING', at=.2, x=1500, y=200, s=58)]),
 'h04': H('s_ie1442638', 'The brown coal mine and the township, from the air · 1934', z=[1.0, 1.12]),
 'h05': H('c_edmonds', 'Yallourn W power station · photo 2012', z=[1.0, 1.08], grade='m', items=[ST('CLOSING MID-2028', at=-.6, x=1480, y=200, s=56)]),
 'h06': H('c_aerial48', 'Yallourn · about 1948', z=[1.04, 1.14], grade='m', items=[I('drop', text='YALLOURN', x=960, y=560, s=150, al='center', ls=14, at=.1),
        I('txt', text='SAID “YAL-awn”', x=960, y=640, s=30, f='Mono', al='center', at=.8)]),
 # ── 1 ──
 'a01': dict(type='map', view='wide', mode='place', country=.05, on=-.7),
 'a02': dict(type='seam', mode='seam', lab=.2, img='s_ie1442452', tag=T['s_ie1442452']),
 'a03': P('s_ie1273431', 'Sir John Monash (centre) opens the Yallourn hospital · 13 January 1929', items=[ST('FEBRUARY 1921', at=-.45, x=1520, y=170, s=54)]),
 'a04': H('s_ie1286758', 'Knock-off time at the power station · January 1925', z=[1.0, 1.1]),
 'a05': H('s_ie1342058', 'Houses, corner of Southway and The Angles · 21 May 1925', z=[1.0, 1.1]),
 'a06': H('s_ie20609374', 'Bird\'s-eye view of Yallourn, looking west · 1925', z=[1.0, 1.06]),
 'a07': dict(type='map', view='wide', mode='line', on=.4),
 'a08': H('s_ie1346115', 'The Broadway and the tennis grounds · 1920s', z=[1.0, 1.1]),
 'a09': pair(side('s_ie1447756', 'First brick houses, Maiden Street · 4 September 1922'), side('s_ie1491056', 'Weatherboard houses going up · 1920s', at=-.45), SLV('H2009.18/311, /302')),
 'a10': dict(type='seam', mode='found', lab=0, bore=.6),
 'a11': H('s_ie1326675', 'Yallourn from Reservoir Hill · 1942', z=[1.0, 1.1]),
 # ── 2 ──
 'b01': H('s_ie1480402', 'The town square · 1920s', z=[1.0, 1.08], items=[ST('EMPLOYER', at=.9, x=520, y=300, s=64), ST('LANDLORD', at=1.7, x=960, y=380, s=64, seed=2, rot=2), ST('COUNCIL', at=2.6, x=1400, y=300, s=64, seed=3)]),
 'b02': H('s_ie1366968', 'Centreway Gardens · late 1930s', z=[1.0, 1.1]),
 'b03': H('s_ie5737317', 'A Yallourn street · 1940s', z=[1.0, 1.08]),
 'b04': HOUSE(keys=dict(draw=0)), 'b05': cont(items=[ST('1939 · JOAN SCOTT', at=.2, x=1500, y=200, s=50)]),
 'b06': H('s_ie1414606', 'Smouldering coal dump at the power station · 1920s–50s', z=[1.0, 1.1]),
 'b07': WALL([ph('s_ie1415962', 330, 470, 460, 340, -2, .1, 'CENTRE WAY GARDENS · LATE 1930s'), ph('s_ie1326635', 810, 490, 420, 340, 1.5, -.25, 'THE SHOPPING CENTRE · 1940'),
        ph('s_ie1866162', 1250, 470, 420, 330, -1, -.45, 'YALLOURN · 1940s'), ph('s_ie1274305', 1650, 490, 400, 320, 1, -.7, 'BROADWAY GARDENS · 1920s')],
        'STATE LIBRARY VICTORIA H2009.18/200, H2009.92/6, H2014.957/27, H2009.18/219 (OUT OF COPYRIGHT)'),
 'b09': dict(type='pop', upto=4, hl='1954', img='s_ie1300327'),
 'b10': H('s_ie1336959', 'A welcome arch for the royal visit, Yallourn · 1953–54', z=[1.0, 1.08]),
 # ── 3 ──
 'c01': dict(type='ruler', img='s_ie5724370', notice=.1, mark=-.55),
 'c02': H('s_ie1300327', 'The township from the air · 1920s', z=[1.0, 1.1], items=[CT(5010, 'PEOPLE IN 1961', at=.2, x=1440, y=880, s=120)]),
 'c03': HOUSE(items=[ST('1961 · THE DORGANS', at=.2, x=1500, y=200, s=50)]),
 'c04': dict(type='ruler', img='s_ie5724370', notice=0, mark=0, move=-.45),
 'c05': dict(type='words', img='s_ie1453967', tag=T['s_ie1453967'], words=['OLD', 'RUN-DOWN', 'OUT OF DATE'], on=.4, step=.55, q=-.62,
             phrase='“unattractive to modern housewives”', src='AS QUOTED IN MEREDITH FLETCHER, DIGGING PEOPLE UP FOR COAL (2002)'),
 'c06': H('s_ie1286621', 'Houses along Railway Avenue · 1920s', z=[1.0, 1.1]),
 'c07': typ(['1974', 'BORN TO DIE', 'A FILM BY THE SEC'], s=88, step=1.0, hl=1, img='s_ie1441558', at=.1, tag=T['s_ie1441558']),
 # ── 4 ──
 'd01': H('s_ie1366944', 'High School area and Monash Square, from the air · 1920s', z=[1.0, 1.1], items=[ST('1975', at=.3, x=1560, y=200, s=80)]),
 'd02': HOUSE(keys=dict(strip=.3), items=[]), 'd03': H('s_ie20617151', 'Residential area, Yallourn · about 1926', z=[1.0, 1.08], items=[ST('HOUSES → NEWBOROUGH', at=.4, x=1520, y=200, s=56)]),
 'd04': H('s_ie20614471', 'Panorama of Yallourn · about 1940', z=[1.0, 1.08]),
 'd05': dict(type='pop', upto=6, hl='1976', img='s_ie1441918', on=.1, step=.25),
 'd06': dict(type='map', view='valley', mode='route', on=-.3, items=[ST('1977', at=.2, x=1640, y=860, s=70)]),
 'd07': HOUSE(keys=dict(strip=.6), items=[ST('$4,000 + $4,000', at=-.0, x=1520, y=200, s=48)]),
 'd08': HOUSE(keys=dict(stand=0), items=[ST('STRINGERS ROAD, TOONGABBIE', at=.3, x=1360, y=200, s=50)]),
 'd09': H('s_ie1441918', 'Yallourn from the briquette factory chimney · 1920s', z=[1.0, 1.1], items=[ST('10 BOOLA CRESCENT → 7 FAIRWAY DRIVE', at=.5, x=1180, y=200, s=44)]),
 'd11': H('s_ie1265461', 'The open cut, with the township behind · 1920s', z=[1.0, 1.1], items=[ST('1979 · THE TOWNSHIP FIELD', at=.4, x=1360, y=200, s=54)]),
 # ── 5 ──
 'e01': P('s_ie1342205', 'Sir John Monash at the opening of the Yallourn hospital · 13 January 1929'),
 'e02': H('c_ys68b', 'Yallourn power station · photo 1968', z=[1.0, 1.08], grade='m', items=[ST('1983', at=.2, x=1560, y=200, s=90)]),
 'e03': typ(['1984', 'THE LAST RESIDENT', 'MOVES OUT'], s=84, step=.9, hl=0, img='s_ie1441972', at=.1, tag=T['s_ie1441972']),
 'e04': H('c_csiro46', 'Yallourn W power station · photo 2000', z=[1.0, 1.08], grade='m'),
 'e05': H('s_ie1504153', 'The Yallourn open cut · December 1927', z=[1.0, 1.1], items=[ST('1979 – 1997', at=.3, x=1540, y=200, s=64)]),
 # ── 6 ──
 'f01': dict(type='map', view='valley', mode='spread', gone=1, on=.2, step=.62),
 'f02': H('c_aerial48', 'Yallourn\'s orange tile roofs · about 1948', z=[1.1, 1.22], fy=.75, grade='m'),
 'f03': H('c_gipps', 'Yallourn House, Old Gippstown, Moe · photo 2024', z=[1.0, 1.08], grade='m'),
 'f04': HOUSE(keys=dict(stand=0), items=[ST('NOW FACING WEST', at=-.4, x=1480, y=200, s=54)]),
 'f05': H('s_ie1274305', 'Broadway Gardens, the hotel and the railway station · 1920s', z=[1.0, 1.1]),
 'f07': H('c_ywjoel', 'Yallourn W power station · photo 2024', z=[1.0, 1.08], grade='m', items=[ST('ABOUT 1 IN 5', at=-.4, x=1520, y=200, s=60)]),
 'f08': H('c_ywwong', 'Yallourn W power station · photo 2007', z=[1.0, 1.08], grade='m', items=[ST('MID-2028', at=-.6, x=1540, y=200, s=80)]),
 'f09': dict(type='seam', mode='lake', cut=.1, wat=-.35),
 # ── close ──
 'z01': cont(), 'z02': H('c_gippsa', 'A Yallourn house at Old Gippstown, Moe · photo 2016', z=[1.0, 1.08], grade='m'),
 'z03': H('c_edmonds', 'Yallourn W power station · photo 2012', z=[1.04, 1.12], grade='m'),
}
KEYS = {'h02': [('strip', .05), ('cut', -.42), ('trucks', -.62)], 'd02': [('cut', -.55)], 'd07': [('cut', -.35), ('trucks', -.62)]}
# ── timeline ──
scenes, subs, voice, cues = [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.4; prev_ch = None; title_t = None
for l in L:
    lid, ch = l['id'], l['chapter']; d = DUR[lid]
    if ch != prev_ch and ch in CH:   # a silent chapter card with its own hold
        t += PRE_CARD; title, yr, place, idx = CH[ch]
        add(dict(type='tag', title=title, year=yr, place=place, idx=idx, chap=ch), t); cues.append(dict(k='card', t=round(t, 3)))
        t += CARD_HOLD
    prev_ch = ch
    if l.get('card'):   # a quote card, read aloud
        c = l['card']; sc = add(dict(type='vcard', q=c['q'], who=c['who'], role=c['role'], src=c['src'], voice=c['voice'], img=VCARD_IMG.get(lid), va=VQ_LEAD, vd=d, line=lid), t)
        cues.append(dict(k='paper', t=round(t, 3))); voice.append(dict(id=lid, t=round(t + VQ_LEAD, 3), d=d, q=1)); t += VQ_LEAD + d + VQ_TAIL; continue
    vt = t
    if lid == 'h07':   # "This is Works Town." — the title clip starts TAG_IN s before the line, so the words land as the tag catches
        t0 = round((vt + .2) * 30) / 30; title_t = t0; vt = t0 + TAG_IN; add(dict(type='title'), t0)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=t0)); t = t0 + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d
        if ch in CHIP: sc['chip'] = CHIP[ch]
        if scenes and scenes[-1]['type'] == 'tag': sc['chipIn'] = 1
        last = add(sc, max(0.0, vt - .25))
    for k, v in KEYS.get(lid, []): last.setdefault('keys', {})[k] = rel(v, vt, last['t0'], d)
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        tot = sum(len(s) for s in l['subs']); a = vt
        for s in l['subs']:
            b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP) + PAUSE.get(lid, 0)
end = add(dict(type='end', img='c_aerial48', grade='m'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
CREDITS = ['They Dug Up This Australian Town for the Coal Under It',
           'PHOTOGRAPHS · STATE LIBRARY VICTORIA (OUT OF COPYRIGHT) · SEC, THREE DECADES (1949, PUBLIC DOMAIN)',
           'JOEL200716 · MALCOLM PATERSON, CSIRO · MARCUS WONG · MICHAELDISTEL · STEPHEN EDMONDS · MATTINBGN · OLD GIPPSTOWN',
           '(CC BY / CC BY-SA / CC0 / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'MAPS · NATURAL EARTH (PUBLIC DOMAIN) · DRAWINGS AND DIAGRAMS: OURS, ILLUSTRATIVE',
           'SOURCES · VICTORIAN PLACES · VIRTUAL YALLOURN · PUBLIC RECORD OFFICE VICTORIA · LATROBE VALLEY EXPRESS',
           'MEREDITH FLETCHER, DIGGING PEOPLE UP FOR COAL (2002) · PETER READ, RETURNING TO NOTHING (1996) · ENERGYAUSTRALIA',
           'QUOTED WORDS READ ALOUD BY VOICE ACTORS',
           'WE ACKNOWLEDGE THE BRAIAKAULUNG PEOPLE OF THE GUNAIKURNAI NATION, TRADITIONAL OWNERS OF THE COUNTRY IN THIS FILM,',
           'AND PAY OUR RESPECTS TO THEIR ELDERS, PAST AND PRESENT.',
           'MUSIC · ORIGINAL SCORE']
film = dict(need=[], dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'print', 'pair') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line'), chapter=s.get('chap'), keys=s.get('keys')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t} (frame {round(title_t * 30)})')
for s in scenes:
    if s['type'] == 'tag': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['idx']} · {s['title']} · {s['year']}")
