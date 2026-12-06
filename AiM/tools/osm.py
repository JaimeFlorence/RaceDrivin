#!/usr/bin/env python3
"""Thunderhill East-with-bypass centreline from OpenStreetMap, with USGS height.

    python3 osm.py      (after line.py and elevation.py; needs numpy, matplotlib)

OSM data is (c) OpenStreetMap contributors, ODbL. Cached in ../thunderhill/osm/.

OSM's closed "Thunderhill Raceway" loop (way 28825115, 4609 m) goes over the
top of the hill. The bypass is a separate way ("Hill Bypass", 1538451376). We
cut the loop where the bypass leaves and rejoins and splice the bypass in.

Writes to ../thunderhill/:
  centreline.csv  one row per 2 m, starting at our timing line, in driving
                  direction: dist_m, east_m, north_m, lat, lon, usgs_m (sea level),
                  offset_m (our racing line's distance from the centreline,
                  + = right of centre), radius_ft, turn
  centreline.png  map of both lines, and the offset along the lap
"""
import csv, json, math, os, urllib.parse, urllib.request
import numpy as np
from elevation import fetch, FT

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "thunderhill")
RAW = os.path.join(OUT, "osm", "raceway_raw.json")
GROUND = os.path.join(OUT, "osm", "centreline_usgs.json")
BBOX = (39.525, -122.35, 39.555, -122.315)
LOOP, BYPASS = 28825115, 1538451376
LAT0, LON0 = 39.5395, -122.3313          # same origin as rrk.py / line.csv
R = 6371000.0
STEP = 2.0


def xy(la, lo):
    return (math.radians(lo - LON0) * R * math.cos(math.radians(LAT0)),
            math.radians(la - LAT0) * R)


def latlon(x, y):
    return (LAT0 + math.degrees(y / R),
            LON0 + math.degrees(x / (R * math.cos(math.radians(LAT0)))))


def overpass():
    if os.path.exists(RAW):
        return json.load(open(RAW))
    os.makedirs(os.path.dirname(RAW), exist_ok=True)
    q = '[out:json][timeout:60];(way["highway"="raceway"](%f,%f,%f,%f););out geom tags;' % BBOX
    req = urllib.request.Request("https://overpass-api.de/api/interpreter",
                                 data=urllib.parse.urlencode({"data": q}).encode(),
                                 headers={"User-Agent": "rdp-hobby/1.0"})
    d = json.loads(urllib.request.urlopen(req, timeout=90).read())
    json.dump(d, open(RAW, "w"))
    return d


def resample_closed(P, step):
    """Walk the closed polyline at fixed spacing (no smoothing)."""
    P = np.vstack([P, P[:1]])
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
    s = np.r_[0, np.cumsum(seg)]
    t = np.arange(0, s[-1], step)
    return np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])], s[-1]


def main():
    d = overpass()
    W = {e["id"]: np.array([xy(p["lat"], p["lon"]) for p in e["geometry"]])
         for e in d["elements"]}
    loop, byp = W[LOOP][:-1], W[BYPASS]          # loop is closed: drop repeat
    a = int(np.argmin(np.linalg.norm(loop - byp[0], axis=1)))
    b = int(np.argmin(np.linalg.norm(loop - byp[-1], axis=1)))
    assert a < b, "bypass ends not in loop order"
    P = np.vstack([loop[:a], byp, loop[b + 1:]])
    print("spliced bypass between loop points %d and %d" % (a, b))

    C, total = resample_closed(P, STEP)
    line = list(csv.DictReader(open(os.path.join(OUT, "line.csv"))))
    L = np.array([(float(r["east_m"]), float(r["north_m"])) for r in line])

    # same driving direction as our line?
    i0 = int(np.argmin(np.linalg.norm(C - L[0], axis=1)))
    i1 = int(np.argmin(np.linalg.norm(C - L[50], axis=1)))
    if (i1 - i0) % len(C) > len(C) // 2:
        C = C[::-1]
        print("reversed OSM order to match driving direction")
    i0 = int(np.argmin(np.linalg.norm(C - L[0], axis=1)))
    C = np.roll(C, -i0, axis=0)
    dist = np.arange(len(C)) * STEP

    # heading, curvature (smoothed over ~20 m so OSM node kinks don't show as corners)
    k = 5
    fwd = np.roll(C, -k, axis=0) - np.roll(C, k, axis=0)
    hd = np.unwrap(np.arctan2(fwd[:, 1], fwd[:, 0]))
    curv = np.gradient(hd, STEP)
    curv = np.convolve(np.r_[curv[-10:], curv, curv[:10]], np.ones(10) / 10, "same")[10:-10]
    radius_ft = FT / np.maximum(np.abs(curv), 1e-6)
    turn = np.where(curv > 0, "L", "R")

    # where our racing line sits across the road (+ right of centre)
    tang = fwd / np.linalg.norm(fwd, axis=1)[:, None]
    right = np.c_[tang[:, 1], -tang[:, 0]]
    off = np.empty(len(C))
    for i, p in enumerate(C):
        j = int(np.argmin(np.linalg.norm(L - p, axis=1)))
        off[i] = np.dot(L[j] - p, right[i])

    # USGS height every 10 m, interpolated to 2 m
    ll = [latlon(*p) for p in C]
    if os.path.exists(GROUND):
        g = json.load(open(GROUND))
    else:
        idx = list(range(0, len(C), 5))
        print("fetching USGS 3DEP 10 m for %d points ..." % len(idx))
        g = {"dist": [float(dist[i]) for i in idx], "usgs": fetch([ll[i] for i in idx])}
        json.dump(g, open(GROUND, "w"))
    gd = np.r_[g["dist"], total]
    gu = np.r_[g["usgs"], g["usgs"][0]]
    usgs = np.interp(dist, gd, gu)

    with open(os.path.join(OUT, "centreline.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["dist_m", "east_m", "north_m", "lat", "lon", "usgs_m",
                    "offset_m", "radius_ft", "turn"])
        for i in range(len(C)):
            w.writerow(["%.1f" % dist[i], "%.2f" % C[i, 0], "%.2f" % C[i, 1],
                        "%.7f" % ll[i][0], "%.7f" % ll[i][1], "%.2f" % usgs[i],
                        "%.2f" % off[i], "%.0f" % min(radius_ft[i], 99999), turn[i]])

    print("centreline: %.1f m = %.3f mi (our racing line %.1f m)"
          % (total, total / 1609.344, float(line[-1]["dist_m"]) + 2))
    print("racing line offset from centre: median |%.1f| m, 95%% within %.1f m, max %.1f m at %.0f m"
          % (np.median(np.abs(off)), np.percentile(np.abs(off), 95),
             off[np.abs(off).argmax()], dist[np.abs(off).argmax()]))
    print("half the road (40 ft) is 6.1 m")
    print("USGS height on centreline: %.1f .. %.1f m (range %.0f ft)"
          % (usgs.min(), usgs.max(), (usgs.max() - usgs.min()) * FT))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(13, 7))
    ax = fig.add_subplot(1, 2, 1)
    ax.plot(C[:, 0], C[:, 1], lw=6, color="0.8", label="OSM centreline (40 ft road)")
    ax.plot(L[:, 0], L[:, 1], lw=1, color="C1", label="our racing line")
    ax.plot(*C[0], "ko")
    ax.set_aspect("equal"); ax.legend(); ax.grid(alpha=.3)
    ax.set_xlabel("east, m"); ax.set_ylabel("north, m")
    ax2 = fig.add_subplot(1, 2, 2)
    ax2.plot(dist / 1609.344, off)
    ax2.axhline(6.1, color="r", ls=":"); ax2.axhline(-6.1, color="r", ls=":")
    ax2.set_xlabel("miles"); ax2.set_ylabel("racing line offset, m (+ right)")
    ax2.grid(alpha=.3)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "centreline.png"), dpi=100)
    print("wrote centreline.csv, centreline.png")


if __name__ == "__main__":
    main()
