import sys,os
sys.path.insert(0,os.getcwd())
from model import *
def wallpaper():
 a=b.data.materials['OLED'];nodes=a.node_tree.nodes;links=a.node_tree.links
 p=nodes.get("Principled BSDF");p.inputs['Roughness'].default_value=.138;p.inputs['Metallic'].default_value=.045
 p.inputs['Specular IOR Level'].default_value=.185
 def math(op,*args):
  q=nodes.new('ShaderNodeMath');q.operation=op
  for i,arg in enumerate(args):
   if isinstance(arg,(float,int)):q.inputs[i].default_value=arg
   else:links.new(arg,q.inputs[i])
  return q.outputs[0]
 vec=nodes.new('ShaderNodeTexCoord');sep=nodes.new('ShaderNodeSeparateXYZ');links.new(vec.outputs['Generated'],sep.inputs[0]);x,y=sep.outputs[:2]
 f=math('ADD',math('MULTIPLY',y,2.28),math('MULTIPLY',x,-.5))
 d=math('ADD',math('MULTIPLY',math('SINE',math('ADD',math('MULTIPLY',x,4.3),.45)),.38),f)
 def ramp(value, colors):
  r=nodes.new('ShaderNodeValToRGB');r.color_ramp.elements.remove(r.color_ramp.elements[1]);links.new(value,r.inputs[0])
  for i,(stop,c) in enumerate(colors):
   item=r.color_ramp.elements.new(stop) if i else r.color_ramp.elements[0];item.position=stop;item.color=(*c,1)
  return r.outputs[0]
 k=(.002,.003,.005);u=(.024,.01,.007)
 color=ramp(math('MULTIPLY',d,.479),[(0,k),(.19,k),(.247,(.06,.013,.001)),(.296,(.88,.266,.002)),(.307,(2.9,1.74,.017)),(.31,u),(.32,k),(.411,(.07,.02,.001)),(.457,(1.5,.5,.005)),(.476,(3.1,1.9,.025)),(.479,k),(.53,k),(.58,(.12,.028,.002)),(.609,(.85,.295,.001)),(.612,k),(.99,k)])
 links.new(color,p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=1.2
phone();studio();camera(10,-7.4,10.4,(0,0,1.73),10.7)
light(-10,5.3,9.67,75,2.2,11,(.81,.89,1))
wallpaper()
if '--final' in sys.argv:
 s.cycles.samples=52;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.025;save('hero',1680,1540)
else:save('art',840,770)
