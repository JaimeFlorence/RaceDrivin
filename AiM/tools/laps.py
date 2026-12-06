#!/usr/bin/env python3
"""Cut every Thunderhill Bypass session into laps.

    python3 laps.py            (run from AiM/tools)

Reads ../sessions.txt and ../raw/*.rrk. Writes ../thunderhill/laps.json:
every lap with its time, session, and points (t, east, north, up) in metres
relative to a fixed reference near the front straight.
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rrk

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
OUT = os.path.join(HERE, "..", "thunderhill")
REF = (39.5395, -122.3313, 0.0)     # local origin (lat, lon, ellipsoid h)
GATE_N, GATE_E = 0.0, (-40.0, 40.0)  # timing line: north = 0 across the front straight


DRIVER = os.environ.get("AIM_DRIVER", "Jaime Florence")   # only this driver's sessions ("" = everyone)


def sessions(track="Thunderhill Bypass"):
    for line in open(os.path.join(HERE, "..", "sessions.txt")):
        parts = line.rstrip("\n").split("|")
        if len(parts) == 3 and parts[1] == track and \
                parts[2].replace("_", " ").startswith(DRIVER):
            yield parts[0], parts[2][:-4]          # date, file stem


def crossings(p):
    """Times the car crosses the gate going in the dominant direction."""
    out = []
    for a, b in zip(p, p[1:]):
        if b[0] - a[0] > 1.0:                      # a gap in the log: never time across it
            continue
        if (a[2] - GATE_N) * (b[2] - GATE_N) < 0:
            f = (GATE_N - a[2]) / (b[2] - a[2])
            e = a[1] + f * (b[1] - a[1])
            if GATE_E[0] <= e <= GATE_E[1]:
                out.append((a[0] + f * (b[0] - a[0]), 1 if b[2] > a[2] else -1))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    laps, report = [], []
    for date, stem in sessions():
        path = os.path.join(RAW, stem + ".rrk")
        if not os.path.exists(path):
            report.append((date, stem, "no .rrk file")); continue
        p = rrk.enu(rrk.fixes(path), REF)
        xs = crossings(p)
        if not xs:
            report.append((date, stem, "no gate crossings")); continue
        direction = max((1, -1), key=lambda d: sum(1 for _t, k in xs if k == d))
        ts = [t for t, k in xs if k == direction]
        n = 0
        for t0, t1 in zip(ts, ts[1:]):
            pts = [q for q in p if t0 - 0.5 <= q[0] <= t1 + 0.5]
            gaps = max((b[0] - a[0] for a, b in zip(pts, pts[1:])), default=99)
            if gaps > 1.0:
                continue                           # a hole in the log mid-lap
            laps.append({"date": date, "session": stem, "lap": n + 1, "time": round(t1 - t0, 3),
                         "t0": t0, "points": [[round(v, 3) for v in q] for q in pts]})
            n += 1
        report.append((date, stem, "%d laps" % n))
    json.dump({"ref": REF, "direction": direction, "laps": laps}, open(os.path.join(OUT, "laps.json"), "w"))
    for r in report:
        print("%s  %-48s %s" % r)
    print("total laps:", len(laps))


if __name__ == "__main__":
    main()
