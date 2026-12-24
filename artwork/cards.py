import sys,os
sys.path.insert(0,os.getcwd())
from model import *
from mathutils import Euler
def clear():
 for o in list(s.objects):b.data.objects.remove(o,do_unlink=True)
def group(f,rot,off):
 old=set(s.objects);f()
 q=Euler(rot).to_matrix().to_4x4()
 for ob in set(s.objects)-old:
  ob.location=q@ob.location+Vector(off);ob.rotation_euler=(q@ob.rotation_euler.to_matrix().to_4x4()).to_euler()
def shoot(tag,x,y,z,t,scale):
 studio();camera(x,y,z,t,scale);s.cycles.samples=21
 save(tag,680,484)
 clear()
titan=mat('graphite titanium',(.28,.3,.33),.8,.325)
def handset(ma):
 slab(0,0,0,3.6,7.38,.41,.65,steel,.063)
 slab(0,0,.198,3.55,7.35,.063,.64,ma,.018)
 slab(-.47,2.36,.279,2.27,2.28,.17,.47,ma,.04)
 for x,y in [(-1.01,2.88),(-1.01,1.87),(-.015,2.39)]:lenses(x,y,.4,.48)
 disc(.078,3.139,.379,.134,.04,white);disc(.097,1.681,.382,.18,.05,black)
 for yy in [.17,1.04,2.13]:
  u=slab(-1.818,yy,0,.19,.68,.07,.09,steel);u.rotation_euler.y=pi/2
group(lambda:handset(titan),(1.47,.05,-.26),(-1.06,.01,.0))
group(lambda:handset(grey),(1.49,.08,-.54),(1.39,-1.9,-.73))
shoot('phones',-1,-15,4.2,(0,-.6,1.75),8.74)
def display():
 slab(0,0,0,8.57,5.56,.159,.21,silver,.05)
 slab(0,0,.088,8.508,5.515,.048,.198,ink)
 slab(0,0,.119,8.22,5.143,.016,.126,glass)
 disc(0,2.665,.134,.044,.01,lens)
slab(0,0,.003,8.62,5.68,.286,.24,silver,.079)
slab(0,0,.15,8.57,5.65,.028,.227,titan)
slab(0,.833,.17,7.344,3.28,.037,.119,black)
for i in range(6):
 for j in range(15):
  if i==0 and j in range(5,10):continue
  slab((j-7)*.484,.858+(i-2.5)*.534,.205,2.84 if (j==4 and i==0) else .454,.463,.067,.07,grey if i else black,.022,3).location.x=-.22 if (j==4 and i==0) else (j-7)*.484
slab(0,-1.808,.172,3.313,1.797,.008,.1,steel,.002)
slab(0,-1.808,.179,3.268,1.756,.01,.084,titan,.002)
group(display,(1.78,0,0),(0,3.236,2.86))
for i in range(2):port((i-.5)*.7,-2.844,0,.413,.048,black)
shoot('laptops',7.2,-14,7.4,(0,1,2.38),11.55)
def tab():
 slab(0,0,.02,5.54,7.91,.263,.397,silver,.055)
 slab(0,0,.158,5.495,7.87,.017,.37,titan)
 slab(-1.97,3.147,.226,1.09,1.11,.148,.266,grey)
 lenses(-2.09,3.29,.329,.358)
 disc(-1.7,2.89,.332,.109,.03,white)
 for k in [-1.2,1.2]:
  for i in range(11):disc(k+(i-5)*.113,3.959,.022,.031,.01,ink,(pi/2,0,0))
 disc(2.923,.045,.04,.126,6.834,white,(pi/2,0,0))
 disc(2.923,3.454,.04,.126,.025,silver,(pi/2,0,0))
group(tab,(1.39,.02,-.612),(.0,0,0))
shoot('tablets',-1.49,-14,5,(0,0,1.64),8.63)
# An oversized microcontroller
slab(0,0,0,4.36,4.36,.456,.152,black,.064)
slab(0,0,.247,3.962,3.962,.047,.101,grey)
slab(0,0,.289,3.75,3.75,.037,.095,black)
disc(-1.46,-1.47,.31,.113,.011,steel)
for i in range(4):
 def legs():
  for k in range(14):
   x=(k-6.5)*.286
   for y,z,t in [(-2.317,0,.071),(-2.679,-.32,.069)]:slab(x,y,z,.154,.38,t,.016,silver,.011,2)
   slab(x,-2.5,-.16,.151,.07,.354,.019,silver,.01,2)
 group(legs,(0,0,i*pi/2),(0,0,0))
text=b.data.curves.new('ATS mark',type='FONT');text.body='ATS';text.align_x='CENTER';text.align_y='CENTER';text.size=1.19;text.shear=.215;text.extrude=.002;text.materials.append(steel);t=b.data.objects.new('etch',text);s.collection.objects.link(t);t.location=(0,.052,.31)
shoot('electronics',6,-9,10,(0,0,.04),9.25)
