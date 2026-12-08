"""Aerial photo of one stretch with the OSM centreline (red), road edges at +/-6.1 m (white),
OSM pieces (thin colours) and our racing line (cyan).  .venv/bin/python Sonoma/aerial_check.py FROM TO OUT"""
import sys, csv, json, math, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Thunderhill")); import aerial
HERE = os.path.dirname(os.path.abspath(__file__)); AIM = os.path.join(HERE, "..", "AiM", "sonoma")
aerial.CACHE = os.path.join(HERE, "aerial", "cache")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A, B, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
C = list(csv.DictReader(open(os.path.join(AIM, "centreline.csv"))))
d = np.array([float(r["dist_m"]) for r in C]); E = np.array([(float(r["east_m"]), float(r["north_m"])) for r in C])
sel = (d >= A) & (d <= B)
LAT0, LON0 = 38.1606, -122.4550
ll = lambda e, n: (LAT0 + math.degrees(n / 6371000), LON0 + math.degrees(e / (6371000 * math.cos(math.radians(LAT0)))))
pts = [ll(*p) for p in E[sel]]; la = [p[0] for p in pts]; lo = [p[1] for p in pts]
m = 0.0004
img, (X0, Y0, X1, Y1) = aerial.photo(min(la) - m, max(la) + m, min(lo) - m * 1.27, max(lo) + m * 1.27)
def P(a, b):
    x, y = aerial.merc(a, b); return (x - X0) / (X1 - X0) * img.width, (Y1 - y) / (Y1 - Y0) * img.height
def draw(EN, **kw):
    q = [P(*ll(*p)) for p in EN]; ax.plot([a for a, _ in q], [b for _, b in q], **kw)
fig, ax = plt.subplots(figsize=(img.width / 60, img.height / 60)); ax.imshow(img)
osm = json.load(open(os.path.join(AIM, "osm", "raceway_raw.json")))
for k, e in enumerate(x for x in osm["elements"] if x.get("geometry")):
    q = [P(g["lat"], g["lon"]) for g in e["geometry"]]
    ax.plot([a for a, _ in q], [b for _, b in q], lw=.8, color="C%d" % (k % 10)); x_, y_ = q[len(q) // 2]
    if 0 < x_ < img.width and 0 < y_ < img.height: ax.text(x_, y_, str(e["id"]), fontsize=7, color="w", clip_on=True)
t = np.gradient(E, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.c_[-t[:, 1], t[:, 0]]
draw(E[sel], lw=1.2, color="red"); draw((E + 6.1 * n)[sel], lw=.6, color="w", ls="--"); draw((E - 6.1 * n)[sel], lw=.6, color="w", ls="--")
Wd = os.path.join(HERE, "width.csv")
if os.path.exists(Wd):                                   # measured paved edges (green dots)
    for r in csv.DictReader(open(Wd)):
        k = float(r["dist_m"])
        if A <= k <= B:
            i = int(np.argmin(abs(d - k)))
            for e_ in (E[i] + float(r["left_m"]) * n[i], E[i] - float(r["right_m"]) * n[i]):
                x_, y_ = P(*ll(*e_)); ax.plot(x_, y_, "o", ms=3, color="lime" if r["capped"] == "0" else "orange")
L = list(csv.DictReader(open(os.path.join(AIM, "line.csv"))))
LE = np.array([(float(r["east_m"]), float(r["north_m"])) for r in L])
lo_, hi_ = E[sel].min(0) - 40, E[sel].max(0) + 40; keep = np.all((LE > lo_) & (LE < hi_), axis=1)
draw(LE[keep], lw=.8, color="cyan")
for k in range(int(A), int(B) + 1, 20):
    i = int(np.argmin(abs(d - k))); x, y = P(*ll(*E[i])); ax.text(x + 4, y, str(k), color="yellow", fontsize=8, clip_on=True)
ax.set_xlim(0, img.width); ax.set_ylim(img.height, 0); ax.set_axis_off()
fig.subplots_adjust(0, 0, 1, 1); fig.savefig(out, dpi=60); print(out)
