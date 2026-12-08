"""The BUILD's road (after Sonoma/features.py fixes) over the photo: centre red, edges white, kerbs
orange, racing line cyan, lap distances yellow.  TRACK=sonoma .venv/bin/python Sonoma/build_check.py FROM TO OUT"""
import sys, os, csv, math, time, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "Thunderhill"))
os.environ["TRACK"] = "sonoma"
import aerial, build_road as BR, features as F
aerial.CACHE = os.path.join(H, "aerial", "cache")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A, B, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
xy, ele = BR.centreline(); hl, hr, _ = BR.half_widths(xy); P = np.array(xy); n = len(P)
t = np.roll(P, -1, 0) - np.roll(P, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None]; nl = np.c_[-t[:, 1], t[:, 0]]
LAT0, LON0, R = 38.1606, -122.4550, 6371000
ll = lambda e, nn: (LAT0 + math.degrees(nn / R), LON0 + math.degrees(e / (R * math.cos(math.radians(LAT0)))))
idx = [i for i in range(n) if A <= i * 10 <= B]
la = [ll(*P[i])[0] for i in idx]; lo = [ll(*P[i])[1] for i in idx]; m = 0.0003
for k in range(8):
    try:
        img, (X0, Y0, X1, Y1) = aerial.photo(min(la) - m, max(la) + m, min(lo) - m * 1.27, max(lo) + m * 1.27); break
    except Exception as e:
        print("photo server:", e); time.sleep(20)
def Q(e, nn):
    x, y = aerial.merc(*ll(e, nn)); return (x - X0) / (X1 - X0) * img.width, (Y1 - y) / (Y1 - Y0) * img.height
fig, ax = plt.subplots(figsize=(img.width / 60, img.height / 60)); ax.imshow(img)
def line(pts, **kw): q = [Q(*p) for p in pts]; ax.plot(*zip(*q), **kw)
line([P[i] for i in idx], color="red", lw=1.2)
line([P[i] + nl[i] * hl[i] for i in idx], color="white", lw=1)
line([P[i] - nl[i] * hr[i] for i in idx], color="white", lw=1)
for nm, a, b, side, *_ in F.KERBS:
    k = [i for i in idx if a <= i * 10 <= b]
    if k: line([P[i] + nl[i] * (hl[i] if side == "left" else -hr[i]) for i in k], color="orange", lw=3)
L = np.array([(float(r["east_m"]), float(r["north_m"])) for r in csv.DictReader(open(os.path.join(H, "..", "AiM", "sonoma", "line.csv")))])
lo_, hi_ = P[idx].min(0) - 30, P[idx].max(0) + 30; L = L[np.all((L > lo_) & (L < hi_), axis=1)]
ax.plot(*zip(*[Q(*p) for p in L]), color="cyan", lw=.8)
for i in idx[::3]:
    x, y = Q(*P[i]); ax.text(x, y, "%d" % (i * 10), color="yellow", fontsize=8)
ax.set_xlim(0, img.width); ax.set_ylim(img.height, 0); ax.axis("off")
plt.savefig(out, dpi=int(os.environ.get("DPI", "60")), bbox_inches="tight"); print(out)
