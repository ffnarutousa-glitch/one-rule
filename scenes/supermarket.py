# Procedural 24h supermarket at 3 AM + red-cap hero. Usage: blender -b -P scenes/supermarket.py -- out.png [dark]
import bpy, sys, os, math, random
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lib'))
from toon import toon_mat, outline
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
out = argv[0] if argv else '/tmp/still.png'
mode = argv[1] if len(argv) > 1 else 'lit'
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE_NEXT'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.film_transparent = False
sc.view_settings.view_transform = 'Standard'
sc.eevee.taa_render_samples = 32
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.01, 0.012, 0.03, 1)
DK = 0.55

def box(name, loc, size, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    o.data.materials.append(mat); return o
def sph(name, loc, r, mat, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=32, ring_count=16)
    o = bpy.context.object; o.name = name; o.scale = scale; o.data.materials.append(mat)
    bpy.ops.object.shade_smooth(); return o
def cyl(name, loc, r, d, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=r, depth=d, rotation=rot, vertices=24)
    o = bpy.context.object; o.name = name; o.data.materials.append(mat); bpy.ops.object.shade_smooth(); return o

dark = mode == 'dark'
floor = toon_mat('floor', (0.55, 0.6, 0.62) if not dark else (0.1, 0.12, 0.22), shadow=0.45 if not dark else 0.25)
ceil = toon_mat('ceil', (0.35, 0.37, 0.4) if not dark else (0.04, 0.045, 0.08))
shelf = toon_mat('shelf', (0.75, 0.77, 0.8) if not dark else (0.16, 0.18, 0.3))
prod = [toon_mat(f'p{i}', c if not dark else tuple(x * 0.3 for x in c)) for i, c in enumerate([(0.9, 0.25, 0.2), (0.95, 0.75, 0.2), (0.2, 0.55, 0.9), (0.3, 0.8, 0.4), (0.95, 0.5, 0.75), (0.95, 0.95, 0.9), (0.55, 0.3, 0.8)])]
lamp_on = toon_mat('lamp', (1, 1, 0.95), emit=6.0)
lamp_off = toon_mat('lampoff', (0.25, 0.25, 0.3), emit=0.3)
fridge = toon_mat('fridge', (0.6, 0.95, 1.0), emit=2.5 if not dark else 1.2)
# room
L, W, H = 30, 7, 4
box('floor', (0, L / 2 - 4, -0.05), (W + 6, L, 0.1), floor)
box('ceil', (0, L / 2 - 4, H), (W + 6, L, 0.1), ceil)
# shelves: two aisles
for side in (-1, 1):
    x = side * 2.0
    for seg in range(9):
        y = seg * 2.6
        box(f'sh{side}{seg}', (x, y, 1.1), (0.9, 2.5, 2.2), shelf)
        for lvl in range(4):
            z = 0.25 + lvl * 0.52
            box(f'pl{side}{seg}{lvl}', (x - side * 0.47, y, z - 0.18), (0.05, 2.5, 0.04), shelf)
            n = 0; yy = y - 1.15
            while yy < y + 1.15:
                wdt = random.uniform(0.14, 0.3); h = random.uniform(0.18, 0.42)
                if random.random() > 0.1:
                    kind = random.random(); m = random.choice(prod); cz = z - 0.16
                    if kind < 0.4:
                        box('pr', (x - side * 0.3, yy + wdt / 2, cz + h / 2), (0.3, wdt * 0.9, h), m)
                    elif kind < 0.75:
                        r = min(wdt, 0.24) / 2; ch = 0.22
                        for q in range(2): cyl('can', (x - side * (0.18 + q * 0.2), yy + r, cz + ch / 2), r * 0.95, ch, m)
                        wdt = r * 2
                    else:
                        r = 0.07; cyl('btl', (x - side * 0.3, yy + r, cz + 0.17), r, 0.34, m); sph('cap', (x - side * 0.3, yy + r, cz + 0.36), 0.04, m); wdt = 0.16
                yy += wdt
# fridge wall at the end
box('fridge', (0, 23.5, 1.2), (W + 4, 0.3, 2.4), fridge)
# ceiling lamps (one off for the flicker rule)
for i in range(8):
    on = not (dark and i % 3 != 0) and not (i == 2)
    box(f'lamp{i}', (0, i * 3.0, H - 0.08), (0.5, 2.0, 0.06), lamp_on if on else lamp_off)
    if on:
        bpy.ops.object.light_add(type='AREA', location=(0, i * 3.0, H - 0.2)); l = bpy.context.object
        l.data.energy = 260 if not dark else 40; l.data.size = 2.0; l.data.color = (0.92, 0.97, 1.0) if not dark else (0.6, 0.7, 1.0)
        l.rotation_euler = (0, 0, 0)
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(30))); s = bpy.context.object
s.data.energy = 1.2 if not dark else 0.0
if dark:
    bpy.ops.object.light_add(type='POINT', location=(1.2, 3.0, 0.6)); p = bpy.context.object
    p.data.energy = 260; p.data.color = (1.0, 0.3, 0.55)
# hero: sitting on the floor, chocolate pile
D = 0.5 if dark else 1.0
skin = toon_mat('skin', tuple(c * D for c in (0.95, 0.8, 0.65))); hood = toon_mat('hood', tuple(c * D for c in (0.3, 0.55, 0.42))); cap = toon_mat('cap', tuple(c * D for c in (0.9, 0.12, 0.12)))
eyew = toon_mat('eyew', (1, 1, 1)); eyeb = toon_mat('eyeb', (0.02, 0.02, 0.03)); pants = toon_mat('pants', (0.2, 0.25, 0.4))
hx, hy = 0.0, 2.2
sph('body', (hx, hy, 0.48), 0.3, hood, (1.0, 0.75, 1.35))
sph('head', (hx, hy - 0.02, 1.15), 0.34, skin)
sph('cap', (hx, hy + 0.02, 1.33), 0.345, cap, (1, 1, 0.72))
cyl('capbrim', (hx, hy + 0.02, 1.3), 0.355, 0.07, cap)
for ex in (-0.12, 0.12):
    sph('eye', (hx + ex * 1.1, hy - 0.27, 1.12), 0.125, eyew, (1, 0.55, 1.2))
    sph('pupil', (hx + ex * 0.95, hy - 0.34, 1.1), 0.05, eyeb, (1, 0.45, 1))
sph('mouth', (hx, hy - 0.31, 0.96), 0.04, eyeb, (1.1, 0.4, 0.9))
for ax in (-1, 1):
    cyl('arm', (hx + ax * 0.3, hy - 0.12, 0.42), 0.075, 0.5, hood, (math.radians(55), 0, math.radians(ax * 20)))
    cyl('leg', (hx + ax * 0.15, hy - 0.3, 0.1), 0.085, 0.55, pants, (math.radians(90), 0, math.radians(-ax * 60)))
for k in range(9):
    box('choc', (hx + random.uniform(-0.6, 0.6), hy - 0.75 + random.uniform(-0.3, 0.2), 0.02), (0.28, 0.12, 0.03), random.choice(prod), (0, 0, random.uniform(0, 3)))
# camera
bpy.ops.object.camera_add(location=(0.3, -0.6, 0.85), rotation=(math.radians(87), math.radians(-5), math.radians(5)))
cam = bpy.context.object; cam.data.lens = 30; sc.camera = cam
outline(sc, 2.4)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print('WROTE', out)
