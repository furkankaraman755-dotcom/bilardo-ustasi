import cv2, numpy as np, sys, json
# her atış için stroboskop: 0,1 sn arayla hareket eden pikseller, zamanla renk (mavi→kırmızı), her 1 sn beyaz nokta
v = sys.argv[1]; shots = json.loads(sys.argv[2]); out = sys.argv[3]
box = {'ref': (135, 72, 709, 380), 'biz': (146, 69, 701, 369)}[v]
cap = cv2.VideoCapture(v + '.mp4')
tiles = []
for t0, dur in shots:
    cap.set(cv2.CAP_PROP_POS_MSEC, max(0, (t0 - 0.03) * 1000))
    ok, base = cap.read(); base = base.astype(np.int16)
    comp = base.astype(np.float32).copy()
    tt = 0; nxt = 0.0
    cnt = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000 - t0
        if t > dur: break
        if t < nxt: continue
        nxt += 0.1
        d = np.abs(f.astype(np.int16) - base).sum(2) > 80
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        # sadece top benzeri pikseller (çuha mavisi değil)
        notfelt = ~((hsv[..., 0] > 82) & (hsv[..., 0] < 105) & (hsv[..., 1] > 110))
        m = d & notfelt
        c = cv2.applyColorMap(np.uint8([[min(255, int(255 * t / max(dur, 0.1)))]]), cv2.COLORMAP_JET)[0, 0].astype(np.float32)
        a = 0.55
        comp[m] = comp[m] * (1 - a) + (f[m].astype(np.float32) * .5 + c * .5) * a
        if abs(t - round(t)) < 0.05 and round(t) > 0:
            ys, xs = np.nonzero(m)
        cnt += 1
    x0, y0, x1, y1 = box
    tile = comp[y0:y1, x0:x1].clip(0, 255).astype(np.uint8)
    cv2.putText(tile, f'{t0:.1f}s', (6, 22), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 255), 2)
    tiles.append(cv2.resize(tile, (tile.shape[1] * 3 // 4, tile.shape[0] * 3 // 4)))
cols = 4
h, w = tiles[0].shape[:2]
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
