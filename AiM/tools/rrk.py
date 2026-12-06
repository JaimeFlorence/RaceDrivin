"""Read GPS fixes from AiM .rrk files: 64-byte records, ECEF X/Y/Z int32 cm at +12, ms clock at +4."""
import struct, math
A, E2 = 6378137.0, 6.69437999014e-3
def ecef_to_lla(x, y, z):
    lon = math.atan2(y, x); p = math.hypot(x, y); lat = math.atan2(z, p*(1-E2))
    for _ in range(5):
        N = A/math.sqrt(1-E2*math.sin(lat)**2); h = p/math.cos(lat) - N
        lat = math.atan2(z, p*(1 - E2*N/(N+h)))
    return math.degrees(lat), math.degrees(lon), h
def fixes(path, near=(-2634068, -4161857, 4038729), box=20000):
    d = open(path, "rb").read(); out = []; o = 0; first = None
    while o < len(d) - 24:
        x, y, z = struct.unpack_from("<3i", d, o)
        if all(abs(v/100 - c) < box for v, c in zip((x, y, z), near)):
            t = struct.unpack_from("<I", d, o-12)[0]
            out.append((t/1000.0, x/100, y/100, z/100)); o += 64; continue
        o += 1
    return out
def enu(fx, ref=None):
    lat0, lon0, h0 = ref or ecef_to_lla(*fx[0][1:])
    la, lo = math.radians(lat0), math.radians(lon0)
    N = A/math.sqrt(1-E2*math.sin(la)**2)
    X0 = (N+h0)*math.cos(la)*math.cos(lo); Y0 = (N+h0)*math.cos(la)*math.sin(lo); Z0 = (N*(1-E2)+h0)*math.sin(la)
    out = []
    for t, x, y, z in fx:
        dx, dy, dz = x-X0, y-Y0, z-Z0
        e = -math.sin(lo)*dx + math.cos(lo)*dy
        n = -math.sin(la)*math.cos(lo)*dx - math.sin(la)*math.sin(lo)*dy + math.cos(la)*dz
        u = math.cos(la)*math.cos(lo)*dx + math.cos(la)*math.sin(lo)*dy + math.sin(la)*dz
        out.append((t, e, n, u))
    return out
