#!/usr/bin/env python3
"""Average the clean Thunderhill laps into one racing line.

    python3 line.py            (after laps.py; needs numpy, scipy, matplotlib)

Writes to ../thunderhill/:
  line.csv      one row per 2 m: distance, east/north/up (m), lat/lon,
                median speed, curvature radius, lateral spread across laps
  corners.csv   each corner: where, tightest radius, minimum speed, median split time
  clean_laps.csv  the laps used
  *.png         plots
"""
import csv, json, math, os, sys
import numpy as np
from scipy.interpolate import splprep, splev
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rrk

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "thunderhill")
STEP = 2.0              # metres between line points
MAX_LAP = 135.0         # seconds: anything slower is traffic, a cool-down or a yellow
SESSION_SLACK = 1.04    # and within 4% of that session's best
MPH = 2.23694
FT = 3.28084


def resample_closed(xy, step, smooth=0.0):
    """Closed periodic spline through xy (N x k), evenly resampled every `step` metres."""
    pts = np.vstack([xy, xy[:1]])
    keep = np.r_[True, np.linalg.norm(np.diff(pts[:, :2], axis=0), axis=1) > 0.05]
    pts = pts[keep]
    tck, _u = splprep(pts.T, s=smooth, per=True)
    dense = np.array(splev(np.linspace(0, 1, 20000, endpoint=False), tck)).T
    seg = np.linalg.norm(np.diff(np.vstack([dense, dense[:1]])[:, :2], axis=0), axis=1)
    s = np.r_[0, np.cumsum(seg)]
    total = s[-1]
    n = int(total // step)
    want = np.arange(n) * (total / n)
    ring = np.vstack([dense, dense[:1]])          # close the loop so the last stretch interpolates
    out = np.array([np.interp(want, s, ring[:, k]) for k in range(dense.shape[1])]).T
    return out, total


def project(line, tree, pts):
    """For points (N x 2): station (m along line), signed lateral offset (left +)."""
    n = len(line)
    _d, i = tree.query(pts)
    a, b = line[i], line[(i + 1) % n]
    seg = b - a
    L = np.linalg.norm(seg, axis=1)
    u = seg / L[:, None]
    rel = pts - a
    along = np.einsum("ij,ij->i", rel, u)
    lat = u[:, 0] * rel[:, 1] - u[:, 1] * rel[:, 0]
    return i * (TOTAL / n) + along, lat


def circ_median(stations, values, nbins):
    idx = np.floor(stations / (TOTAL / nbins)).astype(int) % nbins
    out = np.full(nbins, np.nan); spread = np.full(nbins, np.nan); count = np.zeros(nbins, int)
    order = np.argsort(idx)
    idx, values = idx[order], values[order]
    cuts = np.searchsorted(idx, np.arange(nbins + 1))
    for k in range(nbins):
        v = values[cuts[k]:cuts[k + 1]]
        count[k] = len(v)
        if len(v):
            out[k] = np.median(v)
            q75, q25 = np.percentile(v, [75, 25]); spread[k] = (q75 - q25) / 1.349
    # fill empty bins circularly
    good = ~np.isnan(out)
    xs = np.arange(nbins)
    out = np.interp(xs, xs[good], out[good], period=nbins)
    spread = np.interp(xs, xs[good], spread[good], period=nbins)
    return out, spread, count


def main():
    global TOTAL
    data = json.load(open(os.path.join(OUT, "laps.json")))
    laps = data["laps"]
    best_in = {}
    for l in laps:
        best_in[l["session"]] = min(best_in.get(l["session"], 1e9), l["time"])
    clean = [l for l in laps if l["time"] <= MAX_LAP and l["time"] <= best_in[l["session"]] * SESSION_SLACK]
    print("laps: %d total, %d clean" % (len(laps), len(clean)))

    P = []                                               # t, e, n, u, speed
    for l in clean:
        p = np.array(l["points"])
        d = np.linalg.norm(np.diff(p[:, 1:3], axis=0), axis=1) / np.diff(p[:, 0])
        v = np.r_[d[0], (d[:-1] + d[1:]) / 2, d[-1]]      # speed from neighbouring fixes
        P.append(np.c_[p, v])

    # start from the best lap, then refine against every clean lap three times
    best = min(clean, key=lambda l: l["time"])
    bpa = np.array(best["points"])
    bp = bpa[(bpa[:, 0] >= best["t0"]) & (bpa[:, 0] < best["t0"] + best["time"])][:, 1:3]
    line, TOTAL = resample_closed(bp, STEP, smooth=len(bp) * 1.0)
    print("start line from the best lap (%.3f s, %d fixes): %.1f m" % (best["time"], len(bp), TOTAL))
    allpts = np.vstack([p[:, 1:3] for p in P])
    allu = np.vstack([p[:, 3:4] for p in P])[:, 0]
    allv = np.vstack([p[:, 4:5] for p in P])[:, 0]
    for it in range(3):
        nb = len(line)
        tree = cKDTree(line)
        st, lat = project(line, tree, allpts)
        st %= TOTAL
        dlat, spread, count = circ_median(st, lat, nb)
        dlat = gaussian_filter1d(dlat, 5, mode="wrap")
        tang = np.roll(line, -1, axis=0) - np.roll(line, 1, axis=0)
        tang /= np.linalg.norm(tang, axis=1)[:, None]
        normal = np.c_[-tang[:, 1], tang[:, 0]]
        moved = line + normal * dlat[:, None]
        line, TOTAL = resample_closed(moved, STEP, smooth=0.0)
        print("pass %d: lap length %.1f m (%.3f mi), mean correction %.2f m" % (it + 1, TOTAL, TOTAL / 1609.344, np.abs(dlat).mean()))

    nb = len(line)
    tree = cKDTree(line)
    st, lat = project(line, tree, allpts); st %= TOTAL
    _d, spread, count = circ_median(st, lat, nb)
    up, upspread, _c = circ_median(st, allu, nb)
    up = gaussian_filter1d(up, 10, mode="wrap")
    speed, _s, _c = circ_median(st, allv, nb)
    speed = gaussian_filter1d(speed, 3, mode="wrap")

    # curvature from the smoothed line
    x = gaussian_filter1d(line[:, 0], 4, mode="wrap"); y = gaussian_filter1d(line[:, 1], 4, mode="wrap")
    dx, dy = np.gradient(x, STEP), np.gradient(y, STEP)
    ddx, ddy = np.gradient(dx, STEP), np.gradient(dy, STEP)
    k = (dx * ddy - dy * ddx) / np.power(dx * dx + dy * dy, 1.5)
    k = gaussian_filter1d(k, 3, mode="wrap")
    s = np.arange(nb) * (TOTAL / nb)

    # lat/lon back from local east/north/up
    ref = data["ref"]
    lat0, lon0 = math.radians(ref[0]), math.radians(ref[1])
    A, E2 = rrk.A, rrk.E2
    N0 = A / math.sqrt(1 - E2 * math.sin(lat0) ** 2)
    X0 = N0 * math.cos(lat0) * math.cos(lon0); Y0 = N0 * math.cos(lat0) * math.sin(lon0); Z0 = N0 * (1 - E2) * math.sin(lat0)
    def lla(e, n, u):
        dx_ = -math.sin(lon0) * e - math.sin(lat0) * math.cos(lon0) * n + math.cos(lat0) * math.cos(lon0) * u
        dy_ = math.cos(lon0) * e - math.sin(lat0) * math.sin(lon0) * n + math.cos(lat0) * math.sin(lon0) * u
        dz_ = math.cos(lat0) * n + math.sin(lat0) * u
        return rrk.ecef_to_lla(X0 + dx_, Y0 + dy_, Z0 + dz_)

    with open(os.path.join(OUT, "line.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["dist_m", "east_m", "north_m", "up_m", "lat", "lon", "speed_mph", "radius_ft", "turn", "lateral_spread_m", "fixes"])
        for i in range(nb):
            la, lo, _h = lla(line[i, 0], line[i, 1], up[i])
            r = 1 / abs(k[i]) * FT if abs(k[i]) > 1e-6 else 99999
            w.writerow(["%.1f" % s[i], "%.2f" % line[i, 0], "%.2f" % line[i, 1], "%.2f" % up[i], "%.7f" % la, "%.7f" % lo,
                        "%.1f" % (speed[i] * MPH), "%.0f" % min(r, 99999), "L" if k[i] > 0 else "R", "%.2f" % spread[i], count[i]])

    # corners: local curvature peaks tighter than 1500 ft
    R = np.where(np.abs(k) > 1e-6, 1 / np.abs(k), 1e9) * FT
    corners = []
    for i in range(nb):
        if R[i] < 1500 and R[i] <= R[(i - 1) % nb] and R[i] < R[(i + 1) % nb]:
            win = [(i + j) % nb for j in range(-40, 41)]
            if R[i] == min(R[w_] for w_ in win):
                corners.append(i)

    # split times: for every clean lap, time at each station (lap starts at its own gate time)
    splits = []
    for p in P:
        stl, _l = project(line, tree, p[:, 1:3]); stl %= TOTAL
        t = p[:, 0] - p[0, 0]
        # unwrap station so it rises through the lap
        unw = np.copy(stl)
        for j in range(1, len(unw)):
            while unw[j] < unw[j - 1] - TOTAL / 2: unw[j] += TOTAL
        splits.append((unw, t))
    s0 = np.median([u[0] for u, _t in splits])

    def split_at(station):
        out = []
        for unw, t in splits:
            target = station if station >= unw[0] else station + TOTAL
            if unw[0] <= target <= unw[-1]:
                out.append(np.interp(target, unw, t))
        return np.median(out) if out else float("nan")

    with open(os.path.join(OUT, "corners.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "dist_from_gate_m", "direction", "tightest_radius_ft", "speed_mph", "median_split_s", "east_m", "north_m", "up_m"])
        rows = []
        for i in corners:
            rows.append(((s[i] - s0) % TOTAL, i))
        rows.sort()
        for n, (dg, i) in enumerate(rows, 1):
            w.writerow([n, "%.0f" % dg, "left" if k[i] > 0 else "right", "%.0f" % R[i], "%.1f" % (speed[i] * MPH),
                        "%.2f" % split_at(s[i]), "%.1f" % line[i, 0], "%.1f" % line[i, 1], "%.1f" % up[i]])
            print("corner %2d at %5.0f m: %-5s radius %5.0f ft, %5.1f mph, split %6.2f s"
                  % (n, dg, "left" if k[i] > 0 else "right", R[i], speed[i] * MPH, split_at(s[i])))

    with open(os.path.join(OUT, "clean_laps.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["date", "session", "lap", "time_s"])
        for l in sorted(clean, key=lambda l: (l["date"], l["session"], l["lap"])):
            w.writerow([l["date"], l["session"], l["lap"], l["time"]])

    # ---- plots ----------------------------------------------------------------
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9, 9))
    for p in P:
        ax.plot(p[:, 1], p[:, 2], color="0.8", lw=0.3)
    sc = ax.scatter(line[:, 0], line[:, 1], c=speed * MPH, s=3, cmap="viridis", zorder=3)
    for n, (_dg, i) in enumerate(sorted(((s[i] - s0) % TOTAL, i) for i in corners), 1):
        ax.annotate(str(n), line[i], xytext=(6, 6), textcoords="offset points", fontsize=9, weight="bold")
    ax.set_aspect("equal"); plt.colorbar(sc, label="median speed (mph)", shrink=0.7)
    ax.set_title("Thunderhill East, bypass: average line from %d clean laps\n(grey: every lap; numbers: corners found)" % len(clean))
    ax.set_xlabel("east (m)"); ax.set_ylabel("north (m)")
    plt.savefig(os.path.join(OUT, "line.png"), dpi=80, bbox_inches="tight"); plt.close()

    order = np.argsort((s - s0) % TOTAL)
    dg = ((s - s0) % TOTAL)[order]
    fig, axs = plt.subplots(3, 1, figsize=(12, 9), sharex=True)
    axs[0].plot(dg / 1609.344, (speed * MPH)[order]); axs[0].set_ylabel("speed (mph)")
    axs[1].plot(dg / 1609.344, (up * FT)[order]); axs[1].set_ylabel("GPS height (ft)")
    axs[2].plot(dg / 1609.344, np.minimum(R, 3000)[order]); axs[2].set_ylabel("radius (ft, capped 3000)")
    axs[2].axhline(480, color="r", ls="--", lw=0.8); axs[2].text(0.01, 500, "tightest stock Race Drivin' road curve (480 ft)", color="r", fontsize=8)
    axs[2].set_xlabel("miles from the timing line")
    for n, (d_, i) in enumerate(sorted(((s[i] - s0) % TOTAL, i) for i in corners), 1):
        for a in axs: a.axvline(d_ / 1609.344, color="0.85", lw=0.6, zorder=0)
        axs[0].text(d_ / 1609.344, (speed[i] * MPH) - 6, str(n), ha="center", fontsize=8)
    fig.suptitle("Thunderhill East, bypass: median of %d clean laps" % len(clean))
    plt.savefig(os.path.join(OUT, "profile.png"), dpi=80, bbox_inches="tight"); plt.close()
    print("height range %.1f ft; median lateral spread %.2f m" % ((up.max() - up.min()) * FT, np.median(spread)))


if __name__ == "__main__":
    main()
