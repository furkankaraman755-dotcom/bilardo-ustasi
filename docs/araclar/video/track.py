import cv2, numpy as np, sys, json
# kullanım: track.py video.mp4 x0 y0 x1 y1 (köşe cep merkezleri) çıktı.json
v, x0, y0, x1, y1, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
cap = cv2.VideoCapture(v)
m = 6
X0, Y0, X1, Y1 = x0 + m, y0 + m, x1 - m, y1 - m
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
rows = []
prev = None
while True:
    ok, f = cap.read()
    if not ok: break
    t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
    roi = f[Y0:Y1, X0:X1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    w = ((hsv[..., 1] < 55) & (hsv[..., 2] > 195)).astype(np.uint8)
    w = cv2.morphologyEx(w, cv2.MORPH_OPEN, k)
    n, l, st, ce = cv2.connectedComponentsWithStats(w)
    bl = []
    for i in range(1, n):
        a = int(st[i][4]); bw, bh = st[i][2], st[i][3]
        if 40 <= a <= 400 and 0.6 < bw / max(bh, 1) < 1.6:
            bl.append([round(ce[i][0] + X0, 2), round(ce[i][1] + Y0, 2), a, round(a / (bw * bh), 2)])
    g = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    act = 0
    if prev is not None:
        d = cv2.absdiff(g, prev)
        act = int((d > 30).sum())
    prev = g
    rows.append([round(t, 4), act, bl])
json.dump(rows, open(out, 'w'))
print(len(rows))
