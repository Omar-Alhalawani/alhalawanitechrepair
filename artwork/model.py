import bpy as b, math as m, random as rnd, os, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from math import pi,sin,cos
rnd.seed(18)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.max_bounces=4;s.cycles.use_denoising=False
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('studio');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.41,.44,.5,1)
def mat(name, rgb, metal=0, rough=.36, em=0):
 t=b.data.materials.new(name);t.use_nodes=True
 p=t.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if em:p.inputs['Emission Color'].default_value=(*rgb,1);p.inputs['Emission Strength'].default_value=em
 return t
black=mat('soft black',(.009,.011,.014),.22,.41)
pcb=mat('logic board',(.012,.021,.023),.35)
grey=mat('graphite',(.055,.059,.063),.75,.3)
silver=mat('titanium',(.345,.365,.399),.94,.22)
steel=mat('gunmetal',(.126,.138,.15),.87,.29)
ink=mat('void',(.002,.002,.003),0,.55)
copper=mat('copper',(.78,.225,.018),.79,.29)
gold=mat('pins',(1,.58,.125),.8,.3)
amber=mat('orange',(1,.33,.002),.42,.24,.22)
glass=mat('piano glass',(.003,.004,.007),.35,.115)
lens=mat('lens',(.009,.024,.084),.66,.09)
white=mat('microprinting',(.62,.65,.66),.2)
def obj(n,v,f,ma):
 d=b.data.meshes.new(n);d.from_pydata(v,[],f);d.update();o=b.data.objects.new(n,d);s.collection.objects.link(o);d.materials.append(ma);return o
def slab(x,y,z,w,h,t,r,ma,bv=.012,steps=8):
 pts=[];r=min(w/2,h/2,r)
 for k in range(4):
  a=(w/2-r)*(1 if k in [0,3] else -1)
  c=(h/2-r)*(1 if k in [0,1] else -1)
  for i in range(steps+1):
   theta=(k+i/steps)*pi/2;pts.append((a+r*cos(theta),c+r*sin(theta)))
 N=len(pts);o=obj('layer',[(i,j,l) for l in [-t/2,t/2] for i,j in pts],[tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)],ma)
 o.location=x,y,z
 if bv:
  mod=o.modifiers.new("edging","BEVEL");mod.width=min(t*.42,bv);mod.segments=3;mod.harden_normals=True
 return o
def disc(x,y,z,r,t,ma,rot=(0,0,0)):
 b.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=t,location=(x,y,z),rotation=rot)
 o=b.context.object;o.data.materials.append(ma);q=o.modifiers.new('rim','BEVEL');q.width=min(.012,t*.23);q.segments=2;q.harden_normals=True;return o
def path(pts,ma,w=.02,loop=False):
 data=b.data.curves.new('wire','CURVE');data.dimensions='3D';data.bevel_depth=w;data.bevel_resolution=3
 line=data.splines.new('POLY');line.points.add(len(pts)-1)
 for p,v in zip(line.points,pts):p.co=(*v,1)
 line.use_cyclic_u=loop;o=b.data.objects.new('wiring',data);s.collection.objects.link(o);data.materials.append(ma)
def ring(x,y,z,r,w,ma):
 path([(x+r*cos(i*pi/55),y+r*sin(i*pi/55),z) for i in range(110)],ma,w,True)
def screw(x,y,z,r=.059):
 disc(x,y,z,r,.04,silver);slab(x,y,z+.022,r*1.45,.018,.005,.006,ink,0,2).rotation_euler.z=rnd.random()*3
def port(x,y,z,w,h,ma):
 a=slab(x,y,z,w,h,.015,h*.46,ma,.002);a.rotation_euler.x=pi/2
def lenses(x,y,z,r):
 for scale,d,material in [(1,.0,steel),(.91,.025,silver),(.85,.05,glass),(.65,.07,grey),(.6,.09,glass),(.47,.11,lens),(.32,.13,ink)]:disc(x,y,z+d,r*scale,.036,material)
 disc(x+.09*r,y+.3*r,z+.139,r*.085,.006,white)
def camera(x,y,z,look,scale):
 d=b.data.cameras.new('camera');d.type='ORTHO';d.ortho_scale=scale;s.camera=b.data.objects.new('camera',d);s.collection.objects.link(s.camera);s.camera.location=x,y,z;s.camera.rotation_euler=(Vector(look)-s.camera.location).to_track_quat('-Z','Y').to_euler()
def light(x,y,z,p,w,h,col=(1,1,1),tar=(0,0,1)):
 d=b.data.lights.new('softbox','AREA');d.energy=p;d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=col
 o=b.data.objects.new('softbox',d);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(Vector(tar)-o.location).to_track_quat('-Z','Y').to_euler()
def studio():
 light(-3,-6,11,1120,6,4);light(6,5,8,1150,3,8,(.93,.96,1));light(-8,5,4,480,10,1.2);light(7,-2,0,180,2,9);light(1,-8,1,240,7,2);light(-3,6,-3,455,7,2)
def save(n,w,h):
 s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100
 s.render.filepath=os.getcwd()+'/'+n+'.png';b.context.view_layer.update()
 for pt in [(0,0,3.65),(.8,-1.3,1.45),(0,-3.93,0),(1.03,2.75,1.67)]:
  a=world_to_camera_view(s,s.camera,Vector(pt));print('marker',pt,round(a.x*100,1),round((1-a.y)*100,1))
 b.ops.render.render(write_still=True)
def phone():
 slab(0,0,0,3.95,7.94,.395,.62,silver,.062,18)
 slab(0,0,.199,3.82,7.82,.04,.56,ink)
 slab(0,0,.22,3.58,7.58,.034,.48,steel)
 slab(0,0,.24,3.42,7.38,.04,.415,black)
 for i in range(16):ring(-.05,-.19,.283,.66+.044*i,.019,copper)
 ring(-.05,-.19,.28,1.4,.044,grey)
 for j in [-1,1]:
  for i in range(6):disc(j*(.74+i*.118),-3.974,.002,.039,.012,ink,(pi/2,0,0))
  disc(j*.55,-3.974,.006,.047,.016,grey,(pi/2,0,0))
  for k in [-2.98,2.99]:slab(0,k,.004,3.959,.053,.389,.012,grey,.004)
  for k in [-2.85,-1.38,1.45,2.76]:screw(j*1.832,k,.239)
 port(0,-3.977,0,.817,.183,steel);port(0,-3.988,0,.733,.137,ink);port(0,-3.996,0,.518,.029,grey)
 for k,l in [(1.27,1.07),(-1.95,.62)]:
  a=slab(1.986,k,.01,.152,l,.064,.072,steel);a.rotation_euler.y=pi/2
  a=slab(2.017,k,.01,.125,l-.03,.048,.057,silver);a.rotation_euler.y=pi/2
 for j in range(3):slab(0,-3.03+.172*j,.269,2.62,.13,.04,.04,steel if j==0 else grey)
 for x in [-.96,.96]:slab(x,2.84,.277,1.15,1.12,.046,.2,grey)
 # logic board and battery
 z=1.32
 slab(0,0,z,3.68,7.61,.123,.495,grey,.022,14)
 slab(0,0,z+.066,3.56,7.45,.037,.44,pcb)
 slab(-.42,-.425,z+.151,2.454,4.93,.21,.151,ink,.037)
 slab(-.42,-.425,z+.257,2.33,4.84,.042,.115,black)
 slab(-.42,-.406,z+.28,2.227,4.70,.009,.086,mat('battery pack',(.026,.029,.035),.15,.49),.004)
 for i in range(14):
  slab(-.998+rnd.uniform(.13,.38),-.58-i*.057,z+.289,rnd.uniform(.4,.83),.012,.003,.002,steel,0,1)
 for i in range(6):disc(-1.07+.187*i,-1.79,z+.288,.052,.002,steel)
 for i in range(3):slab(-.45,-2.192-.079*i,z+.295,1.25,.02,.003,.003,grey,0,1)
 for x,y,w,h in [(1.3,1.38,.76,1.18),(1.3,.07,.75,1.12),(1.3,-1.18,.73,.94),(1.3,-2.36,.72,.86),(-.18,2.76,1.09,1.05),(-.985,-3.25,1.11,.47),(.58,-3.25,1.49,.48)]:
  slab(x,y,z+.133,w,h,.1,.06,steel)
  slab(x,y,z+.208,w*.89,h*.86,.06,.045,rnd.choice([silver,black,grey]))
  for j in range(6):
   for side in [-1,1]:slab(x+(j-2.5)*w/7,y+side*(h/2+.038),z+.15,w/13,.039,.045,.008,rnd.choice([gold,silver]),0,1)
 for x in [-1.156,.96,1.42]:
  y=2.85 if x<0 else (2.62 if x<1 else 3.17)
  R=.47 if x<0 else .363
  slab(x,y,z+.218,2*R,2*R,.235,.096,black)
  lenses(x,y,z+.347,R*.91)
 for j in range(6):
  x=-1.54+.552*j
  slab(x,2.133,z+.18,.373,.088,.048,.021,grey)
  for i in range(5):slab(x-.127+i*.064,2.135,z+.211,.025,.058,.02,.007,gold,0,2)
 for x in [-1.692,1.702]:
  for y in [-2.99,-1.93,-.93,.03,1.455,2.56,3.19]:screw(x,y,z+.134,.048)
 for j in range(12):
  slab(.856,-2.32+.338*j,z+.15,.07,.19,.068,.011,rnd.choice([silver,gold,ink]))
 for x,y in [(-.07,-3.39),(1.01,-1.8),(-1.31,2.06),(.51,2.94)]:
  slab(x,y,z+.273,.29,.213,.042,.028,copper)
  for i in range(7):slab(x-.098+i*.032,y,z+.295,.012,.154,.012,.004,gold,0,1)
 # elegant flex cable
 for x,y in [(.57,-1.96),(-1.33,1.63)]:
  slab(x,y,z+.314,.235,.64,.033,.03,copper)
  for j in range(5):slab(x-.074+j*.037,y,z+.337,.011,.6,.009,.004,gold,0,1)
  slab(x,y-.347,z+.33,.396,.1,.06,.019,grey)
 # OLED assembly
 slab(0,0,3.32,3.836,7.848,.117,.602,steel,.028,18)
 slab(0,0,3.398,3.88,7.88,.082,.602,ink,.027,18)
 slab(0,0,3.454,3.865,7.865,.048,.611,glass,.022,18)
 slab(0,0,3.48,3.68,7.68,.009,.526,mat('OLED',(.005,.006,.009),.19,.245),.004,16)
 slab(0,3.533,3.49,1.13,.286,.009,.14,ink,.002)
 disc(.39,3.532,3.496,.089,.004,lens)
 slab(0,3.892,3.486,.69,.042,.009,.015,grey)
if __name__=='__main__':
 phone();studio();camera(10,-7.4,10.4,(0,0,1.73),10.7)
 light(-10,6.6,9.67,182,3.2,11,(.8,.88,1))
 save('test',840,770)
