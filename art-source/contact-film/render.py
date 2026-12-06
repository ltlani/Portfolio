"""Render the site’s silent Kestrel studio film from its engineering assembly.

Blender 5.3 CLI: blender -b --factory-startup -P render.py -- FRAME_DIR [portrait|panorama] [preview]
"""
from pathlib import Path
import math
import sys
import bpy
from mathutils import Vector, Matrix

HERE = Path(__file__).resolve().parent
args = sys.argv[sys.argv.index("--") + 1:]
destination = Path(args[0]).resolve()
destination.mkdir(parents=True, exist_ok=True)
preview = "preview" in args[1:]
portrait = "portrait" in args[1:]
panorama = "panorama" in args[1:]
model = HERE.parent / "workbench" / "kestrel-ember.blend"
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
with bpy.data.libraries.load(str(model), link=False) as (available, take):
    take.collections = ["Ember head"]

assembly = take.collections[0]
sc.collection.children.link(assembly)
bpy.context.view_layer.update()
original_parts = list(assembly.all_objects)
front_cassette = set(bpy.data.collections["Face module electronics"].all_objects)
print_parts = set(bpy.data.collections["Printed parts"].all_objects)
pivot = Vector((0, 0, .079))

def aim(obj, where):
    obj.rotation_euler = (Vector(where) - obj.location).to_track_quat("-Z", "Y").to_euler()

def stage(name, objects, where, lean):
    root = bpy.data.objects.new(name, None)
    sc.collection.objects.link(root)
    root.location = where
    root.rotation_euler.y = math.radians(lean)
    for original in objects:
        obj = original.copy()
        obj.name = name + " / " + original.name
        sc.collection.objects.link(obj)
        obj.parent = root
        obj.matrix_parent_inverse = Matrix.Identity(4)
        obj.matrix_basis = Matrix.Translation(-pivot) @ original.matrix_world
        obj.hide_render = False
    return root

shell = stage("Front assembly", original_parts, (-.135, .010, .075), -10)
inside = stage("Service-side cassette",
               (p for p in original_parts if (p in front_cassette or p in print_parts) and not p.name.startswith("E01")),
               (.136, .022, .080), 12)
sc.collection.children.unlink(assembly)
# The three cameras have independently framed subjects. The film stays behind the live heading.
if portrait:
    resolution, lens, floor_height = (720, 960), 60, -.055
    front_pose = ((-.043, .010, -.030), .48)
    service_pose = ((.039, .022, .185), .58)
elif panorama:
    resolution, lens, floor_height = (2160, 640), 58, .066
    front_pose = ((-.120, .010, .082), .37)
    service_pose = ((.128, .022, .074), .43)
else:
    resolution, lens, floor_height = (1440, 810), 62, .050
    front_pose = ((-.095, .010, .077), .50)
    service_pose = ((.104, .022, .073), .55)

def place(root, pose):
    position, scale = pose
    movement = Vector(position) - root.location
    root.location = position
    root.scale = (scale,) * 3
    return movement

shell_shift = place(shell, front_pose)
cassette_shift = place(inside, service_pose)

def material(name, color, roughness):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bs = mat.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*color, 1)
    bs.inputs["Roughness"].default_value = roughness
    return mat

# A continuous curved sweep avoids a hard horizon behind the contact links.
profile = [(-1.0, -.016), (.05, -.016)]
for i in range(1, 33):
    a = math.pi * .5 * i / 32
    profile.append((.05 + .19 * math.sin(a), -.016 + .19 * (1 - math.cos(a))))
profile.append((.24, .8))
vertices = [(x, y, z) for y, z in profile for x in (-1.0, 1.0)]
faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
mesh = bpy.data.meshes.new("Seamless stage")
mesh.from_pydata(vertices, [], faces)
mesh.update()
for poly in mesh.polygons:
    poly.use_smooth = True
floor = bpy.data.objects.new("Midnight cyclorama", mesh)
sc.collection.objects.link(floor)
stage_finish = material("Blue-black matte stage", (.003, .008, .018), .86)
stage_finish.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = .035
floor.data.materials.append(stage_finish)
floor.location.z = floor_height
world = bpy.data.worlds.new("Midnight ambient")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (.048, .095, .18, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = .24
sc.world = world

def light(name, pos, target, power, width, height, color):
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "RECTANGLE"
    data.size, data.size_y = width, height
    data.energy, data.color = power, color
    obj = bpy.data.objects.new(name, data)
    sc.collection.objects.link(obj)
    if name in {"Daylight strip", "Embossed edge strip"}:
        pos, target = Vector(pos) + shell_shift, Vector(target) + shell_shift
    elif name in {"Board softbox", "Copper edge strip"}:
        pos, target = Vector(pos) + cassette_shift, Vector(target) + cassette_shift
    obj.location = pos
    aim(obj, target)
    return obj

key = light("Daylight strip", (-.24, -.09, .25), (-.12, 0, .08), 2.9, .18, .085, (.58,.76,1))
light("Embossed edge strip", (-.24, .12, .17), (-.14, 0, .1), 5.4, .18, .032, (.33,.57,1))
light("Board softbox", (.25, -.09, .20), (.14, 0, .08), 3.9, .13, .060, (.67,.80,1))
light("Copper edge strip", (.22, .10, .12), (.14, 0, .085), 4.7, .12, .031, (1,.56,.27))
light("Overhead bounce", (.010,.12,.32), (0,.04,.05), 1.6, .35,.12, (.30,.48,1))
bpy.ops.object.camera_add()
cam = bpy.context.object
cam.name = "Studio motion-control camera"
cam.data.lens = lens
cam.data.clip_start = .005
cam.data.clip_end = 10
sc.camera = cam
# Rasterized physically based materials keep rendering and rebuild times practical.
sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 12
sc.render.resolution_x, sc.render.resolution_y = resolution
sc.render.resolution_percentage = 60 if preview else 100
sc.view_settings.view_transform = "AgX"
sc.view_settings.exposure = -.62
sc.render.film_transparent = False
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 94
sc.frame_start, sc.frame_end = 1, 288
sc.render.fps = 24
sc.render.use_persistent_data = True

def pose(scene):
    t = math.tau * (scene.frame_current - 1) / 288
    shell.rotation_euler.z = math.radians(25 + 9 * math.sin(t))
    shell.rotation_euler.x = math.radians(-1.5 + 2 * math.cos(t))
    inside.rotation_euler.z = math.radians(167 + 10 * math.sin(t + .65))
    inside.rotation_euler.x = math.radians(-3 + 2.5 * math.cos(t + .25))
    cam.location = (.005 * math.sin(t), -.592 + .007 * math.cos(t), .154 + .005 * math.sin(t))
    aim(cam, (0, 0, .080 + .0015 * math.cos(t)))
    key.location.x = -.24 + shell_shift.x + .018 * math.sin(t - .3)
    aim(key, Vector((-.12, 0, .08)) + shell_shift)

bpy.app.handlers.frame_change_pre.append(pose)
sc.frame_set(1)
if preview:
    for frame in (1, 73, 145, 217):
        sc.frame_set(frame)
        sc.render.filepath = str(destination / f"proof-{frame:04}.jpg")
        bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = str(destination / "frame-")
    bpy.ops.render.render(animation=True)
