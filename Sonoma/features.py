"""Sonoma Raceway long course: official turn numbers and kerbs, for the track build.

Distances are metres from the painted start/finish line along AiM/sonoma/centreline.csv.
Turn numbers confirmed by the user 2026-12-06 ("8 / 8a / 9 / unnamed").
"""

# (number, direction, from m, to m, apex m). "--" = a bend with no official number.
TURNS = [
    ("T1", "L", 64, 356, 250),       # long climbing left in two parts, 93 then 74 mph
    ("T2", "R", 372, 488, 408),      # top of the climb, 55 mph
    ("T3", "L", 654, 740, 706),      # 70 mph
    ("T3a", "R", 768, 840, 794),     # highest point of the lap, 68 mph
    ("T4", "R", 962, 1042, 1002),    # 49 mph
    ("T5", "R", 1126, 1278, 1156),   # 75 mph
    ("T6", "L", 1422, 1722, 1580),   # the Carousel, 197 deg, 70 mph
    ("T7", "R", 2136, 2268, 2158),   # hairpin, 44 mph
    ("T8", "L", 2370, 2422, 2400),   # 74 mph
    ("T8a", "R", 2434, 2480, 2452),  # 80 mph
    ("T9", "L", 2520, 2612, 2546),   # 86 mph
    ("--", "R", 2632, 2750, 2656),   # 87 mph, no number
    ("--", "L", 2862, 2910, 2898),   # slight kink, 98 mph
    ("T10", "R", 3136, 3274, 3162),  # 89 mph
    ("T11", "R", 3566, 3682, 3614),  # hairpin, 38 mph
    ("--", "L", 3854, 3914, 3878),   # kink before the line, 77 mph
]

# Kerbs: (name, from m, to m, side), same format as Thunderhill's KERBS. Short, near road version
# only, neighbouring blocks share corner points (Thunderhill lessons: unshared corners pushed road
# pieces from 78 to ~200 points and they vanished; one 500-block kerb broke the polygon budget).
# Apexes on the inside of the tightest part. Exits on the outside where our racing line ran past
# the photo-measured edge (Sonoma/width.csv), i.e. where the user used the kerb.
# "keep" order: if the road vanishes anywhere, drop kerbs from the bottom of this list first.
KERBS = [
    ("T2 apex", 375, 480, "right"),         # user: "extends much further along the inside of the turn"
    ("T3 apex", 685, 725, "left"),
    ("T3a apex", 780, 810, "right"),
    ("T4 apex", 985, 1020, "right"),
    ("T5 apex", 1150, 1220, "right"),       # line on the kerb 1180-1220
    ("T6 apex", 1555, 1610, "left"),        # Carousel, middle of the long arc
    ("T7 apex", 2145, 2170, "right"),       # hairpin
    ("T8 apex", 2385, 2415, "left"),
    ("T8a apex", 2440, 2500, "right"),      # line on the kerb to 2500
    ("T9 apex", 2530, 2580, "left"),
    ("T10 apex", 3150, 3200, "right"),
    ("T11 apex", 3600, 3640, "right"),      # hairpin
    ("T1 apex", 230, 280, "left"),
    ("unnamed R apex", 2640, 2700, "right"),  # line on the kerb 2650-2700
    # exits, outside of the corner
    ("T2 exit", 480, 540, "left"),          # line up to 1.9 m past the edge
    ("T4 exit", 1060, 1100, "left"),        # up to 3.6 m past at 1100
    ("T10 exit", 3300, 3340, "left"),       # up to 2.2 m past
    ("unnamed R exit", 2810, 2870, "left"),
    ("kink apex", 3865, 3895, "left"),
]

# Not a kerb: T3a exit to T4 entry, 860-970 m, the line runs 1-2 m past the measured left edge for
# 110 m. Too long for a kerb; likely a paved shoulder the hazy photo missed. Widen the road instead.
WIDEN = [(860, 970, "left", 2.0),
         # "The track is double-wide all through Turn 7" (user). Photo (Sonoma/aerial/t7.png): the extra
         # paving is on the outside (driver's left), where the other layouts' hairpin loops 10-18 m further out.
         (2110, 2140, "left", 4.5), (2140, 2300, "left", 9.0), (2300, 2330, "left", 4.5)]
# T11 hairpin: the photo's tyre wall runs 4-6 m outside our outer edge (driver's left) from about 3600 to
# 3660 m (Sonoma/aerial overlay, 2026-12-06). Widened on the outside, easing in and out.
WIDEN += [(3575, 3595, "left", 2.0), (3595, 3665, "left", 4.0), (3665, 3685, "left", 2.0)]
WIDEN_MAX_M = 16.0                  # Sonoma's half-width cap with WIDEN (Thunderhill's 13 m cap stays)

# Extra road-piece cuts (m). Pieces are normally 175 m; these halve the ones where kerbs crowd in,
# keeping every near road piece at or under ~140 points (Thunderhill: ~200 points made pieces vanish).
ROAD_CUTS_M = [440, 1140, 1490, 2250, 2540, 2620]   # 2250: T7's three kerbs in one piece

# ---- Track walk with the user, 2026-12-06 ----

# Kerbs added on the walk. A 6th field is the kerb's width across (m); default 1.0.
# The 5th field is the block length (m); default 2.0.
KERBS += [
    # "kurbing on the left as you approach the turn-in for Turn 2 ... ends right where you need to
    # turn-in, and you should have two wheels on the wide kurbing" (user)
    ("T2 entry", 325, 372, "left", 2.0, 1.8),
    # "a large curbing at the turn-in for Turn 10 ... an entire car-width (or almost) on the curbing" (user)
    ("T10 entry", 3085, 3136, "left", 2.0, 1.8),
    # "curbing driver's right at the 'second apex' of Turn 7, and then exit curbing at the exit, driver's left" (user)
    ("T7 second apex", 2195, 2250, "right"),   # the hairpin's second bend (road turns again 2200-2260)
    # Inside edge checked on the photo 2026-12-06: this kerb sits on the island's painted kerb, so the
    # road is right there. The averaged logged line just runs 4-7 m wide of it.
    ("T7 exit", 2270, 2310, "left"),
]

# Brake boards: which side of the track, per official turn. Not listed = right (until walked).
# None = no boards. Boards stand 300/200/100 ft before the turn's start (TURNS "from").
BOARDS = {
    "T1": None,                    # user, driving it: "The braking markers in Turn 1 don't exist."
    "T3": None, "T3a": None,       # user: "no brake markers in 3 or 3a"
    "T4": "left",                  # user: "braking markers for Turn 4 on Driver's left"
    "T7": "left",                  # user
    "T10": "left",                 # user
    "T11": "left",                 # user: "The brake markers for Turn 11 are on Driver's Left"
    "T2": None,                    # user: "no braking markers in the right, in Turn 1" - those were T2's
                                   # (300/200/100 ft before T2 falls inside T1)
}

# Camber, same format as Thunderhill's BANKS:
# (name, from m, to m, degrees, turn direction L/R, which half, easing m).
# Negative degrees on a turn = off-camber (the outside is lower).
BANKS = [
    # "As you come up the hill through Turn 1, the track is off-camber (to the driver's right) from
    # about the middle of the track to the right" (user). Best grip on the left. 3 deg is a first guess.
    ("T1", 120, 330, -3.0, "L", "right", 40.0),
]

# One-sided bumps, Thunderhill's format: (name, lap m, side, degrees of tilt for one 12.5 m stretch).
BUMPS = [
    # "a big bump that extends across the track at the bottom of the carousel ... mild at mid-track and
    # doesn't exist on the driver's right side, but if you are inside it will upset the car" (user).
    # Lowest point of the Carousel: 1640 m. 1.5 deg is a first guess (Thunderhill's T5: 2.5 too violent, 1.0 a bit).
    ("Carousel bottom bump", 1640, "left", 1.5),
]

# Walls: (name, from m, to m, side, distance m, height m[, "tyres"]). "tyres": a black tyre stack in front. From > to wraps past the line.
# Distance is from the track's CENTRE (the photo's edge readings are noisy beside other pavement);
# a pair (a, b) ramps from a to b. 4 ft = 1.22 m. Distances from the OSM walls
# (Sonoma/landmarks/osm_barriers.json) measured against our centreline.
WALLS = [
    # "Plain concrete about 4' tall. Run all the way from the entrance to Turn 11 all the way to the
    # turn-on for Turn 1. At that point the Pit Exit wall (drivers left) continues up the hill under
    # the over-head bridge" (user)
    ("T11 to the kink", 3566, 3830, "left", 7.0, 1.22),      # OSM: concrete and tyres, ~1.5 m past the edge
    ("pit wall", 3830, 120, "left", 8.6, 1.22),               # OSM pit wall: 8.4-9.1 m from the centre
    # The pit-exit lane runs between this wall and the track (photo, Sonoma/aerial/walls_t1.png)
    ("pit exit wall", 120, 160, "left", (8.6, 13.0), 1.22),
    ("pit exit wall", 160, 285, "left", 13.0, 1.22),          # OSM: 12-17 m from the centre, under the footbridge
    # "Concrete wall between the track and the drag strip" (user). Drag strip runs beside the
    # straight from about 3900 m to where Turn 1 pulls away, about 120 m (photo).
    ("drag strip wall", 3900, 120, "right", 6.5, 1.22),
    # "a wall and grand stands on the outside (driver's left) in Turn 2. So if you go off you are in the
    # tires and wall" (user, who remembers 3-4 car widths of run-off). OSM walls 2259/2260 and the photo
    # both put it 23-32 m from the centre, about 20 m past the edge. Map position used; user to judge.
    ("T2 tyre wall", 380, 410, "left", 24.0, 1.22, "tyres"),
    ("T2 tyre wall", 410, 500, "left", (31.0, 23.5), 1.22, "tyres"),
    # T10: "There is a wall with very little run-off...maybe two car width" (user). Not in OSM on this side;
    # on the outside (driver's left), about 2 car widths past the edge.
    ("T10 wall", 3120, 3380, "left", 8.5, 1.22),     # photo (Sonoma/aerial/walls_t10.png): dark barrier on the outside, ~9 m from the centre, 3120-3380 m
]

# Grandstands: (name, from m, to m, side, front's distance from the centre m, depth m, height m).
# T2: OSM grandstand 1414701939, front 29-38 m from the centre, 400-540 m (Sonoma/landmarks/osm_buildings_t2.json).
GRANDSTANDS = [("T2 grandstand", 405, 535, "left", 33.0, 14.0, 7.0)]

# Road half-width caps (from m, to m, side, max half-width m): where the photo took neighbouring
# pavement for track. 200-290 m: the pit-exit lane read as road (half-widths of 14 m at 220 and 280).
NARROW = [(200, 290, "left", 6.0)]

# Footbridge between T1 and T2 (user: "the foot-bridge that goes across the track between Turn 1 and
# Turn 2"). OSM way 1382620985 (77 m with its approaches). Deck ends read off the photo
# (Sonoma/aerial/footbridge_grid.png), local metres (east, north): it crosses at about 290 m.
FOOTBRIDGE = ((-274.0, 179.0), (-243.0, 133.0))

# Paved beside the track (asphalt instead of grass, out to the wall; drivable, not off-road):
# (from m, to m, side, what). "The grass on driver's left after the outer pit wall ends is actually
# asphalt (track color) as it is the Pit Exit" (user, driving it).
PAVED = [(120, 290, "left", "pit exit")]

# Road-shape fixes (user: "Something isn't quite right through the esses (exit of 7 through Turn 9)").
# Found 2026-12-06: (1) 2250-2340 the OSM join out of the Turn 7 hairpin leaves an S-wiggle the racing line
# doesn't have (road +3 then +36 then -21 deg per 40 m; line a smooth +53 to +4); (2) T8/T8a the paved road
# on the photo sits up to 3.4 m left of OSM's centre (2400 m: 8.8 m left, 2.0 m right).
# RECENTRE: move the centreline onto the photo's paved middle (edges stay where measured).
# SMOOTH: smooth the centreline's shape (Gaussian, sigma m).  Both fade in and out over FIX_EASE_M.
RECENTRE = [(2300, 2620)]           # was 2250: its ease reached into the hairpin's top
SMOOTH = [(2280, 2335, 15.0, 15.0)]  # (from, to, sigma m, ease m). Was (2230, 2350, 20) with 30 m ease: it
                                     # cut the hairpin's top and moved the road 3-4 m to the inside (user's
                                     # kerb notes for T7 showed it)
FIX_EASE_M = 30.0
RECENTRE_MAX_M = 4.0

# Height changes on top of the smoothed survey heights, Thunderhill's format:
# (name, lap m at the centre, half length m, metres up (+) or down (-)), cosine-shaped.
ELEV_TWEAKS = [
    # "Right where the car is there is a pretty aggressive dip that causes the car to compress and have a
    # TON of grip as you turn left ... It's that dip that enables this 3 and 3a section to be very fast"
    # (user, stopped at 710 m). Survey: lowest at 680-700 m, then a 12% climb to 3a; the game's height
    # smoothing had flattened the bottom to 0.2 m. 1.2 m is a first guess.
    # v1 (700, 25, -1.2) was "way too upsetting ... it wants to bounce there" (user). The real dip is
    # "gradual enough to compress the suspension all the way down" and gives a ton of grip turning left:
    # longer and a little shallower.
    ("T3 apex dip", 695, 60, -1.0),
]

# Wider grass where the road sits high above the start line's height (the game's flat ground): past a
# 20 m strip the car falls to that ground. Seen on test drives: the T1 climb (right), after T3a (left,
# the highest part of the lap), the Carousel exit (right). (from m, to m, side, grass width m).
# Grass still stops short of any other part of the track. User 2026-12-06: "Let's do all of that."
VERGE_WIDE = [(200, 380, "right", 50.0), (820, 1020, "left", 50.0), (1450, 1800, "right", 50.0)]
