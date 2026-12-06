"""Build Ouadie's About illustration. See README.md for standalone rendering instructions."""

from pathlib import Path
import json
from bpy_extras.object_utils import world_to_camera_view
import bpy
import sys
import math
from mathutils import Vector

HERE = Path(__file__).resolve().parent
args = sys.argv[sys.argv.index("--") + 1 :]
out = Path(args[0])
out.mkdir(exist_ok=True, parents=True)
proof = "proof" in args
ground = "shadow" in args
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
TAU = math.tau


def rgb(code):
    c = bytes.fromhex(code)
    return tuple(((v / 255 + 0.055) / 1.055) ** 2.4 if v > 10 else v / 3294.6 for v in c)


def material(name, color, rough=0.48, metal=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*rgb(color), 1)
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = m.diffuse_color
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    return m


def empty(name, parent=None, location=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    sc.collection.objects.link(o)
    o.parent = parent
    o.location = location
    return o


def assign(o, name, mat, parent):
    o.name = name
    o.parent = parent
    o.data.materials.append(mat)
    return o


def rounded(name, at, size, mat, r=0.02, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at)
    o = bpy.context.object
    o.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if r:
        m = o.modifiers.new("Machined radius", "BEVEL")
        m.width = min(r, min(size) * 0.495)
        m.segments = 4
        o.modifiers.new("Face normals", "WEIGHTED_NORMAL")
    return assign(o, name, mat, parent)


def oval(name, at, size, mat, parent=None, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=18, radius=1, location=at)
    o = bpy.context.object
    o.scale = size
    o.rotation_euler = rotation
    for p in o.data.polygons:
        p.use_smooth = True
    return assign(o, name, mat, parent)


def surface(name, verts, faces, mat, parent, subdiv=0):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    o = bpy.data.objects.new(name, mesh)
    sc.collection.objects.link(o)
    for p in mesh.polygons:
        p.use_smooth = True
    if subdiv:
        m = o.modifiers.new("Sculpt smoothing", "SUBSURF")
        m.levels = subdiv
        m.render_levels = subdiv
    return assign(o, name, mat, parent)


def loft(name, rings, mat, parent=None, subdiv=1):
    """Horizontal ellipse sections specified as z, x radius, y radius, x shift, y shift."""
    n = 32
    verts = []
    for z, rx, ry, cx, cy in rings:
        verts.extend(
            (cx + rx * math.cos(TAU * i / n), cy + ry * math.sin(TAU * i / n), z) for i in range(n)
        )
    faces = [tuple(range(n - 1, -1, -1))]
    for j in range(len(rings) - 1):
        for i in range(n):
            faces.append(
                (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
            )
    faces.append(tuple((len(rings) - 1) * n + i for i in range(n)))
    return surface(name, verts, faces, mat, parent, subdiv)


def tube(name, points, radii, mat, parent=None, subdiv=1):
    """Continuous tapered sculpted limbs, fabric and shoe piping."""
    n = 12
    pts = [Vector(v) for v in points]
    verts = []
    for i, (p, r) in enumerate(zip(pts, radii)):
        tangent = (pts[min(len(pts) - 1, i + 1)] - pts[max(i - 1, 0)]).normalized()
        a = tangent.cross(Vector((1, 0, 0)))
        if a.length < 0.05:
            a = tangent.cross(Vector((0, 1, 0)))
        a.normalize()
        b = tangent.cross(a).normalized()
        ra, rb = r if isinstance(r, tuple) else (r, r)
        verts.extend(
            p + ra * a * math.cos(TAU * k / n) + rb * b * math.sin(TAU * k / n) for k in range(n)
        )
    faces = [tuple(range(n - 1, -1, -1))] + [
        (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
        for j in range(len(pts) - 1)
        for i in range(n)
    ]
    faces.append(tuple((len(pts) - 1) * n + i for i in range(n)))
    return surface(name, verts, faces, mat, parent, subdiv)


def stroke(name, points, r, mat, parent=None, closed=False):
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions = "3D"
    c.bevel_depth = r
    c.bevel_resolution = 3
    c.resolution_u = 12
    s = c.splines.new("BEZIER")
    s.bezier_points.add(len(points) - 1)
    for p, co in zip(s.bezier_points, points):
        p.co = co
        p.handle_left_type = "AUTO"
        p.handle_right_type = "AUTO"
    s.use_cyclic_u = closed
    c.use_fill_caps = True
    o = bpy.data.objects.new(name, c)
    sc.collection.objects.link(o)
    return assign(o, name, mat, parent)


def rod(name, start, end, r, mat, parent=None):
    a, b = Vector(start), Vector(end)
    v = b - a
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=24, radius=r, depth=v.length, location=(a + b) * 0.5
    )
    o = bpy.context.object
    o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    for poly in o.data.polygons:
        poly.use_smooth = len(poly.vertices) == 4
    return assign(o, name, mat, parent)


oak = material("Oiled oak", "AC8059", 0.40)
nt = oak.node_tree
co = nt.nodes.new("ShaderNodeTexCoord")
mapping = nt.nodes.new("ShaderNodeMapping")
mapping.inputs["Scale"].default_value = (1, 3, 1)
nt.links.new(co.outputs["Generated"], mapping.inputs[0])
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = bpy.data.images.load(str(HERE.parent / "workbench" / "materials" / "oak.jpg"))
nt.links.new(mapping.outputs[0], tex.inputs[0])
nt.links.new(tex.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
steel = material("Blue charcoal powder coat", "293C47", 0.39, 0.35)
aluminium = material("Cast aluminium", "9CA9AD", 0.31, 0.65)
navy = material("Heavy indigo cotton", "334F73", 0.80)
stitch = material("Indigo seam", "526D8A", 0.82)
rib = material("Indigo cuffs", "293E58", 0.81)
cream = material("Ecru cotton", "E5DDCB", 0.79)
pants = material("Washed olive trousers", "747C68", 0.79)
pantseam = material("Olive seam", "636E60", 0.81)
skin = material("Warm umber clay", "B37A57", 0.52)
skin_detail = material("Lips and ears", "915A43", 0.62)
hair = material("Soft dark curls", "2D2423", 0.65)
lock = material("Hair highlights", "382C29", 0.67)
black = material("Eye and spectacle acetate", "202529", 0.32)
sand = material("Canvas sneakers", "E4D9BB", 0.67)
sole = material("Crepe soles", "BAAA8B", 0.75)
ochre = material("Leather cushion", "B87044", 0.55)
orange = material("Terracotta detail", "BF633F", 0.55)
muted = material("Slate desk accessories", "758B91", 0.62)
paper = material("Uncoated paper", "E7E1D2", 0.7)
coffee = material("Coffee", "482B21", 0.2)
monitor = material("Display enclosure", "39464C", 0.37, 0.35)
key = material("PBT ivory", "D2C7AE", 0.56)
forest = material("Notebook bookcloth", "406455", 0.72)
stripe = material("Gold hardware", "BD9A65", 0.34, 0.4)
# The desk shares its wood veneer and welded metal construction with the main workbench.
rounded("Rounded oak desktop", (0.16, 0.18, 1.30), (2.50, 1.30, 0.104), oak, 0.035)
for x in (-0.97, 1.29):
    for y in (-0.33, 0.68):
        rounded("Welded steel desk leg", (x, y, 0.625), (0.066, 0.066, 1.25), steel, 0.012)
        rounded("Levelling foot", (x, y, 0.040), (0.079, 0.079, 0.053), black, 0.016)
    rounded("Upper end rail", (x, 0.175, 1.236), (0.066, 1.08, 0.059), steel, 0.01)
rounded("Rear stretcher", (0.16, 0.68, 1.236), (2.31, 0.055, 0.059), steel, 0.009)

# Swivelling task chair. Five separate castors let the floor shadow sit naturally.
chair = empty("Chair", location=(-0.29, -1.02, 0))
for i in range(5):
    q = i * TAU / 5 + 0.3
    x, y = 0.47 * math.cos(q), 0.47 * math.sin(q)
    tube(
        "Cast spoke",
        [(0, 0, 0.26), (0.10 * x, 0.10 * y, 0.26), (0.73 * x, 0.73 * y, 0.15), (x, y, 0.12)],
        [0.071, 0.074, 0.044, 0.035],
        steel,
        chair,
    )
    oval("Twin castor", (x, y, 0.078), (0.073, 0.055, 0.071), black, chair)
rod("Gas lift", (0, 0, 0.15), (0, 0, 0.72), 0.046, aluminium, chair)
rod("Lift cover", (0, 0, 0.18), (0, 0, 0.48), 0.066, steel, chair)
rounded("Seat pan", (0, -0.015, 0.731), (0.62, 0.60, 0.09), steel, 0.04, chair)
rounded("Saddle seat", (0, -0.013, 0.804), (0.70, 0.65, 0.13), ochre, 0.066, chair)
stroke(
    "Chair steel return",
    [(0, -0.116, 0.72), (0, -0.36, 0.74), (0, -0.44, 0.95), (0, -0.45, 1.22)],
    0.031,
    aluminium,
    chair,
)
back = rounded("Small lumbar cushion", (0, -0.438, 1.19), (0.634, 0.111, 0.44), ochre, 0.052, chair)
back.rotation_euler.x = -0.13
for x in (-0.24, 0.24):
    oval("Upholstery fastener", (x, -0.503, 1.19), (0.011, 0.005, 0.011), stripe, chair)

# The character faces the monitor. Anatomy and garments have independent volumes.
human = empty("Programmer", location=(-0.29, -1.02, 0))
oval("Seated trouser waist", (0, -0.015, 0.96), (0.249, 0.172, 0.12), pants, human)
for s in (-1, 1):
    x = 0.167 * s
    tube(
        "Tapered trouser leg",
        [
            (x, -0.095, 0.917),
            (x, -0.08, 0.95),
            (x + 0.012 * s, 0.18, 0.931),
            (x + 0.03 * s, 0.49, 0.872),
            (x + 0.031 * s, 0.56, 0.839),
            (x + 0.026 * s, 0.50, 0.70),
            (x + 0.018 * s, 0.44, 0.47),
            (x + 0.026 * s, 0.43, 0.237),
            (x + 0.023 * s, 0.44, 0.204),
        ],
        [0.102, 0.168, 0.143, 0.122, 0.115, 0.120, 0.102, 0.082, 0.08],
        pants,
        human,
        2,
    )
    tube(
        "Trouser hem",
        [(x + 0.023 * s, 0.44, 0.206), (x + 0.023 * s, 0.44, 0.218), (x + 0.023 * s, 0.442, 0.257)],
        [0.083, 0.088, 0.085],
        pantseam,
        human,
    )
    stroke(
        "Trouser outside seam",
        [
            (x + 0.132 * s, 0.07, 0.984),
            (x + 0.13 * s, 0.37, 0.935),
            (x + 0.13 * s, 0.535, 0.81),
            (x + 0.105 * s, 0.50, 0.59),
            (x + 0.11 * s, 0.44, 0.27),
        ],
        0.003,
        pantseam,
        human,
    )
    foot = empty("Low canvas sneaker", human, (x + 0.025 * s, 0.475, 0.05))
    foot.rotation_euler.z = -s * 0.10
    rounded("Crepe sole", (0, 0.064, -0.015), (0.192, 0.404, 0.06), sole, 0.027, foot)
    rounded("Ivory foxing band", (0, 0.066, 0.005), (0.197, 0.402, 0.051), paper, 0.024, foot)
    oval("Canvas upper", (0, 0.047, 0.070), (0.096, 0.191, 0.080), sand, foot)
    oval("Vulcanized toe cap", (0, 0.188, 0.052), (0.092, 0.077, 0.046), paper, foot)
    oval("Ankle collar", (0, -0.027, 0.093), (0.089, 0.078, 0.073), sand, foot)
    for j in range(3):
        q = 0.043 + j * 0.033
        stroke(
            "Cotton lace",
            [
                (-0.062, q, 0.116 - j * 0.005),
                (0, q + 0.013, 0.139 - j * 0.006),
                (0.064, q + 0.010, 0.117 - j * 0.005),
            ],
            0.0045,
            paper,
            foot,
        )

body = empty("Breathing upper body", human)
loft(
    "Indigo overshirt",
    [
        (0.948, 0.18, 0.118, 0, -0.045),
        (0.957, 0.24, 0.14, 0, -0.044),
        (1.002, 0.269, 0.157, 0, -0.045),
        (1.095, 0.258, 0.151, 0, -0.03),
        (1.25, 0.236, 0.153, 0, 0),
        (1.48, 0.268, 0.156, 0, 0.037),
        (1.59, 0.316, 0.145, 0, 0.063),
        (1.645, 0.312, 0.126, 0, 0.066),
        (1.682, 0.239, 0.116, 0, 0.07),
        (1.696, 0.125, 0.11, 0, 0.081),
    ],
    navy,
    body,
    2,
)
loft(
    "T-shirt collar",
    [
        (1.668, 0.144, 0.105, 0, 0.081),
        (1.688, 0.143, 0.114, 0, 0.091),
        (1.719, 0.119, 0.101, 0, 0.09),
    ],
    cream,
    body,
    1,
)
loft(
    "Neck",
    [
        (1.645, 0.087, 0.08, 0, 0.087),
        (1.70, 0.094, 0.088, 0, 0.098),
        (1.84, 0.086, 0.092, 0, 0.122),
        (1.88, 0.085, 0.088, 0, 0.125),
    ],
    skin,
    body,
)
for s in (-1, 1):
    collar = surface(
        "Folded shirt collar",
        [
            (s * 0.119, 0.074, 1.708),
            (s * 0.200, 0.12, 1.674),
            (s * 0.17, 0.211, 1.585),
            (s * 0.027, 0.213, 1.656),
        ],
        [(0, 1, 2, 3)],
        stitch,
        body,
    )
    m = collar.modifiers.new("Collar thickness", "SOLIDIFY")
    m.thickness = 0.008
stroke(
    "Overshirt placket",
    [(0.005, 0.143, 0.972), (0.008, 0.139, 1.12), (0.01, 0.161, 1.34), (0.012, 0.205, 1.61)],
    0.008,
    rib,
    body,
)
for i in range(4):
    z = 1.02 + i * 0.145
    oval("Shirt button", (0.015, 0.149 + i * 0.017, z), (0.011, 0.007, 0.011), stripe, body)
stroke(
    "Back yoke",
    [
        (0.282, 0.001, 1.59),
        (0.19, -0.071, 1.57),
        (0, -0.102, 1.564),
        (-0.19, -0.071, 1.57),
        (-0.282, 0.001, 1.59),
    ],
    0.004,
    stitch,
    body,
)

head = empty("Head and glasses", body, (0, 0.116, 1.985))
loft(
    "Sculpted face",
    [
        (-0.229, 0.080, 0.095, 0, 0.045),
        (-0.224, 0.111, 0.132, 0, 0.044),
        (-0.185, 0.155, 0.171, 0, 0.026),
        (-0.102, 0.202, 0.193, 0, 0.016),
        (0.008, 0.218, 0.204, 0, 0.002),
        (0.128, 0.218, 0.202, 0, -0.01),
        (0.217, 0.193, 0.18, 0, -0.02),
        (0.274, 0.133, 0.125, 0, -0.025),
        (0.30, 0.055, 0.049, 0, -0.021),
    ],
    skin,
    head,
    2,
)
for s in (-1, 1):
    oval(
        "Ear",
        (s * 0.212, -0.01, -0.002),
        (0.045, 0.054, 0.072),
        skin,
        head,
        rotation=(0.15, 0.07 * s, 0.02),
    )
    stroke(
        "Ear fold",
        [
            (s * 0.249, -0.024, -0.017),
            (s * 0.254, -0.023, 0.025),
            (s * 0.249, 0.006, 0.034),
            (s * 0.248, 0.014, 0.006),
            (s * 0.251, -0.002, -0.006),
        ],
        0.0065,
        skin_detail,
        head,
    )
    oval("Eye", (s * 0.087, 0.185, 0.026), (0.018, 0.012, 0.017), black, head)
    stroke(
        "Eyebrow",
        [(s * 0.045, 0.193, 0.083), (s * 0.089, 0.188, 0.093), (s * 0.132, 0.165, 0.078)],
        0.010,
        hair,
        head,
    )
oval("Nose bridge", (0, 0.198, 0.013), (0.037, 0.045, 0.072), skin, head, rotation=(0.19, 0, 0))
oval("Nose tip", (0, 0.226, -0.025), (0.045, 0.052, 0.037), skin, head)
stroke(
    "Mouth",
    [
        (-0.052, 0.194, -0.110),
        (-0.019, 0.203, -0.114),
        (0.028, 0.202, -0.113),
        (0.064, 0.184, -0.102),
    ],
    0.005,
    skin_detail,
    head,
)
# Wrap the hair over the actual varying head sections rather than a sphere.
profile = [
    (-0.20, 0.17, 0.176, 0.025),
    (-0.10, 0.202, 0.193, 0.016),
    (0, 0.218, 0.204, 0.002),
    (0.125, 0.218, 0.203, -0.01),
    (0.217, 0.193, 0.18, -0.02),
    (0.274, 0.133, 0.125, -0.025),
    (0.30, 0.055, 0.049, -0.021),
    (0.343, 0, 0, -0.022),
]


def hair_point(a, u):
    front = (math.sin(a) + 1) / 2
    bottom = -0.135 + 0.274 * front**1.8 + 0.010 * math.sin(3 * a + 0.8)
    z = bottom + (0.343 - bottom) * math.sin(u * math.pi / 2)
    lo, hi = next(
        ((lo, hi) for lo, hi in zip(profile, profile[1:]) if lo[0] <= z <= hi[0]),
        (profile[-2], profile[-1]),
    )
    f = (z - lo[0]) / (hi[0] - lo[0])
    rx, ry, cy = [lo[k] + (hi[k] - lo[k]) * f for k in (1, 2, 3)]
    shell = (0.018 + 0.016 * math.sin(math.pi * u)) * (1 - u**6)
    return ((rx + shell) * math.cos(a), cy + (ry + shell) * math.sin(a), z)


n = 64
v = [hair_point(TAU * i / n, j / 16) for j in range(17) for i in range(n)]
faces = [
    (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
    for j in range(16)
    for i in range(n)
]
surface("Swept haircut", v, faces, hair, head, 1)
for i in range(19):
    a = TAU * i / 19
    pts = [
        hair_point(a + 0.45 * u + 0.27 * math.sin(math.pi * u), u)
        for u in (0.04, 0.19, 0.36, 0.53, 0.68, 0.78)
    ]
    tube("Sculpted hair strand", pts, [0.002, 0.007, 0.010, 0.009, 0.006, 0.002], lock, head)
# Individual locks overlap, producing a readable front and side profile.
for i in range(9):
    u = i / 8
    x = -0.169 + u * 0.323
    y = 0.108 + 0.052 * math.sin(u * math.pi)
    z = 0.164 + 0.018 * math.sin(u * math.pi)
    tube(
        "Side swept lock",
        [
            (x - 0.068, y - 0.15, z + 0.086),
            (x - 0.03, y - 0.08, z + 0.124),
            (x + 0.018, y + 0.012, z + 0.090),
            (x + 0.032, y + 0.034, z + 0.040),
            (x + 0.024, y + 0.032, z + 0.01),
        ],
        [0.011, 0.043, 0.039, 0.020, 0.004],
        lock if i % 3 == 0 else hair,
        head,
        2,
    )
for s in (-1, 1):
    tube(
        "Sideburn",
        [
            (s * 0.212, 0.057, 0.125),
            (s * 0.216, 0.057, 0.077),
            (s * 0.216, 0.046, 0.033),
            (s * 0.212, 0.031, 0.011),
        ],
        [0.022, 0.025, 0.02, 0.005],
        hair,
        head,
        2,
    )
    # Light acetate spectacles with a separate side arm and hinge.
    line = [
        (0.027, 0.039),
        (0.04, 0.065),
        (0.081, 0.073),
        (0.141, 0.059),
        (0.154, 0.041),
        (0.148, 0.002),
        (0.127, -0.019),
        (0.086, -0.026),
        (0.052, -0.014),
    ]
    stroke(
        "Acetate frame",
        [(s * x, 0.218 - 0.22 * (x - 0.06), z) for x, z in line],
        0.0075,
        black,
        head,
        True,
    )
    stroke(
        "Temple arm",
        [
            (s * 0.15, 0.195, 0.037),
            (s * 0.193, 0.135, 0.043),
            (s * 0.228, 0.013, 0.045),
            (s * 0.231, -0.038, 0.017),
        ],
        0.0067,
        black,
        head,
    )
stroke(
    "Glasses bridge",
    [(-0.027, 0.226, 0.041), (0, 0.236, 0.052), (0.027, 0.226, 0.041)],
    0.0065,
    black,
    head,
)

# Bent upper arms sit inside the rolled sleeves. Lower arms, palms and each finger have their own rig.
wrists = []
digits = []
for s in (-1, 1):
    tube(
        "Chore jacket sleeve",
        [
            (s * 0.234, 0.06, 1.614),
            (s * 0.294, 0.057, 1.607),
            (s * 0.338, 0.063, 1.53),
            (s * 0.361, 0.09, 1.427),
            (s * 0.373, 0.136, 1.370),
            (s * 0.362, 0.20, 1.355),
            (s * 0.349, 0.255, 1.359),
        ],
        [0.079, 0.112, 0.103, 0.096, 0.09, 0.078, 0.073],
        navy,
        body,
        2,
    )
    tube(
        "Turned sleeve",
        [
            (s * 0.364, 0.174, 1.359),
            (s * 0.36, 0.184, 1.356),
            (s * 0.345, 0.246, 1.361),
            (s * 0.342, 0.254, 1.362),
        ],
        [0.079, 0.082, 0.077, 0.071],
        stitch,
        body,
        2,
    )
    w = empty("Forearm and hand", human, (s * 0.353, 0.205, 1.36))
    wrists.append((s, w))
    tube(
        "Bare forearm",
        [
            (0, 0, 0),
            (-s * 0.010, 0.031, 0.004),
            (-s * 0.038, 0.13, 0.033),
            (-s * 0.072, 0.245, 0.052),
            (-s * 0.088, 0.334, 0.059),
            (-s * 0.091, 0.372, 0.059),
        ],
        [0.053, 0.063, 0.071, 0.056, 0.043, 0.039],
        skin,
        w,
        2,
    )
    oval(
        "Palm",
        (-s * 0.09, 0.406, 0.054),
        (0.070, 0.089, 0.036),
        skin,
        w,
        rotation=(-0.041, s * 0.07, 0),
    )
    ks = [
        (-0.053, 0.454, 0.053, 0.092),
        (-0.019, 0.474, 0.055, 0.107),
        (0.014, 0.473, 0.052, 0.101),
        (0.048, 0.454, 0.049, 0.081),
    ]
    for j, (offset, y, z, length) in enumerate(ks):
        f = empty("Finger metacarpal", w, (-s * 0.09 + s * offset, y, z))
        digits.append((s, j, f))
        tube(
            "Typing finger",
            [
                (0, -0.015, 0.001),
                (0, 0.006, 0.003),
                (s * 0.002, length * 0.43, 0.011),
                (s * 0.004, length * 0.66, 0.005),
                (s * 0.003, length * 0.87, -0.014),
                (s * 0.002, length, -0.024),
            ],
            [0.016, 0.019, 0.016, 0.014, 0.011, 0.008],
            skin,
            f,
            2,
        )
    tube(
        "Opposable thumb",
        [
            (-s * 0.135, 0.397, 0.05),
            (-s * 0.155, 0.432, 0.048),
            (-s * 0.157, 0.459, 0.036),
            (-s * 0.15, 0.49, 0.028),
        ],
        [0.024, 0.025, 0.02, 0.012],
        skin,
        w,
        2,
    )

# A tilted professional monitor, its stand, a real depth keyboard and a cup.
screenrig = empty("Monitor housing and display", location=(0.23, 0.54, 1.99))
screenrig.rotation_euler.z = math.radians(20)
rounded("Monitor rear shell", (0, 0.034, 0), (1.60, 0.085, 0.99), monitor, 0.035, screenrig)
rounded("Thin front bezel", (0, -0.017, 0.002), (1.574, 0.045, 0.963), black, 0.020, screenrig)
rod("Neck chromed sleeve", (0.23, 0.625, 1.387), (0.23, 0.625, 1.70), 0.046, aluminium)
rounded("Monitor foot", (0.23, 0.56, 1.372), (0.59, 0.32, 0.035), aluminium, 0.016)


# Actual animated raster artwork appears on the 3D display.
def display():
    mat = bpy.data.materials.new("Animated editor")
    mat.use_nodes = True
    nt = mat.node_tree
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(out / "display" / "code-0001.png"))
    tex.image.source = "SEQUENCE"
    tex.image_user.frame_duration = 114
    tex.image_user.frame_start = 1
    tex.image_user.use_auto_refresh = True
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 0.97
    nt.links.new(tex.outputs["Color"], em.inputs[0])
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs[0])
    x = 0.765
    z = 0.451
    y = -0.043
    mesh = bpy.data.meshes.new("Display canvas")
    mesh.from_pydata([(-x, y, -z), (x, y, -z), (x, y, z), (-x, y, z)], [], [(0, 1, 2, 3)])
    mesh.update()
    uv = mesh.uv_layers.new()
    for loop, co in zip(uv.data, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        loop.uv = co
    o = bpy.data.objects.new("Display canvas", mesh)
    sc.collection.objects.link(o)
    assign(o, "Running editor", mat, screenrig)


display()
stroke(
    "Screen cable",
    [
        (0.25, 0.618, 1.845),
        (0.31, 0.673, 1.56),
        (0.51, 0.68, 1.367),
        (0.53, 0.8, 1.315),
        (0.48, 0.813, 1.09),
    ],
    0.009,
    black,
)
kb = empty("Keyboard", location=(-0.29, -0.19, 1.368))
rounded("Anodized keyboard", (0, 0, 0), (1.05, 0.338, 0.046), steel, 0.021, kb)
key_objects = []
for row in range(5):
    units = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.3] if row < 4 else [1.2, 1.2, 1, 5, 1.1, 1.1, 1.4]
    uw = 0.997 / sum(units)
    x = -0.498
    for col, u in enumerate(units):
        w = u * uw
        cap = rounded(
            "Dished keycap",
            (x + w / 2, 0.132 - row * 0.066, 0.034),
            (w - 0.009, 0.057, 0.032),
            orange
            if row == 0 and col == 0
            else muted
            if (col == len(units) - 1 or row == 4 and col != 3)
            else key,
            0.008,
            kb,
        )
        if row in (2, 3) and col in (3, 4, 7, 8):
            key_objects.append((row, col, cap))
        x += w
wire = stroke(
    "Coiled keyboard lead",
    [
        (-0.71, -0.014, 1.385),
        (-0.78, 0.004, 1.372),
        (-0.81, 0.16, 1.368),
        (-0.96, 0.28, 1.37),
        (-1.07, 0.27, 1.36),
        (-1.115, 0.27, 1.23),
    ],
    0.008,
    black,
)
# Curled handle and coffee surface sit inside the open-lipped stoneware cup.
mug = empty("Stoneware cup", location=(1.03, 0.22, 1.347))
loft(
    "Cup",
    [
        (0, 0.073, 0.073, 0, 0),
        (0.01, 0.084, 0.084, 0, 0),
        (0.13, 0.105, 0.105, 0, 0),
        (0.172, 0.105, 0.105, 0, 0),
        (0.18, 0.099, 0.099, 0, 0),
        (0.177, 0.090, 0.090, 0, 0),
        (0.155, 0.089, 0.089, 0, 0),
    ],
    cream,
    mug,
    1,
)
oval("Coffee surface", (0, 0, 0.159), (0.090, 0.090, 0.004), coffee, mug)
stroke(
    "Cup handle",
    [
        (0.087, 0, 0.146),
        (0.143, 0, 0.149),
        (0.173, 0, 0.120),
        (0.172, 0, 0.076),
        (0.138, 0, 0.052),
        (0.087, 0, 0.062),
    ],
    0.015,
    cream,
    mug,
)
note = empty("Cloth notebook", location=(-0.816, 0.406, 1.367))
note.rotation_euler.z = -0.20
rounded("Notebook case", (0, 0, 0), (0.35, 0.443, 0.022), forest, 0.009, note)
rounded("Pages", (0.003, -0.001, 0.013), (0.335, 0.429, 0.016), paper, 0.006, note)
rounded("Top cover", (0, 0, 0.024), (0.349, 0.440, 0.009), forest, 0.004, note)
rounded("Elastic", (0.108, 0, 0.030), (0.015, 0.439, 0.003), black, 0.001, note)
rod("Pencil cedar", (-0.98, 0.12, 1.362), (-0.61, 0.164, 1.362), 0.009, orange)
rod("Pencil ferrule", (-0.985, 0.119, 1.362), (-0.953, 0.123, 1.362), 0.010, aluminium)


def aim(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()


def lamp(name, at, target, power, size, color):
    m = bpy.data.lights.new(name, "AREA")
    m.energy = power
    m.shape = "DISK"
    m.size = size
    m.color = color
    o = bpy.data.objects.new(name, m)
    sc.collection.objects.link(o)
    o.location = at
    aim(o, target)


lamp("Large northwest window", (-3.5, -4.4, 6.6), (0, 0, 1), 700, 4.0, (1, 0.91, 0.79))
lamp("Cool side bounce", (4.0, -2.0, 4.35), (0, 0, 1), 525, 3.8, (0.78, 0.88, 1))
lamp("Warm rear softbox", (1.0, 3.0, 5.25), (0, 0, 1.48), 535, 3.0, (1, 0.82, 0.62))
world = bpy.data.worlds.new("Daylit studio")
world.use_nodes = True
sc.world = world
world.node_tree.nodes["Background"].inputs[0].default_value = (0.68, 0.78, 0.9, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.33
cd = bpy.data.cameras.new("Orthographic portrait")
cam = bpy.data.objects.new("Portrait camera", cd)
sc.collection.objects.link(cam)
sc.camera = cam
cam.location = (6.3, -4.4, 3.76)
aim(cam, (0.04, -0.20, 1.25))
cd.type = "ORTHO"
cd.ortho_scale = 4.43


def act(scene):
    t = (scene.frame_current - 1) / 114
    phase = TAU * t
    body.rotation_euler.x = 0.014 * math.sin(phase)
    body.location.z = 0.006 * math.cos(phase)
    head.rotation_euler = (
        0.027 + math.sin(phase + 0.3) * 0.035,
        -0.028 + 0.013 * math.sin(phase * 2),
        -0.50 + 0.052 * math.sin(phase - 0.4),
    )
    for s, w in wrists:
        a = phase * (5 if s == 1 else 4) + (1.16 if s == 1 else 0.27)
        w.rotation_euler.x = 0.010 + 0.045 * math.sin(a)
        w.rotation_euler.z = 0.024 * math.cos(phase * 2 + s)
        w.location.z = 1.36 + 0.008 * math.cos(a)
    for s, i, f in digits:
        f.rotation_euler.x = (
            -0.09 - 0.18 * (0.5 + 0.5 * math.sin(phase * (5 + i % 2) + (i * 0.95) + s * 1.1)) ** 2
        )
    for row, col, cap in key_objects:
        cap.location.z = 0.034 - 0.006 * (max(0, math.sin(phase * (5 + col % 2) + col * 0.95)) ** 5)


sc.frame_start = 1
sc.frame_end = 114
sc.render.fps = 24
bpy.app.handlers.frame_change_pre.append(act)
sc.frame_set(1)
sc.render.resolution_x = 960
sc.render.resolution_y = 760
sc.render.resolution_percentage = 80 if proof else 100
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.render.image_settings.color_depth = "8"
sc.render.film_transparent = True
sc.view_settings.view_transform = "AgX"
sc.view_settings.exposure = 0.10
if ground:
    # Project actual floor contacts into the frame for the encoder's short occlusion pass.
    bpy.context.view_layer.update()
    contacts = []
    kinds = {"Levelling foot": "desk", "Twin castor": "wheel", "Crepe sole": "shoe"}
    for obj in sc.objects:
        kind = kinds.get(obj.name.split(".")[0])
        if kind is None:
            continue
        point = obj.matrix_world.translation.copy()
        point.z = .005
        point = world_to_camera_view(sc, cam, point)
        contacts.append({"kind": kind, "x": point.x * sc.render.resolution_x,
                         "y": (1 - point.y) * sc.render.resolution_y})
    (out / "floor-contacts.json").write_text(json.dumps(contacts, indent=2))
    sc.render.engine = "CYCLES"
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "OPTIX"
        prefs.get_devices()
        for d in prefs.devices:
            d.use = d.type == "OPTIX"
        if any(d.use for d in prefs.devices):
            sc.cycles.device = "GPU"
    except (TypeError, RuntimeError):
        pass
    # The furniture and figure cast the ground contact but do not appear in the shadow plate.
    for o in sc.objects:
        if o.type in {"MESH", "CURVE", "FONT"}:
            o.visible_camera = False
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0.005))
    plane = bpy.context.object
    plane.is_shadow_catcher = True
    plane.data.materials.append(material("Shadow receiving paper", "EAF1F8", 0.85))
    sc.render.filepath = str(out / "shadow.png")
    bpy.ops.render.render(write_still=True)
else:
    sc.render.engine = "BLENDER_EEVEE"
    sc.eevee.taa_render_samples = 16
    sc.render.use_persistent_data = True
    if proof:
        for i in [1, 45, 79]:
            sc.frame_set(i)
            sc.render.filepath = str(out / f"proof-{i:04d}.png")
            bpy.ops.render.render(write_still=True)
    else:
        sc.render.filepath = str(out / "person-")
        bpy.ops.render.render(animation=True)
