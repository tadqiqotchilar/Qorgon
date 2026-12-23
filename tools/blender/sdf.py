"""Raqamli loy: SDF maydonlaridan silliq mesh. Har bo'lak (piece) = shakl + vertex rang + kontur"""
from common import *
import numpy as np
import openvdb
LINE=[.006]; F32=np.float32
def rgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)],F32)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def cmix(a,b,t): t=np.asarray(t)[...,None]; return a*(1-t)+b*t
def cc(h,x): return np.broadcast_to(rgb(h) if isinstance(h,str) else h,x.shape+(3,)).astype(F32)
# ---- shakllar
def sph(x,y,z,cx,cy,cz,r): return np.sqrt((x-cx)**2+(y-cy)**2+(z-cz)**2)-r
def ell(x,y,z,cx,cy,cz,a,b,c):
    p=((x-cx)/a)**2+((y-cy)/b)**2+((z-cz)/c)**2; k0=np.sqrt(p); k1=np.sqrt(((x-cx)/a**2)**2+((y-cy)/b**2)**2+((z-cz)/c**2)**2)+1e-6; return k0*(k0-1)/k1
def cone(x,y,z,a,b,r1,r2=None):
    r2=r1 if r2 is None else r2; ax,ay,az=a; bx,by,bz=b[0]-ax,b[1]-ay,b[2]-az; L=bx*bx+by*by+bz*bz+1e-9
    t=np.clip(((x-ax)*bx+(y-ay)*by+(z-az)*bz)/L,0,1); return np.sqrt((x-ax-t*bx)**2+(y-ay-t*by)**2+(z-az-t*bz)**2)-(r1+(r2-r1)*t)
def chain(x,y,z,pts,k=.01):
    d=None
    for a,b in zip(pts,pts[1:]): q=cone(x,y,z,a[:3],b[:3],a[3],b[3]); d=q if d is None else (smin(d,q,k) if k else np.minimum(d,q))
    return d
def rbox(x,y,z,c,h,r=.005):
    qx,qy,qz=np.abs(x-c[0])-h[0]+r,np.abs(y-c[1])-h[1]+r,np.abs(z-c[2])-h[2]+r
    return np.sqrt(np.maximum(qx,0)**2+np.maximum(qy,0)**2+np.maximum(qz,0)**2)+np.minimum(np.maximum(qx,np.maximum(qy,qz)),0)-r
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k=.004): return -smin(-a,-b,k)
def torus(x,y,z,c,R,r,ey=1.0,rz=None):
    q=np.sqrt((x-c[0])**2+((y-c[1])/ey)**2)-R; return np.sqrt(q*q+((z-c[2])*(1 if rz is None else r/rz))**2)-r
def rot(x,z,cx,cz,a): c,s=math.cos(a),math.sin(a); X=x-cx;Z=z-cz; return cx+c*X-s*Z, cz+s*X+c*Z
# ---- material: vertex rang + metall/g'adirlik atributi, chuqurcha va qirra bo'yog'i
def clay():
    if 'clay' in MATS: return MATS['clay']
    m=bpy.data.materials.new('clay'); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links; b=n['Principled BSDF']
    a=n.new('ShaderNodeAttribute'); a.attribute_name='col'; p=n.new('ShaderNodeAttribute'); p.attribute_name='pbr'; sp=n.new('ShaderNodeSeparateColor'); L.new(p.outputs['Color'],sp.inputs[0])
    ao=n.new('ShaderNodeAmbientOcclusion'); ao.samples=8; ao.only_local=True; ao.inputs['Distance'].default_value=.05
    r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.95; r.inputs[3].default_value=.42; r.inputs[4].default_value=1.06; L.new(ao.outputs['AO'],r.inputs[0])
    g=n.new('ShaderNodeNewGeometry'); pr=n.new('ShaderNodeMapRange'); pr.inputs[1].default_value=.5; pr.inputs[2].default_value=.62; pr.inputs[3].default_value=1; pr.inputs[4].default_value=1.45; L.new(g.outputs['Pointiness'],pr.inputs[0])
    mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(r.outputs[0],mu.inputs[0]); L.new(pr.outputs[0],mu.inputs[1])
    v=n.new('ShaderNodeVectorMath'); v.operation='SCALE'; L.new(a.outputs['Color'],v.inputs[0]); L.new(mu.outputs[0],v.inputs['Scale']); L.new(v.outputs[0],b.inputs['Base Color'])
    L.new(sp.outputs[0],b.inputs['Metallic']); L.new(sp.outputs[1],b.inputs['Roughness']); L.new(sp.outputs[2],b.inputs['Emission Strength']); L.new(a.outputs['Color'],b.inputs['Emission Color']); b.inputs['Specular IOR Level'].default_value=.35
    MATS['clay']=m; return m
def inkm():
    if 'ink' in MATS: return MATS['ink']
    m=bpy.data.materials.new('ink'); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links; o=n['Material Output']; n.remove(n['Principled BSDF'])
    g=n.new('ShaderNodeNewGeometry'); t=n.new('ShaderNodeBsdfTransparent'); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=lin('2a160e'); x=n.new('ShaderNodeMixShader')
    L.new(g.outputs['Backfacing'],x.inputs[0]); L.new(e.outputs[0],x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); MATS['ink']=m; return m
def surf(d,iso):
    g=openvdb.FloatGrid(9.0); g.copyFromArray(d.astype(F32)); p,q=g.convertToQuads(iso); return p,q
def mesh(name,p,q,mt):
    me=bpy.data.meshes.new(name); me.vertices.add(len(p)); me.vertices.foreach_set('co',p.astype(F32).ravel()); me.loops.add(len(q)*4); me.loops.foreach_set('vertex_index',q.astype(np.int32).ravel())
    me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,len(q)*4,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(q),bool)); me.materials.append(mt)
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def piece(f,lo,hi,col,metal=0,rough=.75,emit=0,h=.004,line=None):
    """f(x,y,z)->masofa; col: '#hex' yoki funksiya(x,y,z)->(...,3) yoki (rang,metall,g'adirlik)"""
    ax=[np.arange(a,b+h,h,dtype=F32) for a,b in zip(lo,hi)]; X,Y,Z=np.meshgrid(*ax,indexing='ij'); d=f(X,Y,Z).astype(F32)
    d[0]=d[-1]=9*h; d[:,0]=d[:,-1]=9*h; d[:,:,0]=d[:,:,-1]=9*h
    p,q=surf(d,0.0)
    if not len(p): print('FAIL bo\'sh bo\'lak'); return None
    p=p*h+np.array(lo,F32); x,y,z=p[:,0],p[:,1],p[:,2]
    c=cc(col,x) if isinstance(col,str) else col(x,y,z); 
    if isinstance(c,tuple): c,metal,rough=c
    if q.dtype!=np.int32: q=q.astype(np.int32)
    o=mesh('p',p,q,clay()); me=o.data; s=np.clip(c,0,1); l=np.where(s<=.04045,s/12.92,((s+.055)/1.055)**2.4)
    a=me.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([l,np.ones((len(p),1))],1).astype(F32).ravel())
    pb=np.ones((len(p),4),F32); pb[:,0]=metal; pb[:,1]=rough; pb[:,2]=emit; a=me.color_attributes.new('pbr','FLOAT_COLOR','POINT'); a.data.foreach_set('color',pb.ravel())
    w=LINE[0] if line is None else line
    if w:
        p2,q2=surf(d,float(w)); k=mesh("ink",p2*h+np.array(lo,F32),q2[:,::-1],inkm()); k.visible_shadow=False; k.visible_diffuse=False; k.visible_glossy=False; k.visible_transmission=False
    return o
