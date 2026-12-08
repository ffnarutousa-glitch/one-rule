# Face close-up test: blender -b -P scenes/face_test.py -- out.png [lit|dark]
import bpy, sys, os, math
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lib'))
from toon import toon_mat, outline
from chars import make_char
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
out = argv[0] if argv else '/tmp/face.png'; dark = len(argv) > 1 and argv[1] == 'dark'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE_NEXT'
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.eevee.taa_render_samples = 16; sc.view_settings.view_transform = 'Standard'
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.12, 0.14, 0.2, 1)
cast = [('cashier', 'stand', 'calm', True), ('cashier', 'stand', 'calm', 'hand'), ('hero', 'stand', 'scared', True), ('stranger', 'stand', 'smug', True), ('kid', 'stand', 'neutral', True)]
for i, (who, pose, face, gl) in enumerate(cast):
    make_char(who, pose, face, loc=(-2.4 + i * 1.2, 0, 0), dark=dark, glasses=gl)
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(55), 0, math.radians(20))); bpy.context.object.data.energy = 3 if not dark else 0.5
bpy.ops.object.light_add(type='AREA', location=(0, -3, 3)); l = bpy.context.object; l.data.energy = 400 if not dark else 80; l.data.size = 5; l.rotation_euler = (math.radians(45), 0, 0)
bpy.ops.object.camera_add(location=(0, -4.2, 1.35), rotation=(math.radians(88), 0, 0)); sc.camera = bpy.context.object; sc.camera.data.lens = 40
outline(sc, 2.0); sc.render.filepath = out; bpy.ops.render.render(write_still=True); print('WROTE', out)
