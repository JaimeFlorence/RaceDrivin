# Real race tracks for Race Drivin' Compact: Thunderhill and Sonoma

Two true-to-life California tracks as drivable tracks in Atari's **Race Drivin' Compact**
(`racedrivc`, rev 5):
- **Thunderhill Raceway Park, East Course with the bypass** (Willows). Finished and tuned.
- **Sonoma Raceway (Sears Point), long course**. Drivable, still being polished. See
  [Sonoma Raceway](#sonoma-raceway-sears-point).

Each is built from the real track's own data:
- my car's GPS logs from a #96 Spec Miata, 2010–2011: 160 laps at Thunderhill, 256 at Sonoma;
- USGS ground heights;
- OpenStreetMap;
- USGS aerial photos.

Then I tuned each one by driving it and walking it corner by corner from memory.

This is a hobby project for my own three Race Drivin' Compact cabinets. It runs in MAME today.
The goal is to burn them to EPROMs for the real machines.

> **No ROM data is in this repository.** Every tool here reads *your own* dumps of the game and
> writes patched images on your machine. Built images, game screenshots and ROM files are kept
> out by `.gitignore`.

![Map of the lap from GPS](AiM/thunderhill/line.png)

---

## Contents

- [Credit: Donnie Barnes](#credit-donnie-barnes)
- [What the track has](#what-the-track-has) (Thunderhill)
- [Sonoma Raceway (Sears Point)](#sonoma-raceway-sears-point)
- [How it's made](#how-its-made)
- [What's in this repository](#whats-in-this-repository)
- [Setting up](#setting-up)
- [Building the track](#building-the-track)
- [Driving it in MAME](#driving-it-in-mame)
- [Tuning it](#tuning-it)
- [What we learned about the game](#what-we-learned-about-the-game)
- [Putting it on a real machine](#putting-it-on-a-real-machine)
- [The AiM logger data](#the-aim-logger-data)
- [Data sources and their licences](#data-sources-and-their-licences)
- [Status and what's next](#status-and-whats-next)
- [Licence](#licence)

---

## Credit: Donnie Barnes

This project stands on **Donnie Barnes'** Race Drivin' work, especially his Virginia International
Raceway (VIR) track, his track compiler and his research notes. Without them it wouldn't exist.

- [djb-rh/rdp-fullscreen](https://github.com/djb-rh/rdp-fullscreen): track editor, compiler,
  model packer, the VIR build and the notes on the ROM formats. **This project imports its code
  directly.**
- [djb-rh/racedrivin-tools](https://github.com/djb-rh/racedrivin-tools): hardware-proven ROM
  patchers. This is the public face of the work above.
- [djb-rh/Arcade-RaceDrivin_MiSTer](https://github.com/djb-rh/Arcade-RaceDrivin_MiSTer), and
  his MAME scripts (`rd.lua`), which pick menus and set up controls.

His code is unchanged. Our scripts only load it and feed it Thunderhill data. The few bugs we hit
in shared code paths are listed under [What we learned](#what-we-learned-about-the-game). We
worked around them on our side.

---

## What the track has

**The road**
- The real lap shape: OpenStreetMap's centreline with the **Hill Bypass** spliced in, 4,596 m
  (2.856 mi). Checked against aerial photos.
- **Real width** measured from aerial photos every 10 m, each side separately. Most of the lap is
  37–42 ft. The start, the S-bend and the last hairpin widen to 55–74 ft.
- **Real elevation** from USGS 3DEP 10 m ground data: a 115 ft climb and fall, smoothed so it
  drives cleanly.
- **Banking** at Turns 1, 4, 6, 9, 10, 11 and 13. Off-camber at 3 and 5.
- **Track character** added on the walk: a dip at the Turn 9 apex, a blind crest at the Turn 11
  apex, and a bump before Turn 5.
- **Red and white kerbs** at the apexes of Turns 1, 3, 4, 6–14, plus the exits of 8 and 14.
- Grey asphalt, orange edge lines and grass verges that follow the road up and down hills.

**Around the track**
- The **footbridge** over the track near 3,800 m: deck, steel girder, rails, columns and stairs.
- **11 corner-worker stations** where OpenStreetMap places them: a hut and protective wall each.
- The **concrete pit wall** along the front straight.
- **Brake boards** at 300, 200 and 100 ft before every corner.
- 50 plants and trees. A cow outside Turn 3.

**Game set-up**
- The lap record shows my best clean bypass lap from the logger: **2:06.27**.
- One CHECKPOINT gantry, between Turns 6 and 7. Time top-ups at five points round the lap,
  because the game's clock can't hold more than 90 seconds.

Corner numbers match Thunderhill's official turn numbers:

| Turn | Direction | Tightest radius | Typical speed (my laps) | Lap distance |
|---|---|---|---|---|
| 1 | left | 423 ft | 87 mph | 262–337 m |
| 2 | left | 300 ft | 74 mph | 600–850 m |
| 3 | right | 259 ft | 66 mph | 1025–1175 m |
| 4 | left | 259 ft | 70 mph | 1225–1300 m |
| 5 | right | 319 ft | 75 mph | 1512–1587 m |
| 6 | left | 268 ft | 70 mph | 1675–1825 m |
| 7 | left | 661 ft | 88 mph | 1987–2050 m |
| 8 | left | 485 ft | 96 mph | 2225–2312 m |
| 9 | left | 242 ft | 71 mph | 2575–2675 m |
| 10 | left | 827 ft | 83 mph | 3087–3200 m |
| 11 | left | 219 ft | 66 mph | 3250–3337 m |
| 12 | right | 138 ft | 50 mph | 3362–3400 m |
| 13 | left | 661 ft | 77 mph | 3450–3500 m |
| 14 | right | 151 ft | 52 mph | 3925–4187 m |

Radius and speed come from the GPS racing line (`AiM/thunderhill/corners.csv`). The game's stock
road pieces are 480–1833 ft sweepers. **10 of these 14 corners are tighter than anything in the
stock game.** That's why the road is generated rather than assembled from stock parts.

![Speed, height and radius round the lap](AiM/thunderhill/profile.png)

---

## Sonoma Raceway (Sears Point)

The long course, built with the same pipeline: set `TRACK=sonoma` and the AiM tools,
`width.py`, `build_road.py` and `make_thunderhill.py` use Sonoma's data. Everything that's
particular to Sonoma is in one file, [`Sonoma/features.py`](Sonoma/features.py), with the reason
for each entry beside it.

**The road**
- The real lap shape: OpenStreetMap's long-course ways, matched to my racing line, 4,048 m
  (2.52 mi). Checked against aerial photos.
- **Real width** from the aerial photo every 10 m: mostly 29–50 ft. Turn 7 is double-wide on the
  outside, as it really is, and Turn 11 runs out to its tyre wall.
- **Real elevation** from USGS: 163 ft of height change, with the top of the lap at Turn 3a
  and the drop through the Carousel.
- **Road-shape fixes** where the map data was off: the S-wiggle out of the Turn 7 hairpin is
  smoothed, and Turns 8 and 8a sit on the photo's paved road.
- **Track character** from the walk: Turn 1 off-camber on the right, the dip at Turn 3 that
  loads the car before 3a, and the bump on the inside at the bottom of the Carousel.
- **23 kerbs**: apexes, exits, the wide entry kerbs at Turns 2 and 10, and Turn 7's second apex
  and exit.
- Wider grass on the high stretches, so the car doesn't drop to the game's flat ground when it
  runs wide.

**Around the track**
- **Walls:** the pit wall, the pit-exit wall, the drag-strip wall, the Turn 2 tyre wall, and the
  walls at Turn 10 and from Turn 11 to the line.
- The **Turn 2 grandstand**, and the **footbridge** between Turns 1 and 2, placed from the aerial
  photo.
- The pit-exit lane, paved beside Turn 1.
- **Brake boards** on the side where they really stand. There are none at Turns 1, 2, 3 and 3a.

**Game set-up**
- The lap record shows my best clean long-course lap: **1:56.64**.
- One CHECKPOINT gantry after the Carousel, and four time top-ups round the lap.

Turn numbers are Sonoma's official ones; speeds are from my laps:

| Turn | Direction | Typical speed | Lap distance |
|---|---|---|---|
| 1 | left, climbing | 93, then 74 mph | 64–356 m |
| 2 | right | 55 mph | 372–488 m |
| 3 | left | 70 mph | 654–740 m |
| 3a | right | 68 mph | 768–840 m |
| 4 | right | 49 mph | 962–1042 m |
| 5 | right | 75 mph | 1126–1278 m |
| 6 (Carousel) | left, 197° | 70 mph | 1422–1722 m |
| 7 | right, hairpin | 44 mph | 2136–2268 m |
| 8 | left | 74 mph | 2370–2422 m |
| 8a | right | 80 mph | 2434–2480 m |
| 9 | left | 86 mph | 2520–2612 m |
| — | right | 87 mph | 2632–2750 m |
| — | left kink | 98 mph | 2862–2910 m |
| 10 | right | 89 mph | 3136–3274 m |
| 11 | right, hairpin | 38 mph | 3566–3682 m |
| — | left kink | 77 mph | 3854–3914 m |

![Sonoma lap from GPS](AiM/sonoma/line.png)

---

## How it's made

```
AiM GPS logs ──► laps.py ──► line.py ──► racing line, corners, lap times
                                             │
OpenStreetMap ──► osm.py ◄───────────────────┘  (bypass spliced in, our timing line as zero)
USGS 3DEP ──────► (ground height every 2 m)
                     │
                     ▼
              centreline.csv ──► width.py (USGS NAIP aerial photo) ──► width.csv
                     │                                                   │
                     ▼                                                   ▼
              build_road.py: smoothed heights, height tweaks, per-side width
                     │
build_scenery.py: footbridge, stations, pit wall (OpenStreetMap + USGS)
                     │
                     ▼
make_thunderhill.py + Donnie's rdp-fullscreen code:
  • road models (near and far versions), banking, kerbs, verges, scenery, brake boards
  • a drivable road table every 12.5 m from the same centreline (so the car drives on what it sees)
  • routes, gates, the lap record, checksums
                     │
                     ▼
     patched chip images + BURN.md (socket, file, CRC, byte sum)
```

**Step by step**

1. **Racing line** (`AiM/tools/laps.py`, `line.py`). The logger's `.rrk` files hold GPS fixes, 4
   a second, as earth-centred coordinates. Laps are cut where the car crosses a line on the front
   straight. Clean laps are averaged into one racing line every 2 m. The tightest point of each
   corner gives its radius and speed.
2. **Centreline** (`AiM/tools/osm.py`). OpenStreetMap's loop goes *over the top* of the hill.
   The script cuts it where the "Hill Bypass" way leaves and rejoins, and splices the bypass in.
   It starts the lap at our timing line and adds USGS ground height every 2 m. The GPS heights
   are only a cross-check: they agree with USGS within 1.25 m rms, but USGS is steadier.
3. **Width** (`Thunderhill/width.py`). Grey asphalt has almost no colour tint; dry grass has a
   strong one. Measured from a NAIP aerial photo every 10 m, each side separately. Readings that
   hit kerb paint or the pit lane are thrown out and filled from their neighbours.
4. **Road shape** (`Thunderhill/build_road.py`). This follows Donnie's VIR method: a ribbon every
   10 m, heights smoothed, the lowest point at game height 0. It adds height tweaks for the
   Turn 9 dip and Turn 11 crest.
5. **Scenery** (`Thunderhill/build_scenery.py`). This builds the footbridge, corner stations and
   pit wall from OpenStreetMap, sat on USGS ground height.
6. **Game build** (`Thunderhill/make_thunderhill.py`). This cuts the road into ~175 m pieces, with
   a detailed near version and a cheap far version. It adds banking, kerbs and grass, and packs
   the pieces with Donnie's model packer. It compiles a one-world track with his compiler, using a
   drivable road table from the same centreline. Then it fixes the chip checksums and writes
   `BURN.md`.

---

## What's in this repository

```
README.md, LICENSE (GPL-3.0)
Thunderhill/
  make_thunderhill.py     the game build (Compact or cockpit set in, patched set out)
  build_road.py           road shape: centreline, smoothed heights, height tweaks, widths
  build_scenery.py        footbridge, corner stations, pit wall
  width.py, width.csv     track width measured from the aerial photo
  aerial.py, aerial/      fetch a NAIP photo of any stretch and draw the road and line on it
  view_road.py            3D viewer pages: thunderhill_road.html, thunderhill_view.html (open in a browser)
  landmarks/              OpenStreetMap features and ground heights near the track
  play_thunderhill_compact.sh   drive the Compact build in MAME
  play_thunderhill.sh, play.lua drive the cockpit build in MAME
  where.lua, where.py     "where am I?": press Esc in MAME, then where.py names the spot
  track_walk.md           every change made on the corner-by-corner walk, and why
  thunderhill_*.json/.obj model and placement exports (also used by the viewers)
Sonoma/
  features.py             everything particular to Sonoma: turns, kerbs, boards, camber, walls, fixes
  width.csv               track width measured from the aerial photo
  play_sonoma_compact.sh  drive the Sonoma build in MAME
  aerial_grid.py, build_check.py, walls_check.py   draw the road, line or walls on the aerial photo
  aerial/, landmarks/     photos and OpenStreetMap walls and buildings
  crash_test/             MAME scripts used to find out what crashes the car
AiM/
  README.md               logger file formats and the tools
  tools/                  decoders (rrk.py), the racing-line pipeline, tracks.py (per-track settings)
  thunderhill/, sonoma/   the results: racing line, corners, laps, centreline, heights, plots
  raw/                    my own AiM Race Studio 2 sessions, 2010–2012
  sessions.txt            every session with date and track
```

---

## Setting up

You need:

- **Your own Race Drivin' Compact rev 5 ROM dump.** These are the 31 chips of MAME's `racedrivc`
  set, as loose files in one folder. The build checks for the stock rev 5 part numbers. Other
  revisions aren't recognised yet.
- **Python 3.9+** with numpy, scipy, matplotlib and Pillow:
  ```
  python3 -m venv venv && venv/bin/pip install -r Thunderhill/requirements.txt
  ```
- **Donnie's rdp-fullscreen** cloned next to the two folders, as `djb-rh/rdp-fullscreen`. This
  was tested with commit `f333279`:
  ```
  mkdir djb-rh && git clone https://github.com/djb-rh/rdp-fullscreen djb-rh/rdp-fullscreen
  ```
  The layout should be:
  ```
  <this repo>/
    Thunderhill/  AiM/  djb-rh/rdp-fullscreen/
  ```
- **MAME** with the Hard Drivin' driver. Any MAME build with `racedrivc` works. Building only that
  family is quick:
  ```
  make SUBTARGET=hd SOURCES=src/mame/atari/harddriv.cpp TOOLS=0 -j10
  ```
  This makes a program called `hd`. The play scripts look for it in `~/MyCode/src/mame`. Set
  `MAME_DIR` to point elsewhere.

---

## Building the track

The track data (`AiM/thunderhill/*.csv`, `Thunderhill/width.csv`, `landmarks/`) is already in
the repo. Normally only the last step is needed:

```
cd Thunderhill
../venv/bin/python make_thunderhill.py /path/to/your/racedrivc -o thc_build
```

Output:
- `thc_build/racedrivc/`: a complete loose MAME set.
- `thc_build/racedrivc/BURN.md`: which chips changed, plus socket, file name, CRC and byte sum.
- `thc_build/info.json`: centreline, corners and brake-board spots, used by `where.py`.

The build prints the kerb blocks, polygon counts and checksums as it goes.

The build also takes a **cockpit** set (`racedriv`). The code is the same; it spots which set it
was given.

**Sonoma:** the same command with `TRACK=sonoma`, built into its own folder:
```
cd Thunderhill
TRACK=sonoma ../venv/bin/python make_thunderhill.py /path/to/your/racedrivc -o ../Sonoma/sc_build
```
To redo Sonoma's data, run the steps below with `TRACK=sonoma` set.

**To redo the data from scratch** (only needed if you change the logs or the line), run in order:
```
cd AiM/tools
python3 laps.py && python3 line.py && python3 elevation.py && python3 osm.py
cd ../../Thunderhill
python3 width.py && python3 build_road.py && python3 build_scenery.py
python3 view_road.py           # rebuilds the 3D viewer pages
```

`elevation.py`, `osm.py` and `aerial.py` fetch from the web the first time, then cache the
results. `laps.py` uses one driver's sessions; set `AIM_DRIVER=""` to use everyone's.

---

## Driving it in MAME

```
Thunderhill/play_thunderhill_compact.sh
```

Hands off for about 15 seconds while it coins up and picks the track and the automatic car (this
uses Donnie's `rd.lua`). Then:

| Key | Does |
|---|---|
| K | turn the key (also after an OFF ROAD reset) |
| A / S | gas / brake |
| ← → | steer (lock shrinks with speed) |
| N | neutral / drive |
| 5 | coin |
| Esc | quit |

The clock never runs out in this script. Use `FREETIME=0` to turn that off.

For Sonoma, run `Sonoma/play_sonoma_compact.sh`. Its drives are saved in `Sonoma/drives/`.
`where.py` reads Thunderhill drives only, so far.

**Every drive is recorded** in `Thunderhill/drives/<date-time>/`: a screenshot a second,
`drive_log.csv`, and `stop.txt`, the exact spot where Esc was pressed. Then:

```
python3 Thunderhill/where.py
```

It prints the lap distance, how far left or right of centre, which way the car points, the
corner, and the next brake board. That's how the track walk worked. Drive to a spot, press Esc,
then say what's wrong there.

---

## Tuning it

Most of what the track walk changed is a table near the top of a script:

| What | Where | Example |
|---|---|---|
| Banking per turn | `BANKS` in make_thunderhill.py | `("T9", 2575, 2675, 6.0, "L")`: degrees, which way. Optional: which half of the road, easing length |
| Bumps | `BUMPS` | `("T5 bump", 1494, "right", 1.0)` |
| Dips and crests | `ELEV_TWEAKS` in build_road.py | `("T11 apex crest", 3295, 45, 1.8)`: centre, half-length, metres |
| Kerbs | `KERBS` | `("T12 apex", 3375, 3410, "right")`; optional 5th field = block length |
| Time top-ups and gantries | `GATES`, `GATES_SHOWN` | the clock tops out at 90 s |
| Run-off before OFF ROAD | `WIDTH_MARGIN_M` | 5 m past the paint |
| Lap record shown | `BEST_LAP_S` | 126.271 |

Environment settings for experiments: `SEG_M` (physics segment length, default 12.5 m),
`BANK_EASE_M` (75), `ELEV_SMOOTH` (4 passes), `LOD_UNITS` (near/far switch, 26000 ≈ 200 m),
`HI_MAX_M`/`HI_MAX_DEG` (near-road strip size), `PLANTS_N` (50), `NO_KERBS=1`, `FLAT=1`.

`track_walk.md` has every change, the reason for it, and its side effects.

For Sonoma, the same kinds of tables are in `Sonoma/features.py`, plus a few of its own: `WALLS`,
`GRANDSTANDS`, `PAVED` (asphalt beside the track), `WIDEN` and `NARROW` (road width), `RECENTRE`
and `SMOOTH` (road-shape fixes) and `VERGE_WIDE` (wider grass).

---

## What we learned about the game

Most of this came from Donnie's notes. The rest we measured, often the hard way. "Measured" means
measured in MAME on rev 5 (Compact) or the cockpit set.

**Scale and shape**
- 1 game unit = 1/40 ft. The stock road is 40 ft wide, so everything is life-sized.
- Model coordinates are signed 16-bit, ±250 m from the model's origin, so a long road must be cut
  into pieces. A model mustn't straddle a 128 KB boundary in the object ROM.
- The car drives on a separate **road segment table**, not on the models you see. Each segment is
  one flat plane. Every change of slope or bank is a small step you feel, so shorter segments
  (12.5 m) drive smoother. Kerbs and verges are drawn only. The car never feels them.

**Drawing limits**
- About **490 polygons a frame**, drawn far to near. Past that, the *nearest* faces are dropped,
  so the road under the car vanishes first. Hence the near and far road versions, and strips
  sized by length and bend.
- **Points per model matter too.** Adding kerbs with their own points pushed some road pieces from
  78 points to about 200, and the road vanished there. Sharing corner points between kerb blocks
  (about 140 at most) fixed it. We haven't pinned down the exact limit.
- **511 placements reboots the game.** Stock uses at most 193.
- **A face shows from one side only.** Its corners must turn the same way as the road's. Several
  bugs were faces wound backwards: grass missing on the left side of climbs, an inside-out
  footbridge, huts with invisible walls.

**Bugs in shared code we worked around** (worth passing on to Donnie)
- *Face normals:* each face record picks its own normal by its id. The packer gave every face the
  same normal, so many read junk and were shaded or culled wrongly. `with_normals()` gives every
  face its true normal.
- *Freed model slots:* reusing every catalogue slot that no track places also overwrote objects
  the program draws itself: the ground, grass, explosions, checkpoint lights. Only freed
  track-scenery slots are reused now.
- *Car spawn:* the VIR build never repoints the road segment table, so the car spawned 570 m away.
  The one-world compiler does it right, so we use that.

**Crashes** (measured on the Compact)
- Walls, buildings and other scenery are **not solid**. The car drives through them. Only live
  objects (cones, signs, the cow, other cars) take part in collisions.
- The physics processor decides crashes; the main program only reads its result. A **hard
  landing** crashes the car: cracked windscreen, the replay of the car tumbling, then a reset.
  So does hitting another car.
- Making walls solid would mean changing the program chips, which this project keeps stock.

**Game rules**
- The clock tops out at **90 seconds** (22,500 units; 250 units = 1 s). A 4.6 km lap needs time
  top-ups along the way.
- "BEAT x TO CHALLENGE" is track 0's champion time plus a margin, both in the champion block.
- The flat ground around a track sits at start-line height. Past the grass strip beside a raised
  road, the car falls to it.
- There are **70 free catalogue slots** for new models, and each road piece uses two (near and
  far). On Sonoma, the walls and grandstand use the rest, so it has no roadside plants yet.

**Colours** (measured with a swatch strip):

| Code | Colour |
|---|---|
| 40 | road grey |
| 58 | edge-line orange |
| 44 | grass, matching the ground fill |
| 47 | white |
| 35 | red |
| 33 | black |
| 41 | yellow |
| 5 | light grey (concrete) |
| 38 | dark slate (steel) |

**Compact vs cockpit, rev 5 RAM**

| What | Compact | Cockpit |
|---|---|---|
| Off-road flag (3 = on road, 6 = off) | 0x9016D2 | 0x9016BA |
| Clock | 0x9016F2 | 0x9016DA |
| Steering | a count at 0x900F98 | an analog field |
| Car position | 0x900044 / 48 / 4C | same |
| Heading (cos, sin) | 0x900054 / 58 | — |

The object-name table sits at 0x4362A on the Compact and 0x435BE on the cockpit.

---

## Putting it on a real machine

**Not done yet.** The cabinets come first. Each machine must run stock, with its original chips
read and saved, before any track chips go in.

The Compact build changes **six 27C512 chips**. Program chips stay stock.
- 3D board: 10H, 10K, 10J, 10L.
- DSK: 30E and 10E.

All six byte sums end in their part number's last two digits, as the self-test expects. `BURN.md`
lists each socket with its file, CRC and byte sum.

Plan:
1. Read all chips twice with a T48 programmer.
2. Rebuild from that machine's own dumps.
3. Burn spare chips, so the originals stay safe.

---

## The AiM logger data

`AiM/raw/` holds my own AiM data logger sessions, 2010–2012, from a '96 Spec Miata (#96):
Thunderhill (bypass and Over The Top), Sears Point and others. Sessions by other drivers are not
published.

- `.rrk` holds **GPS positions**: 64-byte records, earth-centred X/Y/Z in centimetres
  (little-endian signed 32-bit), with a millisecond clock 12 bytes before X. 4 fixes a second.
  Decoder: `AiM/tools/rrk.py`.
- `.drk` is the session header: track name, driver, car and channel names. Channel samples aren't
  decoded yet.
- `.gpk`, `.dat`, `.bak` and Race Studio 3 `.xrk` files are not decoded.

Details are in [AiM/README.md](AiM/README.md). If you have AiM logs of your own track, the same
pipeline should work. Change the track name, the timing line and the reference point.

![Track width from the aerial photo](Thunderhill/width.png)

---

## Data sources and their licences

| Data | Source | Licence |
|---|---|---|
| Centreline, bypass, marshal posts, walls, footbridge, buildings | © OpenStreetMap contributors | [ODbL](https://www.openstreetmap.org/copyright) |
| Ground height | USGS 3DEP 10 m, via OpenTopoData `ned10m` | public domain |
| Aerial photos | USGS NAIP, via the National Map | public domain |
| Racing line, lap times, corner speeds | my own AiM logs | GPL-3.0, with this repo |

Thunderhill Raceway Park and Sonoma Raceway are real places. These are fan-made recreations of
their layouts for a private arcade restoration. They aren't affiliated with or endorsed by either
track. *Race Drivin'* is
Atari Games' work, and none of it is included here.

---

## Status and what's next

**Thunderhill**
- ✅ Full lap drives in MAME on the Compact build, with banking, elevation, kerbs and scenery.
- ✅ Corner-by-corner walk done from memory (see `track_walk.md`).
- 🔲 Confirm the kerb point fix holds round a whole lap.
- 🔲 Fine-tune on the real cabinet, with a wheel and pedals: banking angles, the Turn 9 dip, the
  Turn 5 bump, the Turn 11 crest.
- 🔲 Recognise rev 4 and rev 1 Compact chips, so each machine builds from its own dumps.
- 🔲 Burn and fit the six chips.
- 🔲 Decode the AiM `.xrk` and channel data.

**Sonoma**
- ✅ Full lap drives in MAME on the Compact build; corner-by-corner walk done from memory.
- 🔲 Confirm the brake-board sides at Turns 5, 6, 8, 8a and 9.
- 🔲 Roadside plants (needs free catalogue slots).
- 🔲 Fine-tune on the real cabinet.

**Both**
- 🔲 When a third track starts (Laguna Seca is likely), move the shared builder out of
  `Thunderhill/` so each track sits in its own folder.

---

## Licence

**GPL-3.0**, the same as Donnie's projects this builds on. See [LICENSE](LICENSE).
OpenStreetMap-derived data stays under the ODbL, as listed above.
