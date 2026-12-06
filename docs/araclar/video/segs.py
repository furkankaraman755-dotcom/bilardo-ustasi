import pickle, sys, numpy as np
v = sys.argv[1]
L = {'ref': 544.0, 'biz': 525.0}[v]  # köşe cep merkezleri arası (px) = 1 masa boyu
D = L / 33.4  # top çapı (px), iki oyunda aynı oran varsayımı
T = pickle.load(open(v + '/tracks.pkl', 'rb'))
segs = []
for k, tr in enumerate(T):
    t, x, y = tr[:, 0], tr[:, 1], tr[:, 2]
    if len(t) < 8: continue
    # 3 karelik ortalama ile hız
    dt = np.gradient(t); vx = np.gradient(x) / dt; vy = np.gradient(y) / dt
    sp = np.hypot(vx, vy)
    sps = np.convolve(sp, np.ones(3) / 3, 'same')
    mov = sps > 0.6 * D  # 0,6 çap/sn üstü hareket
    i = 0
    while i < len(t):
        if mov[i]:
            j = i
            while j < len(t) and (mov[j] or (j + 3 < len(t) and mov[j:j + 4].any())): j += 1
            if j - i >= 5:
                path = np.hypot(np.diff(x[i:j]), np.diff(y[i:j])).sum()
                if path > 2 * D:
                    segs.append(dict(tr=k, i=i, j=j, t0=t[i], t1=t[j - 1], dur=t[j - 1] - t[i], path=path / D,
                                     vmax=sps[i:j].max() / D, x0=x[i], y0=y[i], x1=x[j - 1], y1=y[j - 1],
                                     area=np.median(tr[i:j, 3])))
            i = j
        else:
            i += 1
segs.sort(key=lambda s: s['t0'])
pickle.dump(segs, open(v + '/segs.pkl', 'wb'))
for s in segs:
    print(f"{s['t0']:7.2f} iz{s['tr']:4d} süre {s['dur']:5.2f}s yol {s['path']:5.1f}ç vmax {s['vmax']:6.1f}ç/s  ({s['x0']:.0f},{s['y0']:.0f})→({s['x1']:.0f},{s['y1']:.0f}) alan {s['area']:.0f}")
