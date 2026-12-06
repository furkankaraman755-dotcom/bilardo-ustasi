import json, sys, numpy as np, pickle
# beyaz blobları izlere bağla: sabit hız tahmini + en yakın eşleşme
v = sys.argv[1]
R = json.load(open(v + '/tr.json'))
tracks = []  # her iz: list of (t, x, y, a)
act = []
MAXD = float(sys.argv[2]) if len(sys.argv) > 2 else 34
for t, a, bl in R:
    pts = [b for b in bl]
    used = set()
    cand = []
    for ti, tr in enumerate(act):
        T = tracks[tr]
        lt, lx, ly, la = T[-1]
        if len(T) >= 2:
            pt, px, py, _ = T[-2]
            dt0 = lt - pt
            vx, vy = ((lx - px) / dt0, (ly - py) / dt0) if dt0 > 0 else (0, 0)
        else:
            vx = vy = 0
        ex, ey = lx + vx * (t - lt), ly + vy * (t - lt)
        for bi, b in enumerate(pts):
            d = ((b[0] - ex) ** 2 + (b[1] - ey) ** 2) ** .5
            d2 = ((b[0] - lx) ** 2 + (b[1] - ly) ** 2) ** .5
            dd = min(d, d2 + 3)
            if dd < MAXD:
                cand.append((dd, ti, bi))
    cand.sort()
    ut = set(); nact = []
    for dd, ti, bi in cand:
        if ti in ut or bi in used: continue
        ut.add(ti); used.add(bi)
        b = pts[bi]
        tracks[act[ti]].append((t, b[0], b[1], b[2]))
    for ti, tr in enumerate(act):
        if ti in ut or t - tracks[tr][-1][0] < 0.06: nact.append(tr)
    for bi, b in enumerate(pts):
        if bi not in used:
            tracks.append([(t, b[0], b[1], b[2])]); nact.append(len(tracks) - 1)
    act = nact
tracks = [np.array(T) for T in tracks if len(T) > 5]
pickle.dump(tracks, open(v + '/tracks.pkl', 'wb'))
print(v, len(tracks))
