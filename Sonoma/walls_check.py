"""Photo of one stretch with every OSM wall/barrier/bridge drawn on it, labelled by way id.
.venv/bin/python Sonoma/walls_check.py FROM TO OUT   (reads Sonoma/landmarks/osm_barriers.json)"""
import sys, csv, json, math, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Thunderhill")); import aerial
HERE = os.path.dirname(os.path.abspath(__file__)); aerial.CACHE = os.path.join(HERE, "aerial", "cache")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A, B, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
C = list(csv.DictReader(open(os.path.join(HERE, "..", "AiM", "sonoma", "centreline.csv"))))
inside = (lambda m: A <= m <= B) if A < B else (lambda m: m >= A or m <= B)   # FROM > TO wraps past the line
sel = [r for r in C if inside(float(r["dist_m"])) and (A < B or float(r["dist_m"]) >= A)] + ([r for r in C if float(r["dist_m"]) <= B] if A > B else [])
la = [float(r["lat"]) for r in sel]; lo = [float(r["lon"]) for r in sel]; m = 0.0005
import time
def photo(*a):
    for k in range(8):                         # the NAIP server often answers 502/504; wait and retry
        try:
            return aerial.photo(*a)
        except Exception as e:
            print("photo server:", e, "- retrying"); time.sleep(20)
    raise SystemExit("photo server kept failing")
img, (X0, Y0, X1, Y1) = photo(min(la) - m, max(la) + m, min(lo) - m * 1.27, max(lo) + m * 1.27)
def P(a, b):
    x, y = aerial.merc(a, b); return (x - X0) / (X1 - X0) * img.width, (Y1 - y) / (Y1 - Y0) * img.height
fig, ax = plt.subplots(figsize=(img.width / 70, img.height / 70)); ax.imshow(img)
q = [P(float(r["lat"]), float(r["lon"])) for r in sel]; ax.plot(*zip(*q), lw=1, color="red", alpha=.6)
for r in sel[::25]:
    x, y = P(float(r["lat"]), float(r["lon"])); ax.text(x, y, "%d" % float(r["dist_m"]), fontsize=8, color="yellow", clip_on=True)
col = {"retaining_wall": "cyan", "wall": "magenta", "fence": "orange", "guard_rail": "white"}
for e in json.load(open(os.path.join(HERE, "landmarks", "osm_barriers.json")))["elements"]:
    t = e["tags"]; q = [P(g["lat"], g["lon"]) for g in e["geometry"]]
    kind = t.get("barrier") or ("bridge" if "bridge" in t else t.get("man_made"))
    if not any(0 < x < img.width and 0 < y < img.height for x, y in q): continue
    c = "lime" if kind == "bridge" else col.get(kind, "white")
    ax.plot(*zip(*q), lw=2.2 if kind == "bridge" else 1.6, color=c)
    inside = [p for p in q if 0 < p[0] < img.width and 0 < p[1] < img.height]
    x, y = inside[len(inside) // 2]
    ax.text(x, y, "%s %s" % (str(e["id"])[-4:], (t.get("material") or t.get("note") or "")[:14]), fontsize=7, color=c, clip_on=True,
            bbox=dict(fc="black", alpha=.5, lw=0, pad=1))
ax.set_xlim(0, img.width); ax.set_ylim(img.height, 0); ax.axis("off")
plt.savefig(out, dpi=70, bbox_inches="tight"); print(out)
