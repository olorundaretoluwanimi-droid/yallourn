// ── this episode's motion graphics: Yallourn, "follow the houses" ──
// The ground in section: topsoil, overburden, the brown-coal seam. A row of tile-roofed houses sits on top; on every chapter card the
// open cut eats further into the row (houses lift off and leave); in the last chapter the cut fills with water. The attic house at
// 21 Church Street is drawn as an elevation, stripped of its tiles, cut into four, carried off on two trucks and set down in a paddock.
// Gippsland maps (Natural Earth coast; places by lat/lon, illustrative), a census of little houses, a ruler for the notice, stamped words.
const TILE = '#C8693A', TILE2 = '#9c4f2b', BOARD = '#d9cbb0', COALC = '#2b1d12';
function roofHouse(X, Y, w, a = 1, o = {}) {   // a little Yallourn house in elevation: weatherboard box, steep orange tile roof
  if (a <= 0) return; const h = w * .42, rh = w * .55; x.save(); x.globalAlpha *= a;
  x.fillStyle = o.board || '#8a7a62'; x.fillRect(X - w * .42, Y - h, w * .84, h);
  x.fillStyle = o.roof || TILE; x.beginPath(); x.moveTo(X - w * .52, Y - h + 2); x.lineTo(X, Y - h - rh); x.lineTo(X + w * .52, Y - h + 2); x.closePath(); x.fill();
  x.fillStyle = 'rgba(20,14,10,.55)'; x.fillRect(X - w * .1, Y - h * .62, w * .2, h * .62); x.restore();
}
function strata(X, Y, w, h, seed = 3) {   // the ground in section from surface Y down h px
  const R = rnd(seed), bands = [[.0, .06, '#3e3527'], [.06, .30, '#4b4032'], [.30, .86, COALC], [.86, 1, '#3a3229']];
  for (const [a, b, c] of bands) { x.fillStyle = c; x.fillRect(X, Y + a * h, w, (b - a) * h); }
  x.save(); x.beginPath(); x.rect(X, Y + .3 * h, w, .56 * h); x.clip(); x.strokeStyle = 'rgba(120,82,48,.22)'; x.lineWidth = 1.2;
  for (let i = 0; i < 26; i++) { const yy = Y + (.31 + R() * .54) * h; x.beginPath(); x.moveTo(X, yy); for (let k = 0; k <= 12; k++) x.lineTo(X + k * w / 12, yy + Math.sin(k * 1.3 + i) * 3); x.stroke(); }
  x.restore(); x.fillStyle = 'rgba(0,0,0,.25)'; for (let i = 0; i < 160; i++) { x.fillRect(X + R() * w, Y + (.07 + R() * .22) * h, 2.5, 2.5); }
}
const SEC = { X: 0, Y: 640, W: 1920, H: 440, n: 24 };
function section(cutL, o = {}) {   // the whole cross-section; houses left of cutL stand, the cut (stepped benches) runs from cutL to the right edge
  const { X, Y, W: SW, H: SH, n } = Object.assign({}, SEC, o.box || {}), t = o.t || NOW;
  strata(X, Y, SW, SH, o.seed || 3);
  if (cutL < X + SW) {   // the open cut: stepped benches down into the seam
    const d = SH * .82, steps = 4, sw = 70; x.fillStyle = '#0e0c0a'; x.beginPath(); x.moveTo(cutL, Y - 1);
    for (let i = 1; i <= steps; i++) { x.lineTo(cutL + sw * (i - .5), Y + d * i / steps - d / steps); x.lineTo(cutL + sw * i, Y + d * i / steps); }
    x.lineTo(X + SW + 2, Y + d); x.lineTo(X + SW + 2, Y - 1); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(200,150,90,.25)'; x.lineWidth = 2; x.stroke();
    if (o.water > 0) { const wy = Y + d - d * .96 * o.water; x.save(); x.clip(); const g = x.createLinearGradient(0, wy, 0, Y + d); g.addColorStop(0, '#3d5560'); g.addColorStop(1, '#1d2a30');
      x.fillStyle = g; x.fillRect(cutL - 10, wy, SW, Y + d - wy + 4); x.strokeStyle = 'rgba(200,220,225,.35)'; x.lineWidth = 2; hair(cutL - 10, wy, X + SW, wy, 'rgba(200,220,225,.4)', 2); x.restore(); }
  }
  hair(X, Y, cutL, Y, '#6b5c45', 3);
  const gap = SW / (n + 1), hw = gap * .78;
  for (let i = 0; i < n; i++) {
    const hx = X + gap * (i + 1); if (o.only != null && !o.only(i)) continue;
    let a = 1, dy = 0, dx = 0;
    if (hx + hw / 2 > cutL) { const lift = o.lift ? o.lift(hx) : 1; if (lift >= 1) continue; a = 1 - lift; dy = -lift * 160; dx = lift * 90; }
    roofHouse(hx + dx, Y + dy, hw, a);
  }
  if (o.trees !== false) { const R = rnd(9); x.fillStyle = 'rgba(70,82,52,.9)'; for (let i = 0; i < n; i++) { const tx = X + gap * (i + 1.5); if (tx > cutL - 20) break; if (R() < .5) { x.beginPath(); x.arc(tx, Y - 34, 20, 0, 7); x.fill(); x.fillRect(tx - 2, Y - 18, 4, 18); } } }
}
const CUTS = [1940, 1700, 1460, 1180, 900, 640, 520];   // the cut's left edge after each chapter (index = chapter number)
function sTag(t, s) {   // chapter card, silent: the section with the cut moving on the town; chapter number, title, year
  const l = t - s.t0; ground();
  const c0 = CUTS[Math.max(0, s.idx - 1)], c1 = CUTS[s.idx], k = eio(seg(l, .6, 2.6)), cut = lerp(c0, c1, k);
  section(cut, { seed: 3, lift: hx => hx >= c0 ? 1 : clamp((hx - cut) / 160), water: s.idx === 6 ? seg(l, 1.6, 4.2) * .55 : 0, t });   // houses the edge passes lift away
  txt('CHAPTER ' + ['', 'ONE', 'TWO', 'THREE', 'FOUR', 'FIVE', 'SIX'][s.idx], 160, 196, { s: 26, f: 'Mono', w: 600, ls: 8, c: C.dim, a: seg(l, .2, .7), id: 'cn' });
  drop(s.title.toUpperCase(), 160, 330, t, s.t0 + .35, { s: s.title.length > 22 ? 84 : 100, ls: 5, id: 'ct', sh: 'rgba(0,0,0,.9)' });
  stamp(s.year, 160 + measure(s.year, { s: 70, f: 'Adv', ls: 2 }) / 2 + 30, 450, t, s.t0 + 1.2, { s: 70, rot: -3, seed: s.idx + 2, id: 'yr' });
  txt('YALLOURN · ' + s.place, 1760, 196, { s: 20, f: 'Adv', ls: 5, c: C.faint, al: 'right', a: seg(l, 1.4, 1.9) });
}
function chip(t, s) {   // top right for the whole chapter: chapter number and year on a small coal plate
  if (!s.chip) return; const a = s.chipIn ? seg(t, s.t0 + .4, s.t0 + .9) : 1; if (a <= 0) return;
  x.save(); x.globalAlpha *= a; const X = 1560, Y = 40; x.fillStyle = 'rgba(14,13,12,.82)'; x.fillRect(X - 14, Y - 10, 330, 66);
  x.fillStyle = TILE; x.beginPath(); x.moveTo(X, Y + 38); x.lineTo(X + 16, Y + 14); x.lineTo(X + 32, Y + 38); x.fill(); x.fillStyle = '#8a7a62'; x.fillRect(X + 5, Y + 38, 22, 12);
  txt(s.chip[0], X + 48, Y + 24, { s: 18, f: 'Adv', ls: 3, c: C.cream }); txt(s.chip[1], X + 48, Y + 48, { s: 16, f: 'Mono', w: 600, ls: 2, c: C.brass }); x.restore();
}
// ── the attic house, 21 Church Street ──
const AH = { w: 620, base: 250, roof: 400 };
function atticPiece(q, X, Y, sc, a, k) {   // one quarter of the house (q: 0 = lower left, 1 = lower right, 2 = upper left, 3 = upper right), drawn at its own origin
  x.save(); x.globalAlpha *= a; x.translate(X, Y); x.scale(sc, sc); const w = AH.w / 2, bh = AH.base, rh = AH.roof, L = q % 2 === 0;
  if (q < 2) {   // ground floor: weatherboards, window/door
    x.fillStyle = BOARD; x.fillRect(L ? -w : 0, -bh, w, bh); x.strokeStyle = 'rgba(80,60,40,.35)'; x.lineWidth = 2;
    for (let yy = -bh + 16; yy < 0; yy += 16) hair(L ? -w : 0, yy, L ? 0 : w, yy, 'rgba(80,60,40,.3)', 2);
    x.fillStyle = '#3b3128'; if (L) { x.fillRect(-w + 70, -bh + 60, 120, 110); x.fillStyle = '#c9d2cf'; x.fillRect(-w + 78, -bh + 68, 104, 94); } else { x.fillRect(80, -bh + 40, 90, bh - 40); x.fillStyle = TILE2; x.fillRect(88, -bh + 48, 74, bh - 48); }
  } else {   // roof half with an attic window
    const tk = k == null ? 1 : k; x.fillStyle = '#5a4a38'; x.beginPath(); x.moveTo(L ? -w - 30 : w + 30, -bh); x.lineTo(0, -bh - rh); x.lineTo(0, -bh); x.closePath(); x.fill();
    x.save(); x.clip(); x.fillStyle = TILE; const rows = 12;
    for (let r = 0; r < rows; r++) { const rk = clamp(tk * rows - (rows - 1 - r)); if (rk <= 0) continue; const y0 = -bh - rh + r * rh / rows; x.globalAlpha = rk; x.fillRect(L ? -w - 40 : 0, y0, w + 40, rh / rows - 3); }
    x.restore(); x.fillStyle = '#3b3128'; x.fillRect(L ? -110 : 30, -bh - rh * .45, 80, 70); x.fillStyle = '#c9d2cf'; x.fillRect(L ? -104 : 36, -bh - rh * .45 + 6, 68, 58);
  }
  x.restore();
}
function sHouse(t, s) {   // the elevation; phases by key times (scene-relative seconds): draw, strip, cut, trucks, gone, stand
  const l = t - s.t0, K = s.keys || {}, P = n => K[n] == null ? -1 : seg(l, K[n], K[n] + (n === 'trucks' ? 6 : 1.6));
  const stand = P('stand'), cx = W / 2, gy = 820;
  if (stand > 0) {   // the paddock at Toongabbie: flat, red gums, afternoon light from the left (west)
    x.save(); x.globalAlpha = stand; const g = x.createLinearGradient(0, 0, W, 0); g.addColorStop(0, '#5a4630'); g.addColorStop(.5, '#2a241c'); g.addColorStop(1, '#161411'); x.fillStyle = g; x.fillRect(0, 0, W, gy);
    x.fillStyle = '#3d3a26'; x.fillRect(0, gy, W, H - gy); x.fillStyle = 'rgba(40,48,30,.95)'; for (const [tx, r] of [[260, 120], [1560, 150], [1760, 110]]) { x.beginPath(); x.arc(tx, gy - 220, r, 0, 7); x.fill(); x.fillRect(tx - 12, gy - 220, 24, 220); }
    x.restore();
  } else { x.fillStyle = '#1b1915'; x.fillRect(0, gy, W, H - gy); hair(0, gy, W, gy, '#4a4236', 3); }
  const drawK = P('draw') < 0 ? 1 : P('draw'), strip = Math.max(0, P('strip')), cut = Math.max(0, P('cut')), tr = Math.max(0, P('trucks')), gone = Math.max(0, P('gone'));
  const sep = eio(cut) * 26, sc = .9;
  if (drawK < 1) {   // line drawing first: the outline strokes on
    x.save(); x.translate(cx, gy); x.scale(sc, sc); x.strokeStyle = C.cream; x.lineWidth = 3; const Lp = 3600; x.setLineDash([Lp * drawK, Lp]);
    x.beginPath(); x.moveTo(-AH.w / 2, 0); x.lineTo(-AH.w / 2, -AH.base); x.lineTo(-AH.w / 2 - 30, -AH.base); x.lineTo(0, -AH.base - AH.roof); x.lineTo(AH.w / 2 + 30, -AH.base); x.lineTo(AH.w / 2, -AH.base); x.lineTo(AH.w / 2, 0); x.closePath(); x.stroke(); x.restore();
    txt('21 CHURCH STREET · AN ATTIC HOUSE · 1930', cx, gy + 70, { s: 28, f: 'Adv', ls: 5, al: 'center', a: seg(drawK, .5, 1), id: 'hl' });
    srcTag('DRAWING: OURS, ILLUSTRATIVE · AFTER THE ATTIC HOUSE DESIGN (VIRTUAL YALLOURN)', 60, 58, .8); items(t, s, s.items); return;
  }
  if (gone > 0) {   // Church Street isn't: the ground drops into the cut
    x.save(); x.fillStyle = '#0c0a08'; const d = eio(gone); x.beginPath(); x.moveTo(cx - 600 * d, gy); x.lineTo(cx - 420 * d, gy + 260 * d); x.lineTo(cx + 420 * d, gy + 260 * d); x.lineTo(cx + 600 * d, gy); x.fill(); x.restore();
  }
  // trucks: trip 1 (tr 0–.5) takes the ground floor, trip 2 (.5–1) the top; each trip: drive in (k 0–.3), load (.3–.42), drive off (.45–1)
  const hw = AH.w / 2 * sc, stopX = 80, bedY = gy - 52, trip = q => q < 2 ? seg(tr, 0, .5) : seg(tr, .5, 1);
  const truckAt = k => lerp(-1500, stopX, eio(seg(k, 0, .3))) + eio(seg(k, .45, 1)) * 2300;
  const bedC = (q, k) => truckAt(k) + (q % 2 ? 520 : 0) + 200;
  const home = q => { const L = q % 2 === 0;   // where each piece waits: assembled, or (once the trucks come) the roof halves set down at the right
    if (tr > 0 && q >= 2) return [cx + 580, gy + AH.base * sc];
    return [cx + (L ? -sep : sep) * sc, gy - (q >= 2 ? sep * sc : 0)]; };
  for (const q of [0, 1, 2, 3]) {
    if (tr >= 1 && stand <= 0) break;
    let [px, py] = home(q);
    if (tr > 0 && q >= 2) { const sk = eio(seg(tr, 0, .08)), [ax, ay] = [cx + (q % 2 ? sep : -sep) * sc, gy - sep * sc]; px = lerp(ax, px, sk); py = lerp(ay, py, sk); }
    if (tr > 0) { const k = trip(q), ld = eio(seg(k, .3, .42)); if (ld > 0) { const bx = bedC(q, k) + (q % 2 ? -hw : hw), by = bedY + (q >= 2 ? AH.base * sc : 0); px = lerp(px, bx, ld); py = lerp(py, by, ld) - Math.sin(ld * Math.PI) * 60; } }
    const a = stand > 0 ? 1 : (gone > 0 ? 1 - gone : 1);
    atticPiece(q, px, py, sc, a, q >= 2 ? 1 - strip : null);
  }
  if (strip > 0 && cut < 1 && tr <= 0) {   // the tiles stacked on a pallet beside the house
    const n = Math.floor(clamp(strip) * 14); x.fillStyle = TILE; for (let i = 0; i < n; i++) x.fillRect(cx + 420, gy - 12 - i * 11, 120, 8);
  }
  if (cut > 0 && cut < 1 && tr <= 0) { x.save(); x.strokeStyle = C.brass; x.lineWidth = 3; x.setLineDash([14, 10]); hair(cx, gy - (AH.base + AH.roof) * sc - 30, cx, gy + 10, C.brass, 3); hair(cx - AH.w * .6 * sc, gy - AH.base * sc, cx + AH.w * .6 * sc, gy - AH.base * sc, C.brass, 3); x.restore(); }
  if (tr > 0 && tr < 1) { const k = tr < .5 ? seg(tr, 0, .5) : seg(tr, .5, 1); if (k > 0 && k < 1) { const bx = truckAt(k);
    for (const off of [0, 520]) { const X = bx + off; x.fillStyle = '#2d2a25'; x.fillRect(X, gy - 52, 400, 22); x.fillStyle = '#4a4438'; x.fillRect(X + 400, gy - 120, 110, 90); x.fillStyle = '#6d7a7a'; x.fillRect(X + 436, gy - 110, 56, 34);
      x.fillStyle = '#111'; for (const wx of [50, 150, 330, 455]) { x.beginPath(); x.arc(X + wx, gy - 22, 24, 0, 7); x.fill(); } } } }
  items(t, s, s.items); srcTag('DRAWING: OURS, ILLUSTRATIVE · STORY: VIRTUAL YALLOURN, "THE HOUSE WITH TWO LIVES"', 60, 58, .8);
}
// ── maps: Gippsland ──
function proj(v) { return ([lo, la]) => [lerp(v[4], v[6], (lo - v[0]) / (v[2] - v[0])), lerp(v[7], v[5], (la - v[1]) / (v[3] - v[1]))]; }
function landPath(rings, P) { x.beginPath(); for (const r of rings) { r.forEach((p, i) => { const [a, b] = P(p); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.closePath(); } }
function pathLen(Q) { let L = [0]; for (let i = 1; i < Q.length; i++) L.push(L[i - 1] + Math.hypot(Q[i][0] - Q[i - 1][0], Q[i][1] - Q[i - 1][1])); return L; }
function partial(Q, L, k) { const tot = L[L.length - 1] * k; x.beginPath(); x.moveTo(Q[0][0], Q[0][1]); for (let i = 1; i < Q.length; i++) { if (L[i] <= tot) x.lineTo(Q[i][0], Q[i][1]); else { const u = (tot - L[i - 1]) / (L[i] - L[i - 1]); const p = [lerp(Q[i - 1][0], Q[i][0], u), lerp(Q[i - 1][1], Q[i][1], u)]; x.lineTo(p[0], p[1]); return p; } } return Q[Q.length - 1]; }
function dot(a, b, k, hl, nm, o = {}) { if (k <= 0) return; x.save(); x.globalAlpha = k; x.fillStyle = hl ? C.brass : C.cream; x.beginPath(); x.arc(a, b, hl ? 11 : 7, 0, 7); x.fill(); x.restore();
  if (nm) txt(nm, a + (o.left ? -20 : 20), b + (o.dy ?? 9), { s: o.s || (hl ? 30 : 24), f: 'Adv', ls: 3, c: hl ? C.brass : C.cream, al: o.left ? 'right' : 'left', a: k, sh: 'rgba(0,0,0,.9)', id: 'pl_' + nm }); }
const PL = { melb: [144.963, -37.814], yal: [146.355, -38.183], moe: [146.258, -38.176], newb: [146.29, -38.172], yh: [146.312, -38.158], yn: [146.367, -38.148],
  mor: [146.40, -38.236], tra: [146.54, -38.196], toon: [146.624, -38.06] };
const RIVER = [[146.0, -38.06], [146.12, -38.12], [146.24, -38.16], [146.33, -38.165], [146.43, -38.168], [146.55, -38.17], [146.7, -38.15], [146.85, -38.12]];
const VIEWS = { wide: [144.55, -38.95, 148.05, -37.45], valley: [146.08, -38.37, 146.78, -37.98] };
function fitView(b) { const cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2, k = Math.cos(cy * Math.PI / 180), sx = 1920 / ((b[2] - b[0]) * k), sy = 1080 / (b[3] - b[1]), s = Math.min(sx, sy);
  const hw = 960 / (s * k), hh = 540 / s; return [cx - hw, cy - hh, cx + hw, cy + hh, 0, 0, 1920, 1080]; }
function sMap(t, s) {
  const l = t - s.t0, v = fitView(VIEWS[s.view || 'wide']), P = proj(v), z = lerp(s.z0 ?? 1, s.z1 ?? 1.04, eio(LK(t, s))), A = (v_, d = .5) => seg(l, AT(s, v_) - s.t0, AT(s, v_) - s.t0 + d);
  x.fillStyle = '#0c1013'; x.fillRect(0, 0, W, H);
  x.save(); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  x.fillStyle = '#2f2a22'; landPath(MAP.local, P); x.fill(); x.strokeStyle = '#4a4236'; x.lineWidth = 2; x.stroke();
  x.save(); x.strokeStyle = 'rgba(110,140,150,.55)'; x.lineWidth = s.view === 'valley' ? 5 : 3; x.beginPath(); RIVER.map(P).forEach((p, i) => i ? x.lineTo(...p) : x.moveTo(...p)); x.stroke(); x.restore();
  if (s.view === 'valley') {
    txt('LATROBE RIVER', ...P([146.66, -38.138]), { s: 22, f: 'Adv', ls: 6, c: 'rgba(150,175,185,.8)', al: 'center', a: seg(l, .4, 1) });
    const yal = P(PL.yal);
    if (s.mode === 'route') {   // Church Street → Stringers Road, Toongabbie: about 60 km by road; a dashed line, illustrative
      const Q = [yal, P([146.42, -38.2]), P([146.54, -38.19]), P([146.6, -38.12]), P(PL.toon)], LQ = pathLen(Q), kk = eio(A(s.on ?? .5, 3.5));
      x.save(); x.strokeStyle = C.brass; x.lineWidth = 5; x.setLineDash([14, 10]); const pp = partial(Q, LQ, kk); x.stroke(); x.restore();
      if (kk > 0 && kk < 1) roofHouse(pp[0], pp[1] - 8, 46, 1);
      dot(...yal, seg(l, .2, .6), 1, 'YALLOURN · 21 CHURCH ST', { left: 1 }); dot(...P(PL.tra), seg(l, .5, .9), 0, 'TRARALGON', { dy: 40 }); dot(...P(PL.mor), seg(l, .5, .9), 0, 'MORWELL', { left: 1, dy: 34 });
      dot(...P(PL.toon), seg(kk, .9, 1), 1, 'TOONGABBIE · STRINGERS RD', {}); txt('ABOUT 60 KM', ...P([146.6, -38.16]).map((q, i) => q + (i ? 10 : 30)), { s: 26, f: 'Adv', ls: 4, a: seg(kk, .5, .9), sh: 'rgba(0,0,0,.9)', id: 'dist' });
    } else {   // spread: the houses leave Yallourn for the towns around it
      const dests = [['newb', 'NEWBOROUGH', { left: 1, dy: 14 }], ['yh', 'YALLOURN HEIGHTS', { left: 1, dy: -26 }], ['yn', 'YALLOURN NORTH', { dy: -18 }], ['moe', 'MOE', { left: 1, dy: 52 }],
        ['mor', 'MORWELL', { dy: 34 }], ['tra', 'TRARALGON', {}], ['toon', 'TOONGABBIE', {}]];
      dot(...yal, seg(l, .2, .6), 1, s.gone ? 'YALLOURN · THE MINE' : 'YALLOURN', { dy: 44 });
      dests.forEach(([k, nm, o], i) => { const a0 = (s.on ?? .3) + i * (s.step ?? .45), kk = eio(seg(l, a0, a0 + 1.2)), p = P(PL[k]);
        if (kk <= 0) return; const q = [lerp(yal[0], p[0], kk), lerp(yal[1], p[1], kk) - Math.sin(kk * Math.PI) * 60]; roofHouse(q[0], q[1], 30, kk < 1 ? 1 : 0);
        dot(...p, seg(kk, .9, 1), 0, nm, Object.assign({ s: 22 }, o)); });
      const la = seg(l, (s.on ?? .3) + dests.length * (s.step ?? .45), (s.on ?? .3) + dests.length * (s.step ?? .45) + .6);
      txt('→ FARMS AND THE GIPPSLAND LAKES', 1880, 300, { s: 24, f: 'Adv', ls: 4, al: 'right', c: C.brass, a: la, sh: 'rgba(0,0,0,.9)', id: 'lakes' });
    }
  } else {
    const yal = P(PL.yal), mel = P(PL.melb);
    txt('BASS STRAIT', ...P([146.0, -39.12]), { s: 26, f: 'Adv', ls: 10, c: C.faint, al: 'center' });
    dot(...mel, seg(l, .2, .6), 0, 'MELBOURNE', { left: 1 });
    if (s.mode === 'line') {   // power down the line to Melbourne
      const kk = eio(A(s.on ?? .5, 2.4)), Q = [yal, P([145.9, -38.1]), P([145.4, -37.98]), mel], LQ = pathLen(Q);
      x.save(); x.strokeStyle = C.brass; x.lineWidth = 4; x.shadowColor = C.brass; x.shadowBlur = 12; partial(Q, LQ, kk); x.stroke(); x.restore();
      dot(...yal, seg(l, .2, .6), 1, 'YALLOURN', {}); txt('24 JUNE 1924', ...P([145.5, -38.2]), { s: 30, f: 'Adv', ls: 4, c: C.brass, al: 'center', a: seg(kk, .7, 1), sh: 'rgba(0,0,0,.9)', id: 'dt' });
    } else {
      const kk = A(s.on ?? 1.2, 1.2); x.save(); x.globalAlpha = kk * .5; x.strokeStyle = C.brass; x.lineWidth = 2; x.setLineDash([8, 8]); x.beginPath(); x.moveTo(...mel); x.lineTo(...yal); x.stroke(); x.restore();
      dot(...yal, seg(l, .5, 1), 1, 'LATROBE VALLEY', {}); txt('ABOUT 125 KM', (mel[0] + yal[0]) / 2, (mel[1] + yal[1]) / 2 - 22, { s: 26, f: 'Adv', ls: 4, al: 'center', a: kk, sh: 'rgba(0,0,0,.9)', id: 'km' });
      if (s.country != null) txt('BRAIAKAULUNG COUNTRY · GUNAIKURNAI NATION', yal[0], yal[1] - 90, { s: 34, f: 'Adv', ls: 6, c: C.brass, al: 'center', a: A(s.country, 1), sh: 'rgba(0,0,0,.9)', id: 'cty' });
    }
  }
  x.restore(); srcTag('MAP: NATURAL EARTH (PUBLIC DOMAIN) · PLACES AND ROUTES ILLUSTRATIVE', 80, 1040, .7); items(t, s, s.items);
}
// ── the ground: coal under the valley; the town on top of its fuel; later, the lake ──
function sSeam(t, s) {
  const l = t - s.t0, box = { Y: 500, H: 580, n: 18 }, A = (v_, d = .6) => seg(l, AT(s, v_) - s.t0, AT(s, v_) - s.t0 + d);
  x.fillStyle = '#16181a'; x.fillRect(0, 0, W, 500);
  if (s.img) { cover(IM[s.img], 0, 0, W, 500, { z: lerp(1.04, 1.1, LK(t, s)), grade: 'b', fy: s.fy ?? .6 }); shade(0, 0, W, 500, .35); }
  if (s.mode === 'lake') {
    const cut = lerp(1500, 260, eio(A(s.cut ?? .2, 2.5))), wat = A(s.wat ?? 2.4, 4) * .85;
    section(cut, { box, water: wat, lift: hx => hx > cut ? 1 : 0, seed: 5 });
    if (wat > .2) txt('A LAKE · AFTER MID-2028 (PLANNED)', 1100, 640, { s: 32, f: 'Adv', ls: 5, c: '#cfe0e4', al: 'center', a: seg(wat, .2, .5), sh: 'rgba(0,0,0,.9)', id: 'lk' });
  } else {
    section(2000, { box, only: s.mode === 'seam' ? () => false : null, seed: 5, trees: s.mode !== 'seam' });
    const lab = A(s.lab ?? .6, .8); txt('BROWN COAL', 1500, 500 + 580 * .6, { s: 56, f: 'Adv', ls: 10, c: C.brass, al: 'center', a: lab, sh: 'rgba(0,0,0,.9)', id: 'bc' });
    txt('TOPSOIL AND CLAY', 1500, 500 + 580 * .2, { s: 22, f: 'Adv', ls: 6, c: C.dim, al: 'center', a: lab });
    if (s.mode === 'found') {   // a bore goes down through the town into the seam; the seam lights up under the houses
      const b = eio(A(s.bore ?? .3, 1.6)), bx = 840; hair(bx, 470, bx, 470 + 520 * b, C.cream, 4);
      const g = A((s.bore ?? .3) + 1.6, 1.4); if (g > 0) { x.save(); x.globalAlpha = g * .32; x.fillStyle = C.brass; x.fillRect(0, 500 + 580 * .3, W, 580 * .56); x.restore(); }
      txt('THE TOWN', 400, 410, { s: 40, f: 'Adv', ls: 8, al: 'center', a: seg(l, .2, .7), sh: 'rgba(0,0,0,.9)', id: 'tt' });
      txt('ON TOP OF THE COAL IT CAME TO BURN', 960, 300, { s: 44, f: 'Adv', ls: 5, c: C.brass, al: 'center', a: g, sh: 'rgba(0,0,0,.9)', id: 'ot' });
    }
  }
  srcTag(s.tag ? 'PHOTO: ' + s.tag + ' · DIAGRAM: OURS, ILLUSTRATIVE' : 'DIAGRAM: OURS, ILLUSTRATIVE (NOT TO SCALE)', 60, 58, .7); items(t, s, s.items);
}
// ── a census of little houses: one house = 250 people ──
const POP = [['1921', 138], ['1933', 2520], ['1947', 4119], ['1954', 5580], ['1961', 5010], ['1976', 1900, 'FEWER THAN 2,000'], ['1984', 0, 'LAST RESIDENT LEAVES']];
function sPop(t, s) {
  const l = t - s.t0, n = s.upto ?? POP.length, x0 = 260, dx = 230, base = 860, hw = 34, per = 250;
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: 1.1, grade: 'b' }); shade(0, 0, W, H, .86); }
  hair(x0 - 90, base + 4, x0 + dx * (POP.length - 1) + 90, base + 4, '#6b5c45', 3);
  POP.slice(0, n).forEach(([yr, v, note], i) => {
    const a0 = (s.on ?? .2) + i * (s.step ?? .35), k = seg(l, a0, a0 + .9), m = Math.round(v / per), X = x0 + i * dx, show = Math.floor(m * eo(k) + .001);
    for (let j = 0; j < show; j++) { const c = j % 2, r = Math.floor(j / 2); roofHouse(X + (c ? 22 : -22), base - r * 26, hw, 1, { roof: yr === s.hl ? C.brass : TILE }); }
    txt(yr, X, base + 50, { s: 30, f: 'Adv', ls: 3, al: 'center', c: yr === s.hl ? C.brass : C.cream, a: seg(l, a0, a0 + .4), id: 'py' + i });
    txt(note || num(Math.round(v * eo(k))), X, base - Math.ceil(m / 2) * 26 - 70, { s: note ? 18 : 28, f: note ? 'Mono' : 'Adv', w: 600, ls: 2, al: 'center', c: yr === s.hl ? C.brass : C.dim, a: seg(l, a0 + .5, a0 + .9), id: 'pv' + i });
  });
  txt('PEOPLE IN YALLOURN · ONE HOUSE = 250 PEOPLE', W / 2, 150, { s: 28, f: 'Adv', ls: 5, al: 'center', a: seg(l, .1, .5), id: 'ph' });
  srcTag('CENSUS FIGURES: VICTORIAN PLACES · 1976 AND 1984: VICTORIAN PLACES', 60, 58, .7); items(t, s, s.items);
}
// ── the notice: a ruler of years; the date comes closer ──
function sRuler(t, s) {
  const l = t - s.t0, y0 = 1955, y1 = 2000, X0 = 180, X1 = 1740, Y = 560, px = yr => lerp(X0, X1, (yr - y0) / (y1 - y0)), A = (v_, d = .6) => seg(l, AT(s, v_) - s.t0, AT(s, v_) - s.t0 + d);
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.05, 1.1, LK(t, s)), grade: 'b' }); shade(0, 0, W, H, .82); }
  x.fillStyle = '#d9cbb0'; x.fillRect(X0 - 40, Y - 10, X1 - X0 + 80, 70); x.fillStyle = C.ink;
  for (let yr = y0; yr <= y1; yr++) { const X = px(yr), big = yr % 5 === 0; x.fillRect(X - 1, Y - 10, 2, big ? 34 : 16); if (big) txt(String(yr), X, Y + 50, { s: 20, f: 'Mono', w: 600, c: C.ink, al: 'center' }); }
  const nk = A(s.notice ?? .2, .5); if (nk > 0) { const X = px(1961.8); x.save(); x.globalAlpha = nk; x.fillStyle = C.cream; x.beginPath(); x.moveTo(X, Y - 14); x.lineTo(X - 12, Y - 40); x.lineTo(X + 12, Y - 40); x.fill(); x.restore();
    txt('OCTOBER 1961 · THE NOTICE', X, Y - 60, { s: 26, f: 'Adv', ls: 4, al: 'center', a: nk, sh: 'rgba(0,0,0,.9)', id: 'rn' }); }
  const mv = s.move != null ? eio(A(s.move, 1.8)) : 0, my = lerp(1995, 1975, mv), mk = A(s.mark ?? 1.2, .5), X = px(my);
  if (mk > 0) { x.save(); x.globalAlpha = mk; x.fillStyle = C.brass; x.fillRect(X - 3, Y - 10, 6, 150); x.beginPath(); x.arc(X, Y + 150, 12, 0, 7); x.fill(); x.restore();
    txt(mv < .5 ? 'COAL WANTED FROM ABOUT 1995' : 'HOUSES START TO GO · 1975', X, Y + 200, { s: 30, f: 'Adv', ls: 4, al: 'center', c: C.brass, a: mk, sh: 'rgba(0,0,0,.9)', id: 'rm' }); }
  srcTag(s.tag || 'SOURCE: VICTORIAN PLACES', 60, 58, .7); items(t, s, s.items);
}
// ── stamped words, then the phrase on a paper strip ──
function sWords(t, s) {
  const l = t - s.t0; if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.04, 1.1, LK(t, s)), grade: 'b' }); shade(0, 0, W, H, .72); }
  (s.words || []).forEach((w, i) => stamp(w, 420 + i * 540, 330 + (i % 2) * 40, t, AT(s, (s.on ?? .3) + i * (s.step ?? .6)), { s: 74, rot: [-4, 3, -2][i % 3], c: '#b8a98c', seed: i + 4, id: 'sw' + i }));
  const k = seg(l, AT(s, s.q ?? -.55) - s.t0, AT(s, s.q ?? -.55) - s.t0 + .6);
  if (k > 0) { const ph = s.phrase, fs = 58, w = measure(ph, { s: fs, it: 1 }) + 140, X = (W - w) / 2, Y = 560; x.save(); x.globalAlpha = k; x.translate(0, (1 - eo(k)) * 20);
    x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 30; paperCard(X, Y, w, 190, t); x.shadowBlur = 0; txt(ph, X + 70, Y + 100, { s: fs, it: 1, c: C.ink, id: 'wp' });
    txt(s.src, X + 70, Y + 150, { s: 16, f: 'Mono', w: 600, ls: 1, c: C.ink2, id: 'ws' }); x.restore(); }
  srcTag(s.tag, 60, 58, .8); items(t, s, s.items);
}
// ── a quote card that is read aloud: the speaker's name, a small sound bar while the words play ──
function sVCard(t, s) {
  const l = t - s.t0; if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.06, 1.12, LK(t, s)), grade: 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .74); }
  const lines = s.q, fs = 54, lh = 72, w = Math.max(...lines.map(q => measure(q, { s: fs, it: 1 })), 620) + 170, h = 150 + lines.length * lh + 190, X = (W - w) / 2, Y = (H - h) / 2 - 40;
  quoteCard({ q: lines, fs, who: s.who, role: s.role, src: s.src }, X, Y, w, seg(l, .2, .9), t);
  const vk = seg(l, .6, 1.0), yy = Y + h - 34, playing = l > s.va && l < s.va + s.vd;
  if (vk > 0) { x.save(); x.globalAlpha = vk; x.fillStyle = C.tagb;
    for (let i = 0; i < 9; i++) { const hh = playing ? 6 + 16 * Math.abs(Math.sin(NOW * 7 + i * 1.7)) * (0.6 + .4 * Math.sin(i)) : 4; x.fillRect(X + 56 + i * 9, yy - hh / 2, 5, hh); }
    txt(s.voice, X + 150, yy + 6, { s: 15, f: 'Mono', w: 600, ls: 2, c: C.ink2, id: 'vv' }); x.restore(); }
}
