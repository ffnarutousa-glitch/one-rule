# Fallback toon characters (Nima). make_char(who, pose, face, loc, yaw, dark) -> root empty
import bpy, math
from toon import toon_mat
from prims import box, sph, cyl, empty
LOOK = {
    'hero': dict(skin=(0.95, 0.8, 0.65), top=(0.85, 0.65, 0.15), legs=(0.2, 0.25, 0.4), hat='beanie', hatc=(0.9, 0.12, 0.12), h=1.0),
    'cashier': dict(skin=(0.9, 0.74, 0.62), top=(0.25, 0.45, 0.6), legs=(0.25, 0.25, 0.3), hat='bun', hatc=(0.75, 0.75, 0.78), h=0.95, apron=True),
    'stranger': dict(skin=(0.78, 0.6, 0.48), top=(0.16, 0.17, 0.2), legs=(0.14, 0.15, 0.18), hat='hair', hatc=(0.12, 0.08, 0.06), h=1.08, tie=True),
}
def make_char(who, pose='stand', face='neutral', loc=(0, 0, 0), yaw=0.0, dark=False):
    L = LOOK.get(who, LOOK['hero']); f = 0.45 if dark else 1.0
    tm = lambda n, c: toon_mat(f'{who}_{n}', tuple(x * f for x in c))
    skin, top, legs, hatc = tm('skin', L['skin']), tm('top', L['top']), tm('legs', L['legs']), tm('hat', L['hatc'])
    white = tm('eyew', (1, 1, 1)); black = toon_mat('eyeb', (0.02, 0.02, 0.03))
    root = empty(f'CHAR_{who}', loc, yaw); s = L['h']
    lean = math.radians(18) if pose == 'run' else 0
    body = empty(f'{who}_body', (0, 0, 0)); body.parent = root; body.rotation_euler = (lean, 0, 0)
    for ax in (-1, 1):
        cyl('leg', (ax * 0.12, 0, 0.42 * s), 0.09, 0.84 * s, legs, parent=body)
        sph('shoe', (ax * 0.12, -0.06, 0.04), 0.1, black, (1, 1.5, 0.6), parent=body)
    sph('torso', (0, 0, 1.12 * s), 0.3, top, (1.0, 0.75, 1.25), parent=body)
    if L.get('apron'): box('apron', (0, -0.21, 1.0 * s), (0.36, 0.03, 0.5), tm('apronc', (0.9, 0.35, 0.3)), parent=body)
    if L.get('tie'): box('tie', (0, -0.23, 1.2 * s), (0.07, 0.02, 0.36), tm('tiec', (0.75, 0.1, 0.12)), parent=body)
    for ax in (-1, 1):
        if pose == 'phone' and ax == 1:
            cyl('arm', (ax * 0.28, -0.18, 1.2 * s), 0.07, 0.55, top, (math.radians(70), 0, 0), parent=body)
            box('phone', (0.22, -0.48, 1.42 * s), (0.16, 0.02, 0.3), toon_mat('phoneglow', (0.7, 0.85, 1.0), emit=3.0), parent=body)
        else:
            sw = math.radians(35 * ax) if pose == 'run' else 0
            cyl('arm', (ax * 0.34, 0, 1.05 * s), 0.07, 0.6, top, (sw, math.radians(-ax * 8), 0), parent=body)
    head = empty(f'{who}_head', (0, 0, 1.62 * s)); head.parent = body
    if pose == 'look_back': head.rotation_euler = (0, 0, math.radians(150))
    sph('head', (0, 0, 0), 0.32, skin, parent=head)
    es = {'neutral': 1.0, 'scared': 1.12, 'shocked': 1.3}.get(face, 1.0); ps = {'neutral': 1.0, 'scared': 0.6, 'shocked': 0.5}.get(face, 1.0)
    for ex in (-0.12, 0.12):
        sph('eye', (ex * 1.05, -0.25, 0.02), 0.11 * es, white, (1, 0.55, 1.2), parent=head)
        sph('pupil', (ex * 0.95, -0.31, 0.01), 0.05 * ps, black, (1, 0.45, 1), parent=head)
    ms = {'neutral': (1.3, 0.4, 0.5), 'scared': (1.0, 0.4, 1.0), 'shocked': (1.1, 0.4, 1.5)}.get(face)
    sph('mouth', (0, -0.29, -0.16), 0.04, black, ms, parent=head)
    if L['hat'] == 'beanie':
        sph('cap', (0, 0.02, 0.17), 0.33, hatc, (1, 1, 0.72), parent=head); cyl('brim', (0, 0.02, 0.13), 0.335, 0.07, hatc, parent=head)
        sph('pom', (0, 0.02, 0.42), 0.07, hatc, parent=head)
    elif L['hat'] == 'bun':
        sph('hair', (0, 0.05, 0.1), 0.33, hatc, (1, 1, 0.8), parent=head); sph('bun', (0, 0.18, 0.36), 0.12, hatc, parent=head)
    else:
        sph('hair', (0, 0.04, 0.12), 0.33, hatc, (1, 1, 0.65), parent=head)
    return root
def make_cart(loc, yaw=0.0, dark=False, spin=False):
    f = 0.45 if dark else 1.0; m = toon_mat('cartm', (0.75 * f, 0.78 * f, 0.82 * f)); blk = toon_mat('eyeb', (0.02, 0.02, 0.03))
    root = empty('CART', loc, yaw)
    box('basket', (0, 0, 0.75), (0.6, 0.95, 0.5), m, parent=root); box('handle', (0, 0.55, 1.05), (0.6, 0.04, 0.04), m, parent=root)
    wheels = []
    for wx in (-0.25, 0.25):
        for wy in (-0.38, 0.38):
            wheels.append(cyl('wheel', (wx, wy, 0.08), 0.08, 0.05, blk, (0, math.radians(90), 0), parent=root))
    return root, wheels
