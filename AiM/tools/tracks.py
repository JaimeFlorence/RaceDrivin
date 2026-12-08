"""Per-track settings for the AiM tools.

Pick a track with the TRACK environment variable (default: thunderhill), e.g.
    TRACK=sonoma python3 laps.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

TRACKS = {
    "thunderhill": dict(
        title="Thunderhill East, bypass",
        session_name="Thunderhill Bypass",       # track name in ../sessions.txt
        folder="thunderhill",                     # output folder under AiM/
        ref=(39.5395, -122.3313, 0.0),            # local origin (lat, lon, ellipsoid h)
        near=(-2634068, -4161857, 4038729),       # ECEF point the GPS filter keeps within 20 km of
        gate_n=0.0, gate_e=(-40.0, 40.0),         # timing line: north = gate_n, east in this range
        gate_dir=None,                            # None = whichever way most crossings go
        max_lap=135.0,                            # slower laps are traffic, cool-downs or yellows
        # OSM: the closed loop goes over the hill; splice the "Hill Bypass" way into it.
        osm=dict(bbox=(39.525, -122.35, 39.555, -122.315), method="splice",
                 loop=28825115, bypass=1538451376),
    ),
    "sonoma": dict(
        title="Sonoma Raceway (Sears Point), long course",
        session_name="Sears Point",
        folder="sonoma",
        ref=(38.1606, -122.4550, 0.0),
        near=(-2694688, -4237153, 3919476),
        # Start/finish: the painted line on the front straight, 38.161562, -122.454694, about
        # 140 m before Turn 1. Seen on the NAIP aerial as the only stripe across the road within
        # 40 m (Sonoma/aerial/start_finish_zoom.png). The logger's own best laps (.drk header,
        # byte 159, ms) put it within about 10 m of there.
        # East 0..60 covers the track only; the pit lane crosses further west.
        gate_n=106.74, gate_e=(0.0, 60.0),
        gate_dir=1,
        max_lap=125.0,                            # best is about 116.6 s
        min_len=3900.0, max_len=4200.0,           # long course only (the 2011-10-30 laps were a 3.16 km layout)
        # OSM: the long course is split over several ways, with alternatives at Turn 7 and
        # Turns 8-9. "match" follows our racing line and uses whichever of these ways it drives on.
        osm=dict(bbox=(38.150, -122.470, 38.170, -122.445), method="match",
                 ways=[505453048, 1494191149, 505454376, 1494191150, 913592144,
                       834728156, 116036857]),
    ),
}

NAME = os.environ.get("TRACK", "thunderhill")
T = TRACKS[NAME]
OUT = os.path.join(HERE, "..", T["folder"])
