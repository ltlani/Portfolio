"""Original studio illustration of a mechanical dispatch relay, in two views."""
from pathlib import Path
import math
import sys
import bpy
from mathutils import Vector

DIR = Path(__file__).resolve().parent
RENDERS = DIR / "renders"
RENDERS.mkdir(exist_ok=True)
DRAFT = "--draft" in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def finish(name, hex_colour, roughness=.37, metal=0, coat=0):
    vals = [int(hex_colour[i:i+2],16)/255 for i in (0,2,4)]
    c = tuple(((v+.055)/1.055)**2.4 if v>.04045 else v/12.92 for v in vals)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bs = mat.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*c,1)
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Roughness"].default_value = roughness
    bs.inputs["Coat Weight"].default_value = coat
    bs.inputs["Coat Roughness"].default_value = .18
    return mat


ochre=finish("Baked sunflower enamel","E6AA15",.29,.17,.22)
butter=finish("Warm ivory enamel","F5E9BA",.37,.1,.12)
petrol=finish("Carbon steel","29302E",.29,.55)
black=finish("Soft black rubber","1F2727",.64)
card=finish("Dyed graphite board","253138",.53)
steel=finish("Brushed aluminium","BEC4B3",.32,.82)
brass=finish("Clear-coated brass","CAA75B",.33,.75)
ink=finish("Ink print","2F3935",.55)
orange=finish("Vermilion marker","E36533",.36)
punch=finish("Pale gold stamping foil","F9D466",.25,.62)
cream=finish("Warm stone backdrop","F6EDCE",.78)
white=finish("Ivory letterpress","FFF3CD",.57)


def paint(obj, mat):
    obj.data.materials.append(mat)
    return obj


def fillet(obj,radius):
    if radius:
        bevel=obj.modifiers.new("Edge finish","BEVEL")
        bevel.width=radius
        bevel.segments=5
        obj.modifiers.new("Corner normals","WEIGHTED_NORMAL")
    return obj


def box(name,at,dims,mat,rad=.025,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at)
    ob=bpy.context.object
    ob.name=name
    ob.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if parent: ob.parent=parent
    return paint(fillet(ob,min(rad,min(dims)*.49)),mat)


def axis(name,at,angles):
    ob=bpy.data.objects.new(name,None)
    scene.collection.objects.link(ob)
    ob.location,ob.rotation_euler=at,tuple(math.radians(a) for a in angles)
    return ob


def cylinder(name,at,r,d,mat,angle=(0,0,0),parent=None,sides=64,bevel=.01):
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides,radius=r,depth=d,location=at)
    ob=bpy.context.object
    ob.name=name
    if parent: ob.parent=parent
    ob.rotation_euler=tuple(math.radians(a) for a in angle)
    for p in ob.data.polygons: p.use_smooth=len(p.vertices)==4 and sides>9
    return paint(fillet(ob,min(bevel,d*.35)),mat)


def type_on(name,label,at,size,mat,parent,align="LEFT",spacing=1.04):
    data=bpy.data.curves.new(name,"FONT")
    data.body=label
    data.align_x=align
    data.size=size
    data.space_character=spacing
    data.extrude=.0009
    ob=bpy.data.objects.new(name,data)
    scene.collection.objects.link(ob)
    ob.parent=parent
    ob.location=at
    return paint(ob,mat)


def flame(name,at,size,mat,parent):
    outline=[(-.08,-.43),(-.32,-.34),(-.44,-.16),(-.39,.06),(-.25,.22),(-.18,.48),
             (-.05,.35),(.02,.12),(.15,.23),(.22,.37),(.29,.20),(.44,-.04),(.37,-.29),(.17,-.41)]
    cv=bpy.data.curves.new(name,"CURVE")
    cv.dimensions="2D"
    cv.fill_mode="BOTH"
    cv.extrude=.0035
    cv.bevel_depth=.0018
    cv.resolution_u=18
    sp=cv.splines.new("BEZIER")
    sp.bezier_points.add(len(outline)-1)
    for p,(x,y) in zip(sp.bezier_points,outline):
        p.co=(x*size,y*size,0)
        p.handle_left_type=p.handle_right_type="AUTO"
    sp.use_cyclic_u=True
    ob=bpy.data.objects.new(name,cv)
    scene.collection.objects.link(ob)
    ob.parent=parent
    ob.location=at
    return paint(ob,mat)


def casing(name,half_width,profile,mat,bevel):
    vs=[(x,y,z) for x in (-half_width,half_width) for y,z in profile]
    n=len(profile)
    fs=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    fs.extend((i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n))
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vs,[],fs)
    mesh.update()
    ob=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(ob)
    return paint(fillet(ob,bevel),mat)


def screw(name,x,y,parent):
    cylinder(name,(x,y,.024),.026,.018,steel,parent=parent,sides=32,bevel=.004)
    b=box("Flat-head slot",(x,y,.035),(.030,.005,.0028),black,.001,parent)
    b.rotation_euler.z=.53


# Compression feet, the die-cast chassis and its two-piece enamel shell.
for x in (-1.18,1.18):
    for y in (-.57,.64):
        cylinder("Neoprene foot",(x,y,.089),.132,.15,black,bevel=.023)
box("Rolled chassis",(0,.005,.238),(3.10,1.79,.235),petrol,.089)
casing("Cast lower skirt",1.56,[(-.905,.265),(.905,.265),(.905,.56),(-.905,.56)],ochre,.066)
casing("Service joint",1.557,[(-.907,.519),(.903,.519),(.903,.552),(-.907,.552)],black,.012)
body=casing("Pressed enamel housing",1.56,[(-.90,.551),(.91,.551),(.91,1.385),(.80,1.49),(-.49,1.49),(-.90,.64)],ochre,.088)

# A stack of physical outgoing cards is gripped between a rear guide and two
# brass-finished rollers. The markings on the top card are original foil graphics.
box("Loading throat",(-.54,.19,1.485),(1.60,.32,.060),petrol,.029)
for edge in (-1,1):
    box("Feed tray shoulder",(-.54+edge*.765,.23,1.573),(.074,.36,.19),steel,.020)
roller_angle=(0,90,0)
for y in (.075,.295):
    cylinder("Roller spindle",(-.54,y,1.564),.03,1.53,steel,roller_angle)
    for x in (-1.145,.073):
        cylinder("Feed roller",(x,y,1.565),.084,.178,black,roller_angle)
        for k in (-.060,.060):
            cylinder("Roller trim",(x+k,y,1.565),.085,.009,brass,roller_angle)
for i in range(3):
    root=axis("Outgoing card "+str(i),(-.54,.24-i*.03,1.54-i*.035),(73+i*3,0,-1.7+i*.8))
    # A thin stiff card rises from the slot. Its face looks toward the viewer.
    box("Card blank",(0,.47,.008),(1.23,.99,.028),card if i==2 else petrol,.014,root)
    if i<2: continue
    flame("Raised foil flame",(-.34,.66,.027),.245,punch,root)
    type_on("Foil name","STREAK",(-.480,.37,.025),.177,white,root,spacing=1.1)
    type_on("Foil subline","D I S P A T C H",(-.47,.262,.025),.052,punch,root)
    for j in range(17):
        b=box("Transport index",(.16+j*.016,.13,.025),(.006 if j%3 else .011,.078+(j%4)*.009,.003),white,.0008,root)
    for j in range(3):
        box("Address rule",(.12,.78-j*.052,.025),(.28-j*.04,.009,.002),punch,.0004,root)

# Angled control plate. The interval dial, witness marks and needle all lie
# in the physical plane of the front face.
panel=axis("Sloped control face",(0,-.682,1.067),(64.25,0,0))
for x,y in ((-1.42,-.33),(-1.42,.34),(1.425,-.33),(1.425,.34)):
    screw("Flush panel fastener",x,y,panel)
type_on("Main printing","Streak Relay",(-1.30,.126,.024),.207,ink,panel,spacing=.99)
type_on("Plate legend","S N A P C H A T    A U T O M A T O R",(-1.296,.014,.024),.043,ink,panel)
box("Printed rule",(-.635,-.065,.024),(1.32,.010,.002),ink,.0007,panel)
flame("Case embossed mark",(-1.209,-.212,.030),.141,ink,panel)
type_on("Interval title","AUTOMATIC  DISPATCH",(-1.068,-.226,.027),.061,ink,panel,spacing=1.0)
clock_x=.83
cylinder("Dial rim",(clock_x,.010,.034),.379,.073,petrol,parent=panel,bevel=.018)
cylinder("Brass dial gasket",(clock_x,.010,.077),.353,.030,brass,parent=panel,bevel=.009)
cylinder("Ivory dial face",(clock_x,.010,.092),.335,.020,butter,parent=panel,bevel=.005)
for i in range(48):
    theta=i*math.tau/48
    length=.058 if i%4==0 else .024
    rad=.297 if i%4==0 else .312
    tick=box("Etched scale",(clock_x+math.sin(theta)*rad,.010+math.cos(theta)*rad,.104),
             (.011 if i%4==0 else .006,length,.002),ink,.0008,panel)
    tick.rotation_euler.z=-theta
type_on("Dial reading","22h",(clock_x,-.132,.106),.147,ink,panel,"CENTER",.93)
type_on("Dial units","I N T E R V A L",(clock_x,.157,.106),.030,ink,panel,"CENTER")
theta=math.radians(-38)
needle=box("Interval pointer",(clock_x+math.sin(theta)*.148,.01+math.cos(theta)*.148,.117),(.017,.244,.014),orange,.003,panel)
needle.rotation_euler.z=-theta
cylinder("Pointer pivot",(clock_x,.01,.132),.026,.017,brass,parent=panel,bevel=.003)

# The service bay is sunk into the casting. Its hinged cover lifts for the
# second photograph, exposing a three-wheel timing train and the bearing seats.
bpy.ops.mesh.primitive_cube_add(size=1, location=(.86,.303,1.481))
tool=bpy.context.object
tool.name="Pocket machining tool"
tool.dimensions=(1.02,.58,.25)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
pocket=body.modifiers.new("Mill service recess","BOOLEAN")
pocket.operation="DIFFERENCE"
pocket.solver="EXACT"
pocket.object=tool
bpy.context.view_layer.objects.active=body
body.select_set(True)
bpy.ops.object.modifier_apply(modifier=pocket.name)
bpy.data.objects.remove(tool,do_unlink=True)
box("Interior tray",(.86,.303,1.361),(.992,.56,.035),petrol,.014)

def wheel(name,x,y,r,n,mat,offset=0):
    outline=[]
    for i in range(n):
        for flank,s in ((-.48,.83),(-.32,.83),(-.17,1),(.17,1),(.32,.83),(.48,.83)):
            a=offset+(i+flank)*math.tau/n
            outline.append((x+math.cos(a)*r*s,y+math.sin(a)*r*s))
    count=len(outline)
    vs=[(vx,vy,z) for z in (1.39,1.436) for vx,vy in outline]
    fs=[tuple(range(count-1,-1,-1)),tuple(range(count,count*2))]
    fs.extend((i,(i+1)%count,count+(i+1)%count,count+i) for i in range(count))
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vs,[],fs)
    ob=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(ob)
    paint(fillet(ob,.0025),mat)
    cylinder("Bearing ring",(x,y,1.440),r*.45,.017,steel,bevel=.004)
    cylinder("Axle",(x,y,1.453),r*.19,.024,brass if mat!=brass else petrol,bevel=.004)
    for i in range(4):
        a=i*math.tau/4+.37
        cylinder("Lightening web",(x+math.cos(a)*r*.60,y+math.sin(a)*r*.60,1.437),r*.116,.0035,petrol,bevel=.001)
wheel("Drive gear",.584,.32,.201,20,brass)
wheel("Intermediate gear",.904,.29,.145,14,steel,math.pi/14)
wheel("Pinion",1.14,.36,.119,11,brass)
lid=axis("Reversible service hatch",(.86,.591,1.494),(0,0,0))
box("Machine cover",(0,-.294,.014),(1.05,.613,.032),ochre,.013,lid)
box("Service lid inlay",(0,-.291,.031),(.90,.48,.010),butter,.004,lid)
type_on("Service caption","TIMING   /   22H",(-.355,-.255,.039),.064,ink,lid)
for i in range(5):
    box("Cooling slit",(-.13+i*.093,-.375,.038),(.055,.014,.003),petrol,.001,lid)
for x in (.47,1.25):
    cylinder("Cover knuckle",(x,.592,1.518),.028,.168,steel,(0,90,0))
box("Hatch lift tab",(0,-.606,.029),(.14,.059,.038),petrol,.010,lid)
for edge in (-1,1):
    box("Inner seal",(edge*.469,-.301,-.004),(.014,.477,.017),black,.005,lid)
for y in (-.078,-.531):
    box("Inner seal transverse",(0,y,-.004),(.94,.014,.017),black,.005,lid)

# Output shelf folds against the machine. Long runners and chrome guides
# feed the small envelope out at the height of the slot.
box("Delivery port",(-.33,-.909,.444),(2.03,.095,.160),petrol,.036)
box("Feed aperture",(-.33,-.967,.449),(1.86,.029,.074),black,.012)
tray=axis("Fold-out tray",(-.33,-.964,.399),(-5,0,0))
box("Tray", (0,-.43,0),(2.03,.94,.055),butter,.026,tray)
for side in (-1,1):
    box("Chrome tray rail",(side*.985,-.425,.053),(.044,.89,.105),steel,.020,tray)
for i in range(5):
    box("Pressed tray rib",(-.59+i*.29,-.452,.040),(.022,.765,.015),butter,.006,tray)
envelope=axis("Outgoing mailer",(-.37,-1.18,.457),(-5,0,-5))
box("Mailer",(0,-.21,.018),(1.26,.68,.032),white,.013,envelope)
for side in (-1,1):
    s=box("Envelope crease",(side*.291,-.246,.037),(.711,.006,.003),brass,.001,envelope)
    s.rotation_euler.z=side*math.radians(26)
box("Embossed seal",(0,-.373,.042),(.135,.088,.010),ochre,.004,envelope)
# An accessible side inspection panel, fitted hand wheel and a cooling grille.
side=axis("Right side panel",(1.566,.03,.924),(90,0,90))
box("Graphite inspection plate",(.003,-.02,.010),(1.22,.55,.026),petrol,.012,side)
for x,y in ((-.531,-.230),(-.531,.180),(.546,-.230),(.546,.180)):
    screw("Panel screw",x,y,side)
for j in range(9):
    box("Side vent",(.10+j*.049,-.015,.031),(.020,.213,.012),black,.005,side)
for radius,dep,offset,mat in ((.203,.048,.048,brass),(.164,.126,.128,black),(.106,.022,.197,steel)):
    cylinder("Manual advance wheel",(-.278,-.014,offset),radius,dep,mat,parent=side,bevel=.012)
for j in range(16):
    theta=j*math.tau/16
    ridge=box("Handwheel grip",(-.278+math.sin(theta)*.16,-.014+math.cos(theta)*.16,.135),(.019,.011,.088),petrol,.004,side)
    ridge.rotation_euler.z=-theta
box("Hand-wheel registration mark",(-.278,.050,.211),(.013,.052,.007),ink,.002,side)

# An infinite matte stage retains the contact shadow under the fold-out tray.
box("Warm studio floor",(0,0,-.061),(200,200,.12),cream,.001)
def area(name,at,target,power,size,rgb):
    lamp=bpy.data.lights.new(name,"AREA")
    lamp.energy, lamp.shape, lamp.size, lamp.color=power,"DISK",size,rgb
    ob=bpy.data.objects.new(name,lamp);scene.collection.objects.link(ob)
    ob.location=at;ob.rotation_euler=(Vector(target)-ob.location).to_track_quat("-Z","Y").to_euler()
area("Large warm softbox",(-3,-4.5,7),(0,0,.8),535,4,(1,.94,.81))
area("Cool fill",(5,-2,4),(0,0,1.1),242,3.8,(.87,.93,1))
area("Narrow back softbox",(-1.2,3.6,4.0),(0,0,1.2),490,3.4,(1,.87,.61))
scene.world=bpy.data.worlds.new("Soft cream studio")
scene.world.use_nodes=True
scene.world.node_tree.nodes["Background"].inputs[0].default_value=(.89,.90,.88,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value=.46
cam=bpy.data.cameras.new("Product camera")
camera=bpy.data.objects.new("Camera",cam);scene.collection.objects.link(camera)
cam.type="ORTHO";scene.camera=camera
scene.render.engine="CYCLES"
try:
    prefs=bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type="OPTIX";prefs.get_devices()
    for dev in prefs.devices: dev.use=dev.type=="OPTIX"
    if any(d.use for d in prefs.devices): scene.cycles.device="GPU"
except (RuntimeError,TypeError):
    scene.cycles.device="CPU"
scene.cycles.samples=10 if DRAFT else 48
scene.cycles.adaptive_threshold=.026
scene.cycles.max_bounces=6;scene.cycles.use_denoising=True
scene.render.resolution_x=1320;scene.render.resolution_y=920
scene.render.resolution_percentage=52 if DRAFT else 100
scene.render.image_settings.file_format="PNG"
scene.render.threads_mode="FIXED";scene.render.threads=8
scene.view_settings.view_transform="AgX"
scene.view_settings.look="AgX - Medium High Contrast"
views=[
    ("streak-relay",(4.1,-7.2,4.3),(0,-.20,1.10),5.58),
    ("streak-detail",(2.75,-4.75,5.75),(.53,-.01,1.235),3.01),
]
for stem,eye,target,scale in views:
    lid.rotation_euler.x=math.radians(-88 if stem=="streak-detail" else 0)
    camera.location=eye
    camera.rotation_euler=(Vector(target)-camera.location).to_track_quat("-Z","Y").to_euler()
    cam.ortho_scale=scale
    scene.render.filepath=str(RENDERS/(stem+("-proof" if DRAFT else "")+".png"))
    bpy.ops.render.render(write_still=True)
