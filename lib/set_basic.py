# Fallback supermarket set (Nima). build(dark) -> dict of location empties. Front of store is y<0, aisles run +y.
import bpy, math, random
from toon import toon_mat
from prims import box, sph, cyl, empty
H = 4.0
LAMPS = []
def build(dark=False, seed=7):
    random.seed(seed)
    f = 0.3 if dark else 1.0
    tm = lambda n, c, **k: toon_mat(n, tuple(x * f for x in c), **k)
    floor = tm('floor', (0.62, 0.66, 0.66)); ceil = tm('ceil', (0.36, 0.38, 0.42)); wall = tm('wall', (0.82, 0.8, 0.72))
    shelf = tm('shelf', (0.78, 0.8, 0.84)); counter = tm('counter', (0.25, 0.45, 0.6)); belt = tm('belt', (0.12, 0.12, 0.14))
    prod = [tm(f'p{i}', c) for i, c in enumerate([(0.9, 0.25, 0.2), (0.95, 0.75, 0.2), (0.2, 0.55, 0.9), (0.3, 0.8, 0.4), (0.95, 0.5, 0.75), (0.95, 0.95, 0.9), (0.55, 0.3, 0.8), (0.95, 0.55, 0.15)])]
    glass = toon_mat('glass', (0.55, 0.85, 1.0), emit=1.6 if not dark else 0.5)
    night = toon_mat('night', (0.05, 0.08, 0.2), emit=0.6)
    sign = toon_mat('sign', (1.0, 0.25, 0.3), emit=3.0 if not dark else 1.2)
    box('floor', (0, 10, -0.05), (14, 32, 0.1), floor); box('ceil', (0, 10, H), (14, 32, 0.1), ceil)
    box('wallL', (-6.5, 10, H / 2), (0.2, 32, H), wall); box('wallR', (6.5, 10, H / 2), (0.2, 32, H), wall)
    # front wall with glass doors + night outside
    box('frontL', (-3.5, -5.5, H / 2), (6, 0.2, H), wall); box('frontR', (5.0, -5.5, H / 2), (3, 0.2, H), wall)
    box('doorglass', (2.25, -5.55, 1.2), (2.5, 0.08, 2.4), night); box('doortop', (2.25, -5.5, 3.2), (2.5, 0.2, 1.6), wall)
    box('doorframe', (2.25, -5.45, 0.02), (2.6, 0.1, 0.04), belt); box('doorbar', (2.25, -5.45, 1.1), (0.06, 0.1, 2.2), belt)
    box('opensign', (-1.5, -5.4, 2.9), (1.6, 0.05, 0.4), sign)
    # aisles: shelves at x = -4.2, -1.4, 1.4, 4.2 => aisles centred at x=-2.8, 0, 2.8
    for i, x in enumerate((-4.2, -1.4, 1.4, 4.2)):
        for seg in range(7):
            y = 1.5 + seg * 2.6
            box('sh', (x, y, 1.1), (0.9, 2.5, 2.2), shelf)
            for side in (-1, 1):
                for lvl in range(4):
                    z = 0.25 + lvl * 0.52
                    box('pl', (x + side * 0.47, y, z - 0.18), (0.06, 2.5, 0.04), shelf)
                    yy = y - 1.15
                    while yy < y + 1.1:
                        k = random.random(); m = random.choice(prod); wdt = random.uniform(0.14, 0.28)
                        if random.random() < 0.08: yy += wdt; continue
                        wdt *= 1.6
                        if k < 0.45:
                            h = random.uniform(0.2, 0.42); box('pr', (x + side * 0.3, yy + wdt / 2, z - 0.16 + h / 2), (0.28, wdt * 0.9, h), m)
                        elif k < 0.8:
                            r = 0.07; cyl('can', (x + side * 0.3, yy + r, z - 0.05), r, 0.22, m, verts=12); wdt = 0.15
                        else:
                            r = 0.06; cyl('btl', (x + side * 0.3, yy + r, z + 0.01), r, 0.34, m, verts=12); wdt = 0.13
                        yy += wdt
    # fridge wall
    box('fridge', (0, 20.5, 1.2), (12, 0.4, 2.4), glass)
    for k in range(9): box('fdiv', (-5.4 + k * 1.35, 20.25, 1.2), (0.06, 0.1, 2.4), shelf)
    # checkout front-left
    box('counter', (-3.2, -2.5, 0.5), (2.6, 0.9, 1.0), counter); box('belt', (-3.2, -2.5, 1.02), (2.4, 0.6, 0.04), belt)
    box('register', (-4.1, -2.5, 1.25), (0.5, 0.4, 0.45), belt); box('screen', (-4.1, -2.72, 1.4), (0.35, 0.02, 0.22), glass)
    # speaker on ceiling
    cyl('speaker', (-0.5, -2.0, H - 0.12), 0.28, 0.14, belt)
    # ceiling lamps grid
    lampm = toon_mat('lamp', (1, 1, 0.94), emit=6.0)
    del LAMPS[:]
    for x in (-2.8, 0, 2.8):
        for j in range(8):
            y = -3.5 + j * 3.0
            o = box('lamp', (x, y, H - 0.06), (0.45, 1.8, 0.05), lampm)
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(55), 0, math.radians(25))); s = bpy.context.object; s.name = 'sun'; s.data.energy = 1.4
    for x in (-2.8, 0, 2.8):
        for y in (-3, 3, 9, 15):
            bpy.ops.object.light_add(type='AREA', location=(x, y, H - 0.25)); l = bpy.context.object; l.name = 'lampL'
            l.data.energy = 420; l.data.size = 2.0; l.data.color = (0.93, 0.98, 1.0); LAMPS.append(l)
    locs = {
        'entrance': (2.25, -4.6, 0, math.pi), 'door': (2.25, -5.45, 1.2, math.pi),
        'aisle1': (-2.8, 6, 0, 0), 'aisle2': (0, 6, 0, 0), 'aisle3': (2.8, 6, 0, 0), 'aisle4': (2.8, 12, 0, 0),
        'checkout': (-3.2, -2.5, 0, 0), 'fridge': (0, 19.8, 0, 0), 'speaker': (-0.5, -2.0, H - 0.12, 0),
        'ceiling_lights': (0, 1.0, H - 0.06, 0), 'backroom_door': (-6.4, 14, 1.2, math.pi / 2), 'hero': (-2.6, -3.5, 0, 0),
    }
    return {k: empty('LOC_' + k, v[:3], v[3]) for k, v in locs.items()}, lampm
