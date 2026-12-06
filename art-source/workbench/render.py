"""Build the daylight engineering studio and print its normalized interaction anchors."""
import json
import math
import sys
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "renders"
OUT.mkdir(exist_ok=True)
DRAFT = "--draft" in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def material(name, color, rough=.44, metal=0, emission=0):
    rgb = bytes.fromhex(color)
    linear = tuple(((v / 255 + .055) / 1.055) ** 2.4 if v > 10 else v / 3294.6 for v in rgb)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*linear, 1)
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*linear, 1)
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Roughness"].default_value = rough
    if emission:
        bs.inputs["Emission Color"].default_value = (*linear, 1)
        bs.inputs["Emission Strength"].default_value = emission
    return m


def grain(name, color, amplitude, frequency):
    m = material(name, color, .76)
    nt = m.node_tree
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = frequency
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = .18
    bump.inputs["Distance"].default_value = amplitude
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], nt.nodes.get("Principled BSDF").inputs["Normal"])
    return m


def oak_material():
    m = material("European oak / natural wax", "AA7955", .45)
    nt = m.node_tree
    coord = nt.nodes.new("ShaderNodeTexCoord")
    axes = nt.nodes.new("ShaderNodeSeparateXYZ")
    mapping = nt.nodes.new("ShaderNodeCombineXYZ")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(HERE / "materials/oak.jpg"))
    nt.links.new(coord.outputs["Generated"], axes.inputs[0])
    nt.links.new(axes.outputs["Y"], mapping.inputs["X"])
    nt.links.new(axes.outputs["X"], mapping.inputs["Y"])
    nt.links.new(mapping.outputs[0], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], nt.nodes.get("Principled BSDF").inputs["Base Color"])
    return m


plaster = grain("Limestone plaster", "DCDAD0", .019, 75)
floor = grain("Linen floor covering", "A6ADB0", .018, 125)
graphite = material("Graphite powder coat", "293940", .39, .23)
gasket = material("Graphite rubber", "151E24", .65)
steel = material("Bead-blasted aluminium", "B4BCBB", .33, .77)
chrome = material("Fastener steel", "CAD7D9", .24, .81)
brass = material("Satin brass", "B78F53", .35, .68)
ivory = material("Satin bone", "E9E4D6", .39)
oak = oak_material()
endgrain = material("Cut plywood edge", "BC9D76", .54)
red = material("Oxide enamel", "BD523C", .32, .12)
blue = material("Ultramarine enamel", "344D74", .4, .18)
olive = material("Grey-green cabinet", "69796F", .46, .22)
teal = material("Power lamp", "7EDBD1", .35, 0, 1)
black = material("Monitor bezel", "1A2228", .48)
white = material("Lettering", "EDF0E8", .45)
line = material("Instruction ink", "435D65", .55)
plastic = material("Charcoal ABS", "38464A", .61)
key = material("PBT key / ivory", "E5E1CD", .56)
key2 = material("PBT key / grey", "A0A99D", .58)
leaf_dark = material("Leaf, underside", "3B604A", .51)
leaf_green = material("Leaf, sage", "819466", .41)


def apply_material(obj, mat):
    obj.data.materials.append(mat)
    return obj


def block(name, pos, size, mat, radius=.025):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if radius:
        bevel = obj.modifiers.new("Edge radius", "BEVEL")
        bevel.width = min(radius, min(size) * .46)
        bevel.segments = 3
        obj.modifiers.new("Corner normals", "WEIGHTED_NORMAL")
    return apply_material(obj, mat)


def ball(name, center, radii, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=14, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = radii
    for p in obj.data.polygons:
        p.use_smooth = True
    return apply_material(obj, mat)


def rod(name, start, end, radius, mat, base_radius=None, sides=32):
    a, b = Vector(start), Vector(end)
    bpy.ops.mesh.primitive_cone_add(vertices=sides, radius1=radius if base_radius is None else base_radius,
                                    radius2=radius, depth=(b-a).length, location=(a+b)/2)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = (b-a).to_track_quat("Z", "Y").to_euler()
    mod = obj.modifiers.new("Edge radius", "BEVEL")
    mod.width = min(.012, radius*.11)
    mod.segments = 2
    for p in obj.data.polygons:
        p.use_smooth = len(p.vertices) == 4 and sides > 8
    obj.modifiers.new("Corner normals", "WEIGHTED_NORMAL")
    return apply_material(obj, mat)


def cord(name, coords, radius, mat, smooth=True):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    if smooth:
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(len(coords)-1)
        for p, co in zip(spline.bezier_points, coords):
            p.co, p.handle_left_type, p.handle_right_type = co, "AUTO", "AUTO"
    else:
        spline = curve.splines.new("POLY")
        spline.points.add(len(coords)-1)
        for p, co in zip(spline.points, coords):
            p.co = (*co, 1)
    obj = bpy.data.objects.new(name,curve)
    scene.collection.objects.link(obj)
    return apply_material(obj,mat)


def text(value, pos, size, mat, tilt=math.pi/2, align="CENTER"):
    data = bpy.data.curves.new(value, "FONT")
    data.body, data.align_x, data.size = value, align, size
    data.space_character = 1.08
    obj = bpy.data.objects.new(value, data)
    scene.collection.objects.link(obj)
    obj.location, obj.rotation_euler.x = pos, tilt
    return apply_material(obj, mat)


def display(name, path, center, w, h, light=1, landscape=False):
    x,y,z = center
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[],[(0,1,2,3)])
    uv = mesh.uv_layers.new()
    im = bpy.data.images.load(str(path),check_existing=True)
    aspect = w/h
    iw, ih = im.size
    u = min(1, aspect/(iw/ih))
    v = min(1, (iw/ih)/aspect)
    left = (1-u) * (.44 if landscape else .10)
    bottom = (1-v) * (.70 if landscape else .5)
    for i, coord in enumerate(((left,bottom),(left+u,bottom),(left+u,bottom+v),(left,bottom+v))):
        uv.data[i].uv = coord
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = im
    emission = nt.nodes.new("ShaderNodeEmission")
    emission.inputs["Strength"].default_value = light
    if landscape:
        haze = nt.nodes.new("ShaderNodeMixRGB")
        haze.inputs[0].default_value = .10
        haze.inputs[2].default_value = (.77,.83,.94,1)
        nt.links.new(tex.outputs[0],haze.inputs[1])
        nt.links.new(haze.outputs[0],emission.inputs[0])
    else:
        nt.links.new(tex.outputs[0],emission.inputs[0])
    nt.links.new(emission.outputs[0],nt.nodes.get("Material Output").inputs["Surface"])
    return apply_material(obj,mat)


def horizontal(x,z,w,h,m, y=1.36, depth=.15):
    return block("Architectural trim",(x,y,z),(w,depth,h),m,.008)


# A cutaway at one end of the studio. The window has a deep reveal, two glazed
# casements, black weather seals, visible hinges and a projecting timber sill.
block("Material sample plinth",(0,-.015,.043),(5.84,3.54,.086),graphite,.034)
block("Floor",(0,-.015,.118),(5.82,3.52,.07),floor,.03)
wy = 1.38
block("Rear wall / left pier",(-1.58,wy,2.38),(2.45,.24,4.45),plaster,.026)
block("Window / spandrel",(1.13,wy,1.48),(2.99,.24,2.65),plaster,.018)
block("Window / right pier",(2.69,wy,2.38),(.14,.24,4.45),plaster,.014)
block("Window / lintel",(1.13,wy,4.51),(3.04,.24,.18),plaster,.018)
for x in (-2.77,2.73):
    block("Sealed edge of wall",(x,wy,2.37),(.045,.245,4.40),ivory,.012)
block("Skirting",(0,1.205,.34),(5.52,.07,.29),ivory,.012)
wx, wz = 1.13, 3.605
ww, wh = 3.02, 1.64
for x in (wx-ww/2,wx+ww/2):
    block("Exterior jamb",(x,1.49,wz),(.07,.53,wh+.1),ivory,.014)
for z in (wz-wh/2,wz+wh/2):
    block("Lintel reveal",(wx,1.49,z),(ww+.035,.53,.057),ivory,.01)
display("Canal view / Kaci Baum",HERE/"materials/canal.jpg",(wx,1.744,wz),ww-.02,wh+.005,1.14,True)
for x in (wx-ww/2+.065,wx+ww/2-.065):
    horizontal(x,wz,.10,wh,ivory,y=1.27,depth=.12)
for z in (wz-wh/2+.055,wz+wh/2-.055):
    horizontal(wx,z,ww-.07,.095,ivory,y=1.265,depth=.125)
for x in (wx-ww/2+.16,wx+ww/2-.16,wx):
    horizontal(x,wz,.022,wh-.20,gasket,y=1.272,depth=.018)
for z in (wz-wh/2+.129,wz+wh/2-.126):
    horizontal(wx,z,ww-.26,.021,gasket,y=1.273,depth=.020)
horizontal(wx,wz,.059,wh-.14,graphite,y=1.235,depth=.072)
horizontal(wx,wz+.32,ww-.22,.028,graphite,y=1.244,depth=.05)
for x in (wx-ww/2+.16,wx+ww/2-.16):
    for z in (wz-.45,wz+.43):
        rod("Casement hinge",(x,1.208,z-.055),(x,1.208,z+.055),.016,chrome)
block("Window latch plate",(wx,1.19,wz-.17),(.043,.027,.12),brass,.012)
rod("Casement latch",(wx,1.14,wz-.17),(wx+.102,1.14,wz-.198),.016,brass)
block("Deep oak sill",(wx,1.16,2.765),(3.20,.50,.083),oak,.021)
block("Sill apron",(wx,1.234,2.68),(3.04,.112,.089),ivory,.016)

architecture=set(scene.objects)

# Freestanding workshop bench. The worktop, shadow line and supporting frame
# are separate parts. Bare metal glides and bracing are visible at small sizes.
for x in (-2.32,2.32):
    for y in (-.77,.82):
        block("Adjustable glide",(x,y,.184),(.195,.20,.052),gasket,.015)
        rod("Levelling stem",(x,y,.204),(x,y,.264),.044,chrome)
        block("Square tubular leg",(x,y,.899),(.112,.112,1.30),graphite,.016)
    block("Side lower rail",(x,.025,.44),(.086,1.65,.085),graphite,.013)
    block("Side upper rail",(x,.025,1.52),(.095,1.68,.125),graphite,.012)
    for y in (-.69,.75):
        block("Mounting plate",(x,y,1.57),(.205,.205,.037),steel,.008)
for y in (-.79,.82):
    block("Bench apron",(0,y,1.51),(4.77,.089,.133),graphite,.013)
rod("Frame cross brace",(-2.31,.831,.45),(2.3,.831,1.46),.026,steel)
rod("Frame cross brace",(-2.31,.85,1.46),(2.30,.85,.45),.026,steel)
block("Oiled oak worktop",(0,.01,1.67),(5.21,2.09,.178),oak,.036)
block("Recessed cable raceway",(0,.80,1.40),(2.90,.32,.16),graphite,.025)

# Compact steel drawer pedestal and a pair of small, stacked production servers.
for x in (-1.99,-1.15):
    for y in (-.5,.36):
        rod("Cabinet wheel",(x-.039,y,.246),(x+.039,y,.246),.081,gasket)
        block("Caster yoke",(x,y,.31),(.10,.055,.10),steel,.009)
block("Drawer cabinet",(-1.57,-.05,.865),(1.13,1.12,1.05),olive,.038)
block("Cabinet lip",(-1.57,-.05,1.39),(1.18,1.16,.045),graphite,.014)
for i,(z,h) in enumerate(((.542,.32),(.887,.302),(1.196,.224))):
    block("Drawer front",(-1.57,-.624,z),(1.055,.052,h),olive,.012)
    block("Recessed drawer pull",(-1.57,-.657,z+h*.22),(.64,.026,.047),gasket,.011)
    block("Handle lower return",(-1.57,-.672,z+h*.22-.014),(.63,.023,.012),steel,.004)
    block("Index frame",(-1.935,-.660,z-.055),(.112,.019,.058),brass,.007)
    block("Archive insert",(-1.935,-.674,z-.055),(.085,.01,.035),ivory,.003)
block("Server platform",(1.38,.14,.245),(1.52,1.17,.082),graphite,.013)
for i in range(2):
    z=.418+i*.252
    block("Server housing",(1.39,.18,z),(1.40,.99,.232),graphite,.039)
    block("Brushed chassis face",(1.39,-.321,z),(1.355,.048,.207),steel if i else plastic,.021)
    for col in range(18):
        x=.84+col*.039
        block("Vent slot",(x,-.35,z),(.014,.015,.11),gasket,.006)
    for n in range(2):
        block("USB port",(1.643+n*.119,-.350,z+.015),(.086,.015,.033),gasket,.005)
    rod("Power button",(1.93,-.358,z),(1.93,-.373,z),.029,teal)
    text("NODE   0"+str(i+1),(1.734,-.354,z-.060),.029,white)


# The wall board carries a small engineering drawing, a steel ruler, drivers
# and a caliper. Their markings are geometry so the print stays legible close up.
wall_start = set(scene.objects)
peg = material("Perforated zinc board", "829196", .48, .34)
paper = material("Natural tracing paper", "DFDECA", .68)
block("Board / folded back",(-1.59,1.176,3.98),(1.86,.14,.95),graphite,.034)
block("Board / perforated face",(-1.59,1.093,3.98),(1.82,.039,.914),peg,.021)
# One mesh carries all punched holes.
vertices, faces = [], []
for ix in range(17):
    for iz in range(8):
        x,z = -2.40+ix*.102, 3.62+iz*.104
        start = len(vertices)
        vertices.extend((x+.014*math.cos(j*math.tau/12),1.071,z+.014*math.sin(j*math.tau/12)) for j in range(12))
        faces.append(tuple(range(start,start+12)))
holes=bpy.data.meshes.new("Toolboard holes")
holes.from_pydata(vertices,[],faces)
holes_obj=bpy.data.objects.new("Perforations", holes)
scene.collection.objects.link(holes_obj)
apply_material(holes_obj,gasket)
for x,z in ((-2.43,3.57),(-2.43,4.38),(-.75,3.57),(-.75,4.38)):
    rod("Board fastener",(x,1.073,z),(x,1.056,z),.023,chrome)
# A technical sketch of the desk head, including the camera and stand.
panel_x=-1.24
block("Service note",(panel_x,1.036,4.003),(.55,.015,.69),paper,.006)
for xx,zz in ((-.155,4.02),(.155,4.02)):
    circle=[(panel_x+xx*.50+.043*math.cos(j*math.tau/24),1.023,zz+.038*math.sin(j*math.tau/24)) for j in range(25)]
    cord("Printed eye opening",circle,.0028,line,False)
outline=[(-.153,4.086),(-.123,4.142),(.119,4.142),(.149,4.080),(.138,3.967),(.104,3.904),(-.097,3.904),(-.145,3.965),(-.153,4.086)]
cord("Printed housing outline",[(panel_x+x,1.022,z) for x,z in outline],.0032,line,False)
for direction in (-1,1):
    cord("Stand elevation",[(panel_x+direction*.10,1.022,3.914),(panel_x+direction*.132,1.022,3.834),(panel_x,1.022,3.834)],.003,line,False)
text("KESTREL  /  R2",(panel_x,1.019,4.237),.049,line)
text("FRONT ELEVATION",(panel_x,1.019,3.726),.028,line)
block("Note clip",(panel_x,1.006,4.34),(.094,.046,.069),brass,.012)
for i in range(3):
    x=-2.285+i*.19
    rod("Hanging shaft",(x,1.015,3.73),(x,1.015,4.10),.011,chrome)
    rod("Driver nose",(x,1.015,4.083),(x,1.015,4.119),.031,gasket)
    rod("Driver grip",(x,1.015,4.106),(x,1.015,4.289),.036,(red,graphite,olive)[i],sides=10)
    rod("Driver cap",(x,1.015,4.274),(x,1.015,4.298),.034,gasket)
block("Rule",(-.842,1.034,4.016),(.088,.032,.64),steel,.008)
for i in range(21):
    block("Ruler gradation",(-.868 if i%5 else -.858,1.015,3.737+i*.027),(.028 if i%5 else .048,.003,.004),gasket,.0008)
# An asymmetric leafy plant brings softer organic forms to the hard-edged window.
pot = material("Salt-glazed planter", "9C8970", .48)
px,py=2.26,1.00
rod("Plant saucer",(px,py,2.809),(px,py,2.831),.148,pot,base_radius=.135)
rod("Planter",(px,py,2.833),(px,py,3.078),.138,pot,base_radius=.112)
rod("Pot rim",(px,py,3.055),(px,py,3.079),.145,pot)
rod("Soil",(px,py,3.078),(px,py,3.082),.124,gasket)
for i in range(13):
    a=i*2.400
    length=.255+(i%4)*.060
    tip=Vector((px+(.10+i%3*.055)*math.cos(a),py+(.09+i%4*.039)*math.sin(a),3.05+length))
    base=Vector((px,py,3.078))
    mid=base.lerp(tip,.57)
    cord("Plant stem",[base,mid,tip],.006,leaf_dark)
    vec=tip-mid
    o=ball("Rubber plant leaf",mid+vec*.52,(.061,.014,vec.length*.65),leaf_dark if i%3==0 else leaf_green)
    o.rotation_euler=vec.to_track_quat("Z","Y").to_euler()
architecture.update(set(scene.objects) - wall_start)

# The monitor, support arm and real interface.
mx = -.63
block("Monitor foot",(mx,.31,1.797),(.85,.48,.074),steel,.026)
block("Monitor stem",(mx,.46,2.034),(.125,.12,.43),steel,.022)
block("Monitor chassis",(mx,.41,2.734),(2.14,.136,1.325),graphite,.050)
block("Monitor bezel",(mx,.323,2.734),(2.126,.060,1.31),black,.025)
display("Verba dashboard",ROOT/"public/assets/verba-dashboard.webp",(mx,.288,2.757),2.041,1.148,1.13)
text("VERBA",(mx,.285,2.115),.044,steel)
ball("Monitor pilot light",(mx+.93,.285,2.116),(.010,.008,.010),teal)
cord("Monitor cable",[(mx-.13,.46,2.43),(mx-.14,.54,1.83),(mx+.27,.83,1.763),(.29,.92,1.72)],.014,gasket)
cord("Signal cable",[(mx+.80,.42,2.32),(.45,.55,1.83),(.97,.64,1.79),(1.55,.37,1.86)],.012,gasket)

# Realistic key widths and stagger, with legible primary caps and a space bar.
block("Keyboard shell",(-.70,-.47,1.793),(1.74,.61,.079),plastic,.029)
block("Key well",(-.70,-.47,1.837),(1.678,.549,.013),gasket,.006)
rows=[
    [(v,1) for v in ("Esc","1","2","3","4","5","6","7","8","9","0","-")]+[("Del",1.58)],
    [("Tab",1.48)]+[(s,1) for s in "QWERTYUIOP"]+[(" [",1),(" ]",1.10)],
    [("Caps",1.7)]+[(s,1) for s in "ASDFGHJKL"]+[(";",1),("Enter",1.88)],
    [("Shift",2.05)]+[(s,1) for s in "ZXCVBNM"]+[(s,1) for s in (",",".","/")]+[("Shift",1.53)],
    [("Ctrl",1.32),("OS",1.1),("Alt",1.1),("",5.85),("Alt",1.1),("Fn",1.1),("←",1),("→",1)]]
for row, items in enumerate(rows):
    unit=1.62/sum(w for _,w in items)
    x=-1.51
    for label,w in items:
        width=w*unit
        c=x+width/2
        y=-.252-row*.107
        m=red if label=="Esc" else (key2 if w>1.08 and label!="" else key)
        block("Key "+label,(c,y,1.863),(width-.013,.089,.048),m,.012)
        if label:
            text(label,(c,y-.008,1.889),.026 if len(label)>2 else .033,gasket,tilt=0)
        x+=width
mat_leather=grain("Leather desk pad", "657A82", .002, 165)
block("Desk mat",(.52,-.47,1.767),(.493,.59,.016),mat_leather,.006)
ball("Mouse",(.51,-.47,1.835),(.104,.153,.065),ivory)
ball("Scroll wheel",(.51,-.399,1.886),(.015,.031,.012),plastic)
# Stoneware mug.
ceramic=material("Reactive glaze", "7A968D", .26)
rod("Coffee cup",(-1.89,-.53,1.763),(-1.89,-.53,2.015),.124,ceramic,base_radius=.104)
rod("Cup lip",(-1.89,-.53,2.014),(-1.89,-.53,2.027),.125,ivory)
rod("Coffee",(-1.89,-.53,2.026),(-1.89,-.53,2.029),.109,material("Espresso", "36281F",.22))
cord("Stoneware handle",[(-1.994,-.53,1.987),(-2.101,-.53,1.979),(-2.103,-.53,1.860),(-1.989,-.53,1.822)],.022,ceramic)

# Articulated lamp. The lower and upper parallelograms have two sided links,
# shoulder washers, threaded pivots and an external pair of tension springs.
a=Vector((-2.175,.07,2.03))
b=Vector((-2.548,.07,2.85))
c=Vector((-1.943,.07,3.46))
rod("Lamp weighted foot",(a.x,a.y,1.761),(a.x,a.y,1.783),.241,gasket)
rod("Lamp base",(a.x,a.y,1.783),(a.x,a.y,1.847),.228,red,base_radius=.242)
rod("Base collar",(a.x,a.y,1.846),(a.x,a.y,1.907),.083,graphite)
rod("Pivot stem",(a.x,a.y,1.903),a,.047,steel)
def linkage(start,end,width,gap):
    delta=end-start
    across=Vector((delta.z,0,-delta.x)).normalized()*width
    for side in (-gap,gap):
        for edge in (-1,1):
            p1=start+across*edge+Vector((0,side,0))
            p2=end+across*edge+Vector((0,side,0))
            rod("Articulated steel arm",p1,p2,.016,graphite,sides=12)
        rod("Equalizer rocker",start-across+Vector((0,side,0)),start+across+Vector((0,side,0)),.026,graphite)
linkage(a,b,.055,.037)
linkage(b,c,.050,.036)
for point in (a,b,c):
    for side in (-1,1):
        inside=point+Vector((0,side*.037,0))
        out=point+Vector((0,side*.074,0))
        rod("Pivot washer",inside,out,.065,graphite)
        rod("Retaining cap",out,out+Vector((0,side*.010,0)),.040,brass)
        rod("Hex pivot",out+Vector((0,side*.010,0)),out+Vector((0,side*.020,0)),.021,steel,sides=6)
def spring(start,end):
    delta=end-start
    along=delta.normalized()
    u=along.cross(Vector((0,1,0))).normalized()
    v=along.cross(u).normalized()
    coords=[start]
    for i in range(171):
        t=i/170
        phi=t*math.tau*14
        coords.append(start+delta*(.078+.844*t)+.020*(u*math.cos(phi)+v*math.sin(phi)))
    coords.append(end)
    cord("Counterbalance spring",coords,.0052,steel,False)
for side in (-.072,.072):
    spring(a+Vector((.075,side,0)),a.lerp(b,.68)+Vector((.048,side,0)))
    spring(b+Vector((-.069,side,-.043)),b.lerp(c,.52)+Vector((-.026,side,-.055)))
cord("Flexible supply cable",[(a.x-.04,.098,1.854),(a.x-.079,.081,2.225),(b.x-.088,.08,2.813),(c.x-.10,.095,3.405),(c.x+.05,.06,3.41)],.0105,gasket)
# A spun hollow shade surrounds the bulb. Every rim is normal to the same axis.
orient=Vector((.485,-.342,-.806)).normalized()
origin=c+Vector((.046,-.016,-.025))
rod("Headstock pivot",c,origin+orient*.11,.050,graphite)
profile=[(.035,.065),(.108,.070),(.130,.103),(.177,.110),(.232,.139),(.308,.205),(.355,.240),(.376,.245),(.384,.246),(.384,.234),(.369,.232),(.337,.211),(.294,.179),(.224,.122),(.172,.092),(.107,.061)]
axis1=orient.cross(Vector((0,1,0))).normalized()
axis2=orient.cross(axis1).normalized()
verts,faces=[],[]
steps=72
for t,radius in profile:
    for k in range(steps):
        angle=k*math.tau/steps
        verts.append(origin+orient*t+radius*(math.cos(angle)*axis1+math.sin(angle)*axis2))
for k in range(len(profile)-1):
    for j in range(steps):
        faces.append((k*steps+j,k*steps+(j+1)%steps,(k+1)*steps+(j+1)%steps,(k+1)*steps+j))
mesh=bpy.data.meshes.new("Spun steel task shade");mesh.from_pydata(verts,[],faces)
shade=bpy.data.objects.new("Enamel reflector",mesh);scene.collection.objects.link(shade)
mesh.materials.append(red);mesh.materials.append(ivory)
for p in mesh.polygons:
    p.use_smooth=True
    p.material_index=0 if p.index//steps<8 else 1
bulb=material("Warm opal lamp", "FFF1C7", .27, 0, 1.65)
rod("Lampholder",origin+orient*.130,origin+orient*.225,.043,ivory)
bulb_obj=ball("Opal bulb",origin+orient*.27,(.065,.065,.09),bulb)
bulb_obj.rotation_euler=orient.to_track_quat('Z','Y').to_euler()

# The original CAD hierarchy and materials remain intact.
cad_path=HERE/"kestrel-ember.blend"
with bpy.data.libraries.load(str(cad_path),link=False) as (available, actual):
    actual.objects=[n for n in available.objects
        if n not in {"Warm studio floor","Large softbox","Fill softbox","Rear softbox",
                     "Engineering product view","Service / inside face"}]
rig=bpy.data.objects.new("Kestrel lab assembly",None)
scene.collection.objects.link(rig)
for obj in actual.objects:
    if obj and obj.type in {"MESH","CURVE"}:
        scene.collection.objects.link(obj)
        if obj.parent is None: obj.parent=rig
rig.location=(1.34,-.24,1.806)
rig.scale=(8.7,)*3
rig.rotation_euler.z=math.radians(9)
cutmat=grain("Self-healing cutting mat","58736E",.003,100)
block("Bench inspection mat",(1.34,-.20,1.78),(1.33,1.12,.038),cutmat,.016)
for j in range(13):
    x=.735+j*.10
    block("Scale line",(x,-.20,1.800),(.003,1.02,.0015),olive,.0004)
for j in range(10):
    block("Scale line",(1.34,-.66+j*.1,1.800),(1.24,.003,.0015),olive,.0004)

def area(name,pos,target,power,size,rgb):
    lamp=bpy.data.lights.new(name,"AREA")
    lamp.energy, lamp.shape, lamp.size, lamp.color=power,"DISK",size,rgb
    obj=bpy.data.objects.new(name,lamp);scene.collection.objects.link(obj)
    obj.location=pos;obj.rotation_euler=(Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()

area("Softbox left",(-3.7,-5.7,8.0),(0,0,2.1),570,4.0,(1,.89,.76))
area("Daylight from window",(3.4,1.5,6.6),(-1,-1,1.3),920,3.2,(.87,.93,1))
area("Camera fill",(3.1,-3.6,4.6),(0,0,2.3),205,5.2,(.78,.85,1))
area("Task light",origin+orient*.413,origin+orient*1.1,3.4,.18,(1,.78,.53))
scene.world=bpy.data.worlds.new("Daylit studio")
scene.world.use_nodes=True
scene.world.node_tree.nodes["Background"].inputs[0].default_value=(.81,.85,.90,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value=.31
cam=bpy.data.cameras.new("Isometric studio")
camera=bpy.data.objects.new("Portfolio camera",cam)
scene.collection.objects.link(camera)
camera.location=(4.45,-13.7,6.62)
camera.rotation_euler=(Vector((0,.02,2.24))-camera.location).to_track_quat("-Z","Y").to_euler()
cam.type="ORTHO";cam.ortho_scale=7.74
scene.camera=camera
scene.render.engine="CYCLES"
try:
    prefs=bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type="OPTIX"
    prefs.get_devices()
    for device in prefs.devices: device.use=device.type=="OPTIX"
    if any(d.use for d in prefs.devices):
        scene.cycles.device="GPU"
except (RuntimeError,TypeError):
    scene.cycles.device="CPU"
scene.cycles.samples=10 if DRAFT else 48
scene.cycles.use_denoising=True
scene.cycles.adaptive_threshold=.03
scene.cycles.max_bounces=6
scene.render.film_transparent=True
scene.render.resolution_x=1500;scene.render.resolution_y=1200
scene.render.resolution_percentage=52 if DRAFT else 100
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGBA"
scene.view_settings.view_transform="AgX"
scene.view_settings.look="AgX - Medium High Contrast"
scene.render.threads_mode="FIXED";scene.render.threads=10
bpy.context.view_layer.update()
points={}
for name, point in {"screen":(mx,.288,2.76),"robot":(1.34,-.47,2.70),"server":(1.39,-.354,.43)}.items():
    p=world_to_camera_view(scene,camera,Vector(point))
    points[name]=[round(100*p.x,2),round(100*(1-p.y),2)]
print("WORKSHOP_HOTSPOTS",json.dumps(points),flush=True)

if DRAFT:
    scene.render.filepath=str(OUT/"proof.png")
    bpy.ops.render.render(write_still=True)
else:
    for layer in ("desk-room","desk"):
        for obj in scene.objects:
            if obj.type in {"MESH","FONT","CURVE"}:
                obj.visible_camera=(obj in architecture)==(layer=="desk-room")
        scene.render.filepath=str(OUT/(layer+".png"))
        bpy.ops.render.render(write_still=True)
