import bpy, math
def _fin(o, mat, smooth=False):
    o.data.materials.append(mat)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    return o
def box(name, loc, size, mat, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    if parent: o.parent = parent
    return _fin(o, mat)
def sph(name, loc, r, mat, scale=(1, 1, 1), parent=None, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.name = name; o.scale = scale
    if parent: o.parent = parent
    return _fin(o, mat, True)
def cyl(name, loc, r, d, mat, rot=(0, 0, 0), parent=None, verts=20):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=r, depth=d, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name
    if parent: o.parent = parent
    return _fin(o, mat, True)
def empty(name, loc, rot_z=0.0):
    bpy.ops.object.empty_add(location=loc, rotation=(0, 0, rot_z)); o = bpy.context.object; o.name = name; return o
