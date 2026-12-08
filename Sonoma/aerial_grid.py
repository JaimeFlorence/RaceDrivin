"""Photo around one lap distance with a local-metre grid (east/north from the Sonoma origin), to read
positions off the photo. .venv/bin/python Sonoma/aerial_grid.py LAP_M HALF_M OUT"""
import sys, csv, math, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Thunderhill")); import aerial
HERE = os.path.dirname(os.path.abspath(__file__)); aerial.CACHE = os.path.join(HERE, "aerial", "cache")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
M, H, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
C = list(csv.DictReader(open(os.path.join(HERE, "..", "AiM", "sonoma", "centreline.csv"))))
r = min(C, key=lambda r: abs(float(r["dist_m"]) - M)); e0, n0 = float(r["east_m"]), float(r["north_m"])
LAT0, LON0, R = 38.1606, -122.4550, 6371000
ll = lambda e, n: (LAT0 + math.degrees(n / R), LON0 + math.degrees(e / (R * math.cos(math.radians(LAT0)))))
(la0, lo0), (la1, lo1) = ll(e0 - H, n0 - H), ll(e0 + H, n0 + H)
img, (X0, Y0, X1, Y1) = aerial.photo(la0, la1, lo0, lo1)
def P(e, n):
    x, y = aerial.merc(*ll(e, n)); return (x - X0) / (X1 - X0) * img.width, (Y1 - y) / (Y1 - Y0) * img.height
fig, ax = plt.subplots(figsize=(10, 10)); ax.imshow(img)
step = 10 if H <= 80 else 25
for v in np.arange(math.floor((e0 - H) / step) * step, e0 + H, step):
    q = [P(v, n0 - H), P(v, n0 + H)]; ax.plot(*zip(*q), lw=.4, color="yellow", alpha=.7)
    ax.text(*P(v, n0 + H * .97), "E%d" % v, fontsize=6, color="yellow", clip_on=True)
for v in np.arange(math.floor((n0 - H) / step) * step, n0 + H, step):
    q = [P(e0 - H, v), P(e0 + H, v)]; ax.plot(*zip(*q), lw=.4, color="yellow", alpha=.7)
    ax.text(*P(e0 - H * .97, v), "N%d" % v, fontsize=6, color="yellow", clip_on=True)
cl = [(float(r["east_m"]), float(r["north_m"]), float(r["dist_m"])) for r in C]
near = [c for c in cl if abs(c[0] - e0) < H and abs(c[1] - n0) < H]
ax.plot(*zip(*[P(c[0], c[1]) for c in near]), lw=.8, color="red")
for c in near[::5]:
    ax.text(*P(c[0], c[1]), "%d" % c[2], fontsize=6, color="w")
ax.set_xlim(0, img.width); ax.set_ylim(img.height, 0); ax.axis("off")
plt.savefig(out, dpi=110, bbox_inches="tight"); print(out)
