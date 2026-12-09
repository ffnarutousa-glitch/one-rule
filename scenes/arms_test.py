# chars v7.8 living-arms test: RED stock+talk, VINCE talk, DORIS talk (mouth gain). f0..f3
# RED walks (gait phase), VINCE talks (mouth), DORIS blinks/turns head. One frame per arg.
import bpy, sys, os, math
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lib'))
from toon import toon_mat, outline
import chars as chm
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
out = argv[0] if argv else '/tmp/anim.png'; k = int((argv[1] if len(argv) > 1 else 'f0')[1:])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE_NEXT'
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.eevee.taa_render_samples = 16; sc.view_settings.view_transform = 'Standard'
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.05, 0.06, 0.1, 1)
bpy.ops.mesh.primitive_plane_add(size=30); bpy.context.object.data.materials.append(toon_mat('fl', (0.55, 0.6, 0.62)))
red = chm.make_char('hero', 'stock', 'neutral', loc=(-1.6, 0, 0), rot=-35)
vin = chm.make_char('stranger', 'stand', 'smug', loc=(0, 0, 0))
dor = chm.make_char('cashier', 'stand', 'calm', loc=(1.6, 0, 0))
# frame k: gait phase k/6, mouth pattern, DORIS blinks at k==2 (t picked to hit her blink), head turn sweep
t = [0.0, 0.35, 0.7, 1.05][k]
chm.animate(red, t, mouth=[0.0, 0.8, 0.3, 1.0][k], look=[25, 10, -5, -15][k], state='talk')
chm.animate(vin, t, mouth=[0.0, 0.4, 1.0, 0.7, 0.2, 0.9][k], look=[-30, -15, 0, 15, 30, 0][k], state='talk')
seed = sum(map(ord, dor.name)); per = 3.0 + (seed % 7) * 0.3; off = (seed % 13) * 0.23
tb = (per - off) % per + 0.075 if k == 2 else t + 0.5          # k==2 lands mid-blink
chm.animate(dor, t, mouth=[0.0, 0.4, 0.6, 0.3][k], look=[0, 10, 20, 25][k], state='talk')
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(25))); bpy.context.object.data.energy = 3
bpy.ops.object.light_add(type='AREA', location=(0, -4, 4)); l = bpy.context.object; l.data.energy = 600; l.data.size = 6; l.rotation_euler = (math.radians(45), 0, 0)
bpy.ops.object.camera_add(location=(0, -6.2, 1.4), rotation=(math.radians(85), 0, 0)); sc.camera = bpy.context.object; sc.camera.data.lens = 35
outline(sc, 2.0); sc.render.filepath = out; bpy.ops.render.render(write_still=True); print('WROTE', out)
