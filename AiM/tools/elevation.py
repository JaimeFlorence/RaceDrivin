#!/usr/bin/env python3
"""Check the GPS height profile against USGS 3DEP 10 m ground elevation.

    python3 elevation.py        (after line.py; needs numpy, matplotlib)

Samples USGS 3DEP 10 m (via OpenTopoData's ned10m, the same source VIR used)
every 10 m along ../thunderhill/line.csv. Results are cached, so the web is
only asked once.

Writes to ../thunderhill/:
  usgs_ground.csv   dist_m, lat, lon, usgs_m (NAVD88, sea level), gps_up_m (ellipsoid)
  elevation.png     both profiles, lined up by their average difference
Prints how well the two shapes agree.
"""
import csv, json, os, time, urllib.parse, urllib.request
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "thunderhill")
LINE = os.path.join(OUT, "line.csv")
CACHE = os.path.join(OUT, "usgs_ground.csv")
EVERY = 5                       # line.csv rows are 2 m apart -> 10 m
FT = 3.28084


def fetch(latlon):
    out = []
    for i in range(0, len(latlon), 100):
        q = "|".join("%.7f,%.7f" % p for p in latlon[i:i + 100])
        u = "https://api.opentopodata.org/v1/ned10m?locations=" + urllib.parse.quote(q)
        for attempt in range(4):
            try:
                d = json.loads(urllib.request.urlopen(u, timeout=60).read())
                if d.get("status") == "OK":
                    out.extend(r["elevation"] for r in d["results"])
                    break
            except Exception as e:
                print("   retry %d: %s" % (attempt, e))
            time.sleep(3)
        else:
            raise SystemExit("elevation lookup failed")
        print("   %d/%d" % (len(out), len(latlon)))
        time.sleep(1.2)
    return out


def main():
    rows = list(csv.DictReader(open(LINE)))[::EVERY]
    dist = np.array([float(r["dist_m"]) for r in rows])
    gps = np.array([float(r["up_m"]) for r in rows])
    ll = [(float(r["lat"]), float(r["lon"])) for r in rows]

    if os.path.exists(CACHE):
        usgs = np.array([float(r["usgs_m"]) for r in csv.DictReader(open(CACHE))])
        print("using cached %s" % os.path.basename(CACHE))
    else:
        print("fetching USGS 3DEP 10 m for %d points ..." % len(ll))
        usgs = np.array(fetch(ll))
        with open(CACHE, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["dist_m", "lat", "lon", "usgs_m", "gps_up_m"])
            for d, (la, lo), u, g in zip(dist, ll, usgs, gps):
                w.writerow(["%.1f" % d, "%.7f" % la, "%.7f" % lo, "%.2f" % u, "%.2f" % g])

    diff = gps - usgs
    off = np.median(diff)
    resid = diff - off
    print("points: %d (every %.0f m)" % (len(dist), dist[1] - dist[0]))
    print("USGS ground: %.1f .. %.1f m  (range %.0f ft)"
          % (usgs.min(), usgs.max(), (usgs.max() - usgs.min()) * FT))
    print("GPS height:  %.1f .. %.1f m  (range %.0f ft)"
          % (gps.min(), gps.max(), (gps.max() - gps.min()) * FT))
    print("GPS minus USGS: median %.1f m (the sea-level vs. GPS-ellipsoid gap; a constant offset is expected)" % off)
    print("after removing that: rms %.2f m, worst %.2f m at %.0f m, corr %.4f"
          % (np.sqrt(np.mean(resid ** 2)), resid[np.abs(resid).argmax()],
             dist[np.abs(resid).argmax()], np.corrcoef(gps, usgs)[0, 1]))
    # grades, over 50 m, in percent
    k = 5
    gu = (usgs[k:] - usgs[:-k]) / (dist[k:] - dist[:-k]) * 100
    gg = (gps[k:] - gps[:-k]) / (dist[k:] - dist[:-k]) * 100
    print("grade over 50 m (USGS): steepest up %.1f%%, down %.1f%%"
          % (gu.max(), gu.min()))
    print("grade over 50 m (GPS):  steepest up %.1f%%, down %.1f%%"
          % (gg.max(), gg.min()))
    print("grade difference: rms %.2f points" % np.sqrt(np.mean((gu - gg) ** 2)))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(2, 1, figsize=(12, 7), sharex=True)
    mi = dist / 1609.344
    ax[0].plot(mi, usgs * FT, label="USGS 3DEP 10 m (sea level)")
    ax[0].plot(mi, (gps - off) * FT, label="AiM GPS, shifted by %.1f m" % -off, alpha=.8)
    ax[0].set_ylabel("height, ft")
    ax[0].legend()
    ax[0].grid(alpha=.3)
    ax[1].plot(mi, resid * FT)
    ax[1].set_ylabel("GPS - USGS, ft")
    ax[1].set_xlabel("distance from timing line, miles")
    ax[1].grid(alpha=.3)
    fig.suptitle("Thunderhill East with bypass: height along the racing line")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "elevation.png"), dpi=110)
    print("wrote elevation.png")


if __name__ == "__main__":
    main()
