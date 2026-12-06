# AiM logger data

My own AiM data logger files from a '96 Spec Miata (#96), 2010–2012. Treat `raw/` as read-only.

## Folders

- `raw/`: my own sessions (other drivers' sessions are not published). AiM Race Studio 2 sessions (`.drk`, `.rrk`, `.gpk`, `.dat`, `.bak`), 4 newer `.xrk` files, and `GPX/` + `Tracks/` with Sears Point outlines.
- `sessions.txt`: every `.drk` with its date and track name (`date|track|file`).
- `tools/`: decoders and the Thunderhill pipeline.
- `thunderhill/`: the Thunderhill bypass results. See `../Thunderhill Track Project.md`.

## What's in the data

| Track (logger's name) | Sessions | Dates |
|---|---|---|
| Thunderhill Bypass | 29 | 2010-08-20 – 2011-08-14 |
| Thunderhill Over The Top (no bypass) | 14 | 2011-03 – 2011-08 |
| Sears Point / Infineon (Sonoma), incl. "jug handle" | 63 | 2010-09 – 2011-11 |
| MF Test Track | 13 | 2011-06 – 2012-01 |
| NP01, "Thill 3 mile" (`.xrk`) | 4 | not decoded |

No Laguna Seca. Two sessions have an unreadable track name (2010-11-06 `_003`, 2011-09-18 `_002`).

The session counts above include sessions by other drivers that are not published here. `tools/laps.py` uses only one driver's sessions (`AIM_DRIVER`, default mine); set `AIM_DRIVER=""` to use everyone's.

## File formats (what we've decoded)

- **`.drk`**: session header. Starts with `RDX\x02`. Readable strings near the top: file name and date, car ("#96 Spec Miata"), **track name**, driver, then channel names (Engine_RPM, Steering, Water_Temp, Oil_Press, Throttle, Brake_Pressure, accelerations, Calculated_Gear, GPS_Speed, GPS_Heading, GPS_Nsat, ...). `sessions.txt` was built from those strings. Channel samples aren't decoded yet.
- **`.rrk`**: **GPS positions.** 64-byte records. Earth-centred X, Y, Z as little-endian signed 32-bit integers in **centimetres**; a millisecond clock (u32) sits 12 bytes before X. **4 fixes per second.** Records are found by scanning for X/Y/Z near the track. Decoder: `tools/rrk.py` (`fixes()`, `enu()`, `ecef_to_lla()`).
- `.gpk`, `.dat`, `.bak`: not decoded. Early guesses at `.gpk` never found positions.
- `.xrk`: AiM's newer Race Studio 3 format. Not decoded.

## Tools

Python 3 with `pip install -r tools/requirements.txt`.

```
cd AiM/tools
python3 laps.py    # bypass sessions -> ../thunderhill/laps.json (laps cut at a timing line on the front straight)
python3 line.py    # clean laps -> line.csv, corners.csv, clean_laps.csv, line.png, profile.png
python3 elevation.py  # USGS ground height along line.csv -> usgs_ground.csv, elevation.png (cached)
python3 osm.py        # OSM centreline with the bypass spliced in -> centreline.csv, centreline.png (cached)
```

- Local coordinates are metres east/north/up from 39.5395 N, −122.3313 W, ellipsoid height 0.
- The timing line is north = 0, east −40…40 m, crossed southbound. It isn't the official start/finish line, but full-lap times don't depend on that.
- To do another track or the "Over The Top" layout, change `sessions(track=...)` in `laps.py`, plus the timing line and reference point.
