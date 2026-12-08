# Lineup test: blender -b -P scenes/chars_test.py -- out.png [dark]
import bpy, sys, os, math
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lib'))
from toon import toon_mat, outline
from chars import make_char, make_cart
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
out = argv[0] if argv else '/tmp/chars.png'; dark = len(argv) > 1 and argv[1] == 'dark'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE_NEXT'
sc.render.resolution_x, sc.render.resolution_y = int(os.environ.get('RX', 1920)), int(os.environ.get('RY', 1080))
sc.eevee.taa_render_samples = int(os.environ.get('SAMPLES', 16)); sc.view_settings.view_transform = 'Standard'
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.05, 0.06, 0.1, 1)
bpy.ops.mesh.primitive_plane_add(size=30); bpy.context.object.data.materials.append(toon_mat('fl', (0.55, 0.6, 0.62) if not dark else (0.1, 0.12, 0.22)))
cast = [('hero', 'stand', 'neutral'), ('hero', 'phone', 'scared'), ('cashier', 'stand', 'calm'), ('stranger', 'stand', 'smug'), ('kid', 'stand', 'scared'), ('hero', 'crouch', 'shocked'), ('hero', 'stand', 'happy')]
for i, (who, pose, face) in enumerate(cast):
    make_char(who, pose, face, loc=(-4.2 + i * 1.4, 0, 0), dark=dark)
make_cart(loc=(5.6, 0.2, 0), rot=30, dark=dark)
from chars import make_arm
make_arm(loc=(6.6, 0.8, 1.6), rot=-20, reach=1.4, dark=dark)
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(25))); bpy.context.object.data.energy = 3 if not dark else 0.6
bpy.ops.object.light_add(type='AREA', location=(0, -4, 4)); l = bpy.context.object; l.data.energy = 600 if not dark else 120; l.data.size = 6; l.rotation_euler = (math.radians(45), 0, 0)
bpy.ops.object.camera_add(location=(0.7, -9.5, 1.6), rotation=(math.radians(85), 0, 0)); sc.camera = bpy.context.object; sc.camera.data.lens = 32
outline(sc, 2.0); sc.render.filepath = out; bpy.ops.render.render(write_still=True); print('WROTE', out)
