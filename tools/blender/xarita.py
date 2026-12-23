"""Yurish xaritasi: xarita_gen.py natijasini 3D qilib chizadi. ./r.sh xarita [prev]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
import numpy as np, time
prev='prev' in sys.argv; t0=time.time(); O=OUT+'/x'; W,H=3000,1760; PX=50; EL=math.radians(50); SE=math.sin(EL); MX,MT=90,210; ST=3.0
reset(20 if prev else 72,sun=4.4,amb=1.05); s=bpy.context.scene; s.render.film_transparent=False
bpy.data.objects['sun'].rotation_euler=Vector((1.0,-.42,-1.05)).to_track_quat('-Z','Y').to_euler(); bpy.data.lights['sun'].angle=.05
gx=lambda u:(u-W/2)/PX; gy=lambda v:-(v-H/2)/PX/SE
h=np.load(O+'/h.npy'); nv,nu=h.shape; X,Y=np.meshgrid(gx(np.arange(nu)*ST-MX),gy(np.arange(nv)*ST-MT)); co=np.stack([X,Y,h],-1).reshape(-1,3).astype('f4')
i=np.arange(nu*nv).reshape(nv,nu); q=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1)
me=bpy.data.meshes.new('yer'); me.vertices.add(nu*nv); me.vertices.foreach_set('co',co.ravel()); me.loops.add(len(q)); me.loops.foreach_set('vertex_index',q.astype('i4')); n=len(q)//4; me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(n,bool)); me.update(calc_edges=True)
uv=me.uv_layers.new(); U=np.tile(np.linspace(0,1,nu),(nv,1)); V=np.tile(np.linspace(1,0,nv)[:,None],(1,nu)); uv.data.foreach_set('uv',np.stack([U,V],-1).reshape(-1,2)[q].astype('f4').ravel())
m=bpy.data.materials.new('yer'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.92; b.inputs['Specular IOR Level'].default_value=.12
im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(O+'/rang.png'); im.interpolation='Cubic'; g=N.new('ShaderNodeNewGeometry')
ao=add_ao(m,im.outputs[0],dist=.5,dark=.5); L.new(ao,b.inputs['Base Color'])
t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=7; t.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],t.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.08; L.new(t.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
obj('yer',me,m)
def join(fn):
    bf=set(bpy.data.objects); fn(); os_=[o for o in bpy.data.objects if o not in bf]; bpy.context.view_layer.update()
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o.hide_render=True; o.select_set(False); return o.data
def uy(k):
    mm=[M.mud(),M.mudb(),M.plast()][k%3]; box(0,0,0,.9,.7,.5,mm,top=.94,bev=.03); box(0,0,.48,.98,.78,.07,M.mudd(),bev=.02); box(-.1,-.36,0,.2,.04,.32,M.wood(),bev=0)
    if k%2: dome(.12,0,.52,.27,[M.turq(),M.mudb()][k//2%2],finial=False)
    box(.62,.15,0,.4,.45,.34,mm,top=.94,bev=.02); ball(-.65,-.2,.2,.24,M.leaf(),rough=.4,sub=2)
def otov():
    lathe(0,0,0,[(.5,0),(.52,.36),(.48,.4),(.3,.6),(.1,.7)],M.felt(),20); lathe(0,0,.26,[(.525,0),(.52,.1)],M.red(),20); box(0,-.5,0,.2,.05,.3,M.wood(),bev=0); lathe(0,0,.68,[(.12,0),(.04,.05)],M.wood(),12)
def tuya():
    f=mat('tuya','c08a4a','a87238',bump=.2)
    ball(0,0,.62,.3,f,sx=1.35,sy=.75,sz=.8,sub=2); ball(-.14,0,.86,.13,f,sz=1.2,sub=2); ball(.16,0,.86,.13,f,sz=1.2,sub=2); box(0,0,.62,.26,.52,.24,M.red(),bev=.03)
    rod((.34,0,.62),(.56,0,1.0),.07,f,.055); ball(.63,0,1.04,.09,f,sx=1.5,sub=2)
    for x in (-.24,.24):
        for y in (-.12,.12): rod((x,y,0),(x,y,.5),.04,f)
def qayiq():
    lathe(0,0,0,[(.12,0),(.3,.1),(.36,.2),(.3,.2),(.2,.1)],M.wood(),20,sq=.42).scale=(1.6,1,1); rod((0,0,.1),(0,0,1.15),.03,M.wood())
    a=bpy.data.meshes.new('yel'); a.from_pydata([(.02,0,.35),(.62,-.12,.4),(.02,0,1.12),(-.05,0,.35),(-.4,-.08,.42),(-.05,0,.95)],[],[(0,1,2),(3,5,4)]); obj('yel',a,M.white()).modifiers.new('s','SOLIDIFY').thickness=.015
P={k:[join(lambda i=i:tree(0,0,0,1,k,i+3)) for i in range(4)] for k in ('archa','chinor','terak','meva')}
P['buta']=[join(lambda i=i:[ball(.2*j-.2,.12*(j%2),.12,.2,mat('saks','8f9a4a','6b7534',bump=.5),sz=.8,rough=.6,seed=i*5+j,sub=2) for j in range(3)]) for i in range(3)]
P['tosh']=[join(lambda i=i:[ball(.3*j-.3,.2*(j%2),.1,.25+.05*j,M.rock(),sz=.8,rough=.55,seed=i*7+j,sub=2) for j in range(3)]) for i in range(3)]
P['uy']=[join(lambda i=i:uy(i)) for i in range(4)]; P['otov']=[join(otov)]; P['tuya']=[join(tuya)]; P['qayiq']=[join(qayiq)]
SC=dict(archa=.42,chinor=.34,terak=.33,meva=.36,buta=.5,tosh=.5,uy=.5,otov=.75,tuya=.62,qayiq=.85); J=json.load(open(O+'/joy.json')); r=random.Random(4); bags={'tuya':0}
for k,u,v,z,sc in J['it']:
    o=bpy.data.objects.new(k,r.choice(P[k])); s.collection.objects.link(o); q_=SC[k]*sc; o.scale=(q_,)*3; o.location=(gx(u),gy(v),z-(.03 if k!='qayiq' else .04)); o.rotation_euler[2]=r.random()*6.28 if k not in ('uy','tuya','qayiq','otov') else (r.uniform(-.5,.5) if k!='tuya' else math.pi+r.uniform(-.1,.1))
for x0,y0,x1,y1 in J['br']:
    a,c=Vector((gx(x0),gy(y0),0)),Vector((gx(x1),gy(y1),0)); d=c-a; l=d.length+.25; mid=(a+c)/2; an=math.atan2(d.y,d.x); box(mid.x,mid.y,.05,l,.34,.07,M.woodl(),bev=.01,rot=an)
    for sgn in (-1,1): ox,oy=-math.sin(an)*.17*sgn,math.cos(an)*.17*sgn; box(mid.x+ox,mid.y+oy,.1,l,.04,.09,M.wood(),bev=.005,rot=an)
cam=s.camera; cam.data.ortho_scale=W/PX; cam.rotation_euler=(math.pi/2-EL,0,0); cam.location=Vector((0,-math.cos(EL),math.sin(EL)))*80; cam.data.clip_end=300
k=.5 if prev else 1; s.render.resolution_x=int(W*k); s.render.resolution_y=int(H*k); s.render.resolution_percentage=100
render(O+('/prev.png' if prev else '/xarita.png')); print('OK xarita',round(time.time()-t0,1))
