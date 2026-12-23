import bpy, bmesh, math, os, random, json, sys
from mathutils import Vector, Matrix
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEX=os.path.join(ROOT,'tools','tex'); OUT=os.path.join(ROOT,'tools','out')
PXU=128/math.sqrt(2)         # 1 katak = 128px (2x)
def lin(h):
    if isinstance(h,str):
        h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    else: c=list(h)
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def reset(samples=64,sun=4.2,amb=1.0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    s=bpy.context.scene; s.render.engine='CYCLES'
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for d in p.devices: d.use=(d.type=='OPTIX')
    s.cycles.device='GPU'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.denoising_use_gpu=True
    s.cycles.max_bounces=5; s.cycles.use_adaptive_sampling=True
    s.render.film_transparent=True; s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    s.render.use_persistent_data=True
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.62,.74,1,1); bg.inputs[1].default_value=.62*amb
    l=bpy.data.lights.new('sun','SUN'); l.energy=sun; l.angle=.03; l.color=(1,.9,.74)
    o=bpy.data.objects.new('sun',l); s.collection.objects.link(o)
    o.rotation_euler=Vector((-1.0,-.30,-1.25)).to_track_quat('-Z','Y').to_euler()
    l=bpy.data.lights.new('fill','SUN'); l.energy=sun*.13; l.angle=1; l.color=(.75,.85,1); l.use_shadow=False
    o=bpy.data.objects.new('fill',l); s.collection.objects.link(o)
    o.rotation_euler=Vector((-.2,-1,-.5)).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('cam'); c.type='ORTHO'; o=bpy.data.objects.new('cam',c); s.collection.objects.link(o); s.camera=o
    return s
CAMDIR=Vector((math.cos(math.radians(30))/math.sqrt(2),math.cos(math.radians(30))/math.sqrt(2),.5))
RIGHT=Vector((-1,1,0)).normalized(); UP=CAMDIR.cross(RIGHT).normalized()
def camera(w,h,anchor_y,scale=1.0,target=Vector((0,0,0))):
    """anchor_y: target nuqtasining rasm tepasidan masofasi (px)"""
    s=bpy.context.scene; s.render.resolution_x=int(w); s.render.resolution_y=int(h); s.render.resolution_percentage=100
    cam=s.camera; cam.data.ortho_scale=max(w,h)/(PXU*scale)
    q=(-CAMDIR).to_track_quat('-Z','Y')
    cam.rotation_euler=q.to_euler()
    cam.location=target+UP*((anchor_y-h/2)/(PXU*scale))+CAMDIR*60; cam.data.clip_end=400
def catcher(size=60):
    bpy.ops.mesh.primitive_plane_add(size=size); o=bpy.context.object; o.is_shadow_catcher=True; o.name='catcher'
    return o
def render(path):
    bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
# ---------------- materiallar
MATS={}
def mat(name,col,col2=None,rough=.85,nscale=3,bump=.25,bscale=14,metal=0,ao=True,emit=0,spec=.3):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    geo=n.new('ShaderNodeNewGeometry'); c1=lin(col); c2=lin(col2) if col2 else tuple(x*.72 for x in c1[:3])+(1,)
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=nscale; nz.inputs['Detail'].default_value=5; L.new(geo.outputs['Position'],nz.inputs['Vector'])
    r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.35; r.inputs[2].default_value=.65; L.new(nz.outputs[0],r.inputs[0])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=c1; mx.inputs[7].default_value=c2; L.new(r.outputs[0],mx.inputs[0])
    out=mx.outputs[2]
    if ao: out=add_ao(m,out)
    L.new(out,b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value=c1; b.inputs['Emission Strength'].default_value=emit
    if bump:
        nb=n.new('ShaderNodeTexNoise'); nb.inputs['Scale'].default_value=bscale; nb.inputs['Detail'].default_value=6; L.new(geo.outputs['Position'],nb.inputs['Vector'])
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump*.5; bp.inputs['Distance'].default_value=.06; L.new(nb.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    MATS[name]=m; return m
def add_ao(m,out,dist=.22,dark=.38):
    n=m.node_tree.nodes; L=m.node_tree.links
    a=n.new('ShaderNodeAmbientOcclusion'); a.samples=6; a.inputs['Distance'].default_value=dist
    r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.25; r.inputs[2].default_value=.9; r.inputs[3].default_value=dark; r.inputs[4].default_value=1
    L.new(a.outputs['AO'],r.inputs[0])
    mu=n.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1
    L.new(out,mu.inputs[6]); L.new(r.outputs[0],mu.inputs[7])
    # bo'yalgan qirra: qavariq burchaklar yorug', pastki qismlar to'qroq (qo'lda chizilgandek)
    g=n.new('ShaderNodeNewGeometry'); bv=n.new('ShaderNodeBevel'); bv.samples=6; bv.inputs['Radius'].default_value=.032; dt=n.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L.new(bv.outputs[0],dt.inputs[0]); L.new(g.outputs['Normal'],dt.inputs[1])
    e=n.new('ShaderNodeMapRange'); e.inputs[1].default_value=.992; e.inputs[2].default_value=.86; e.inputs[3].default_value=0; e.inputs[4].default_value=1; L.new(dt.outputs['Value'],e.inputs[0])
    k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; L.new(e.outputs[0],k.inputs[0]); a2=n.new('ShaderNodeMapRange'); a2.inputs[1].default_value=.55; a2.inputs[2].default_value=.8; a2.inputs[3].default_value=0; a2.inputs[4].default_value=.62; L.new(a.outputs['AO'],a2.inputs[0]); L.new(a2.outputs[0],k.inputs[1])
    li=n.new('ShaderNodeMix'); li.data_type='RGBA'; li.blend_type='SCREEN'; L.new(k.outputs[0],li.inputs[0]); L.new(mu.outputs[2],li.inputs[6]); li.inputs[7].default_value=(.62,.50,.34,1)
    sz=n.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],sz.inputs[0]); zr=n.new('ShaderNodeMapRange'); zr.inputs[1].default_value=0; zr.inputs[2].default_value=1.5; zr.inputs[3].default_value=.84; zr.inputs[4].default_value=1.06; L.new(sz.outputs[2],zr.inputs[0])
    gm=n.new('ShaderNodeMix'); gm.data_type='RGBA'; gm.blend_type='MULTIPLY'; gm.inputs[0].default_value=1; L.new(li.outputs[2],gm.inputs[6]); L.new(zr.outputs[0],gm.inputs[7]); return gm.outputs[2]
def sc3(s):
    return (s[0],s[1],1) if isinstance(s,tuple) else (s,s,1)
def wallvec(m,scale,proj):
    n=m.node_tree.nodes; L=m.node_tree.links
    if proj=='uv':
        uv=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sc3(scale); L.new(uv.outputs['UV'],mp.inputs[0]); return mp.outputs[0]
    g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); c=n.new('ShaderNodeCombineXYZ')
    if proj=='wall':
        a=n.new('ShaderNodeMath'); L.new(s.outputs[0],a.inputs[0]); L.new(s.outputs[1],a.inputs[1]); L.new(a.outputs[0],c.inputs[0]); L.new(s.outputs[2],c.inputs[1])
    else: L.new(s.outputs[0],c.inputs[0]); L.new(s.outputs[1],c.inputs[1])
    mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sc3(scale); L.new(c.outputs[0],mp.inputs[0]); return mp.outputs[0]
def brick(name,c1,c2,mortar,scale=5,proj='wall',rough=.9):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.2
    t=n.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value=lin(c1); t.inputs['Color2'].default_value=lin(c2); t.inputs['Mortar'].default_value=lin(mortar)
    t.inputs['Scale'].default_value=scale; t.inputs['Mortar Size'].default_value=.018; t.inputs['Bias'].default_value=-.2
    L.new(wallvec(m,1,proj),t.inputs['Vector'])
    g=n.new('ShaderNodeNewGeometry'); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],nz.inputs['Vector'])
    r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.35; r.inputs[2].default_value=.7; r.inputs[3].default_value=1.08; r.inputs[4].default_value=.72; L.new(nz.outputs[0],r.inputs[0])
    mu=n.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; L.new(t.outputs[0],mu.inputs[6]); L.new(r.outputs[0],mu.inputs[7])
    L.new(add_ao(m,mu.outputs[2]),b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.03; bp.invert=True; L.new(t.outputs[1],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    MATS[name]=m; return m
def img(name,file,scale=1,proj='wall',rough=.25,spec=.5,ao=True):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec
    t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.join(TEX,file+'.png'),check_existing=True); L.new(wallvec(m,scale,proj),t.inputs[0])
    out=t.outputs[0]
    if ao: out=add_ao(m,out,.2,.45)
    L.new(out,b.inputs['Base Color']); MATS[name]=m; return m
class M:
    """nomlangan tayyor materiallar"""
    mud=lambda:mat('mud','e6b878','d29f5e',nscale=2.2,bump=.35)
    mudd=lambda:mat('mudd','c08a50','a4713a',nscale=2.2,bump=.35)
    mudb=lambda:brick('mudb','ecc286','dcaa68','b07e44',4.2)
    brk=lambda:brick('brk','f0ba72','de9c50','fbe4b4',6)
    brk2=lambda:brick('brk2','d9803e','c0662e','f0c884',6)
    stone=lambda:brick('stone','cfd0cc','b0b4b6','7c8086',2.6)
    pave=lambda:brick('pave','ead6a8','d8bd88','a88c5c',3.2,'floor')
    dirt=lambda:mat('dirt','d6a868','c08f50',nscale=3,bump=.4)
    plast=lambda:mat('plast','f2e2c0','e2c99c',nscale=2.5,bump=.15)
    wood=lambda:mat('wood','96582a','74401c',nscale=6,bump=.4,bscale=20,rough=.7)
    woodl=lambda:mat('woodl','c8893f','a86c2c',nscale=6,bump=.4,bscale=20,rough=.7)
    dark=lambda:mat('dark','2a1a12',bump=0,ao=False)
    turq=lambda:mat('turq','14b4c0','0a90b4',nscale=5,bump=.05,rough=.22,spec=.6)
    blue=lambda:mat('blue','1c58c0','143f9c',nscale=5,bump=.05,rough=.22,spec=.6)
    white=lambda:mat('white','f4f0e4','ddd5c0',bump=.08)
    gold=lambda:mat('gold','ffc53d','e8951c',metal=.55,rough=.28,bump=.02,spec=.6)
    iron=lambda:mat('iron','6d737c','4a4f58',metal=.6,rough=.4,bump=.1)
    bronze=lambda:mat('bronze','c98a3c','8f5a24',metal=.6,rough=.33,bump=.08)
    rope=lambda:mat('rope','cfae74','a5834c',bump=.4,bscale=40)
    straw=lambda:mat('straw','f0c64c','d09a2a',nscale=9,bump=.5,bscale=30)
    leaf=lambda:mat('leaf','84b830','559022',nscale=3.5,bump=.6,bscale=16,rough=.75)
    leafd=lambda:mat('leafd','5c9c30','347026',nscale=3.5,bump=.6,bscale=16,rough=.75)
    grass=lambda:mat('grass','8fb040','6f9430',nscale=3,bump=.5,bscale=18)
    water=lambda:mat('water','2fb0c0','1c86a8',nscale=2.5,bump=.12,bscale=6,rough=.06,spec=.8)
    felt=lambda:mat('felt','fbf2dc','e6d6b0',nscale=2.5,bump=.25)
    red=lambda:mat('red','d42a2e','a81c2a',bump=.12)
    fire=lambda:mat('fire','ff9a2a','ff5a10',bump=0,ao=False,emit=2.5)
    rock=lambda:mat('rock','b3a48c','85775f',nscale=2,bump=.6,bscale=6)
    skin=lambda:mat('skin','eab184','da9868',bump=0,rough=.6)
# ---------------- shakllar
def obj(name,me,m,smooth=False,bev=0,seg=2):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'
    return o
def box(x,y,z,sx,sy,sz,m,top=1.0,bev=.02,rot=0,topy=None):
    """z - osti; top - tepasining torayishi"""
    ty=top if topy is None else topy
    v=[(-.5*sx,-.5*sy,0),(.5*sx,-.5*sy,0),(.5*sx,.5*sy,0),(-.5*sx,.5*sy,0)]; v+=[(a*top,b*ty,sz) for a,b,_ in v]
    f=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=bpy.data.meshes.new('box'); me.from_pydata(v,[],f)
    uv=me.uv_layers.new()
    for p in me.polygons:
        for li,c in zip(p.loop_indices,((0,0),(1,0),(1,1),(0,1))): uv.data[li].uv=c
    o=obj('box',me,m,bev=min(bev,sx*.3,sy*.3,sz*.3)); o.location=(x,y,z); o.rotation_euler[2]=rot; return o
def lathe(x,y,z,prof,m,seg=32,ribs=0,ribd=.06,smooth=True,sq=1.0):
    """prof: [(r,z)...] pastdan tepaga; ribs - qovurg'ali gumbaz"""
    if ribs: seg=ribs*6
    vs=[];fs=[];n=len(prof)
    for r,h in prof:
        for i in range(seg):
            a=2*math.pi*i/seg; k=1
            if ribs: k=1-ribd+ribd*abs(math.sin(a*ribs/2))**.6*1.6
            vs.append((r*k*math.cos(a),r*k*math.sin(a)*sq,h))
    for j in range(n-1):
        for i in range(seg): fs.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    me=bpy.data.meshes.new('lathe'); 
    if prof[-1][0]>.001: fs.append(tuple((n-1)*seg+i for i in range(seg)))
    if prof[0][0]>.001: fs.append(tuple(reversed(range(seg))))
    me.from_pydata(vs,[],fs); uv=me.uv_layers.new(); Lm=max(1e-6,prof[-1][1]-prof[0][1])
    for p in me.polygons:
        us=[(me.loops[li].vertex_index%seg)/seg for li in p.loop_indices]; wrap=max(us)-min(us)>.5
        for li,u in zip(p.loop_indices,us):
            vi=me.loops[li].vertex_index; uv.data[li].uv=((u+1 if wrap and u<.5 else u),(prof[vi//seg][1]-prof[0][1])/Lm)
    o=obj('lathe',me,m,smooth=smooth); o.location=(x,y,z)
    if smooth:
        e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(38)
    return o
def cyl(x,y,z,r,h,m,r2=None,seg=20,bev=0): 
    r2=r if r2 is None else r2
    return lathe(x,y,z,[(r,0),(r2,h)],m,seg)
def rod(a,b,r,m,r2=None,seg=8):
    a=Vector(a);b=Vector(b); o=lathe(0,0,0,[(r,0),(r2 or r,(b-a).length)],m,seg); o.matrix_world=Matrix.Translation(a)@(b-a).to_track_quat('Z','Y').to_matrix().to_4x4(); return o
def ball(x,y,z,r,m,sx=1,sy=1,sz=1,sub=3,rough=0,seed=0):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); rnd=random.Random(seed)
    if rough:
        off=Vector((rnd.random()*50,rnd.random()*50,rnd.random()*50)); from mathutils import noise
        for v in bm.verts: v.co*=1+rough*noise.noise(v.co/r*1.6+off)+rough*.5*noise.noise(v.co/r*4+off)
    me=bpy.data.meshes.new('ball'); bm.to_mesh(me); bm.free(); o=obj('ball',me,m,smooth=True); o.location=(x,y,z); o.scale=(sx,sy,sz); return o
FACE={'x':Matrix(((0,0,1),(1,0,0),(0,1,0))),'y':Matrix(((-1,0,0),(0,0,1),(0,1,0))),'-x':Matrix(((0,0,-1),(-1,0,0),(0,1,0))),'-y':Matrix(((1,0,0),(0,0,-1),(0,1,0)))}
def archpts(a,s,k=.55,n=10):
    """nayzasimon ravoq: yarim kengligi a, ustun balandligi s"""
    c=a*k; R=a+c; t1=math.acos(c/R); L=[(c-R*math.cos(t1*i/n),s+R*math.sin(t1*i/n)) for i in range(n+1)]
    return [(-a,0)]+L+[(-x,y) for x,y in reversed(L[:-1])]+[(a,0)]
def shape(x,y,z,face,outer,holes,d,m,bev=.012):
    cu=bpy.data.curves.new('sh','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=d/2; cu.bevel_depth=bev; cu.bevel_resolution=1
    for pts in [outer]+holes:
        s=cu.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,pts): p.co=(q[0],q[1],0,1)
    o=bpy.data.objects.new('sh',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m)
    o.matrix_world=Matrix.Translation((x,y,z))@FACE[face].to_4x4(); return o
def offs(face,d):
    return {'x':(d,0),'y':(0,d),'-x':(-d,0),'-y':(0,-d)}[face]
def rect(w,h,y0=0): return [(-w/2,y0),(-w/2,h),(w/2,h),(w/2,y0)]
def archdoor(x,y,z,face,w,h,m,frame,d=.05):
    """devorga yopishgan ravoqli eshik/deraza"""
    a=w/2; s=max(.02,h-a*1.45); dx,dy=offs(face,d*.25)
    shape(x+dx,y+dy,z,face,archpts(a,s),[],d*.4,m,0); fr=archpts(a*1.28,s+a*.04); 
    dx,dy=offs(face,d*.5); shape(x+dx,y+dy,z,face,fr,[[(p[0],max(p[1],0.002)) for p in archpts(a,s)]],d,frame,.006)
def pishtoq(x,y,z,face,w,h,d,mbody,mtile,mback,mframe,gold=None):
    """portal: ravoqli peshtoq"""
    a=w*.29; ah=h*.74; s=ah-a*1.38
    shape(x,y,z,face,rect(w,h),[archpts(a,s)],d,mbody,.015)
    dx,dy=offs(face,-d*.42); shape(x+dx,y+dy,z,face,rect(w*.8,h*.92),[],d*.12,mback,0)
    dx,dy=offs(face,d*.5+.02); shape(x+dx,y+dy,z,face,rect(w*.93,h*.96,.02),[[(p[0]*1.13,p[1]*1.03+.001) for p in archpts(a,s)]],.035,mframe,.006)
    dx,dy=offs(face,d*.5+.045); shape(x+dx,y+dy,z,face,rect(w*.82,h*.92,.03),[[(p[0]*1.2,p[1]*1.05+.002) for p in archpts(a,s)]],.03,mtile,.004)
    dx,dy=offs(face,-d*.33); archdoor(x+dx,y+dy,z,face,a*.95,ah*.5,M.wood(),M.white())
def dome(x,y,z,r,m,ribs=0,drum=None,drumh=.0,h=1.18,finial=True):
    if drumh:
        cyl(x,y,z,r*.96,drumh,drum,seg=32); lathe(x,y,z+drumh-.03,[(r*.98,0),(r*1.05,.03),(r*1.05,.06),(r*.98,.08)],M.white(),32)
    p=[]; 
    for i in range(15):
        t=i/14; ang=t*math.pi/2; rr=r*(math.cos(ang)**.82)*(1+.05*math.sin(math.pi*min(1,t*2.2))); zz=r*h*(math.sin(ang)*.9+.1*t**3)
        p.append((max(rr,.0005),zz))
    o=lathe(x,y,z+drumh+.03,p,m,40,ribs=ribs,ribd=.09)
    if finial:
        t=z+drumh+r*h; k=max(.6,min(1.3,r)); lathe(x,y,t,[(.02*k,0),(.055*k,.05*k),(.02*k,.1*k),(.04*k,.14*k),(.012*k,.19*k),(.001,.3*k)],M.gold(),12)
    return o
def kungura(x0,y0,x1,y1,z,m,w=.16,h=.17,t=.1,gap=.1):
    """devor tepasidagi kunguralar"""
    a=Vector((x0,y0));b=Vector((x1,y1)); L=(b-a).length; n=max(1,int(round(L/(w+gap)))); ang=math.atan2((b-a).y,(b-a).x); face_shape=[(-w/2,0),(-w/2,h*.6),(-w*.28,h*.9),(0,h),(w*.28,h*.9),(w/2,h*.6),(w/2,0)]
    for i in range(n):
        p=a+(b-a)*((i+.5)/n); cu=shape(0,0,0,'x',face_shape,[],t,m,.012); cu.matrix_world=Matrix.Translation((p.x,p.y,z))@Matrix.Rotation(ang+math.pi,4,'Z')@FACE['y'].to_4x4()
def bastion(x,y,z,r,h,m,crown=True,cm=None):
    lathe(x,y,z,[(r*1.18,0),(r*1.05,h*.5),(r*.95,h*.86),(r*1.03,h*.9),(r*1.03,h)],m,28)
    if crown:
        n=max(6,int(2*math.pi*r/.25))
        for i in range(n):
            a=2*math.pi*(i+.5)/n; o=box(x+math.cos(a)*r*.94,y+math.sin(a)*r*.94,z+h,.1,.15,.17,cm or m,top=.6,bev=.02,rot=a)
def minaret(x,y,z,r,h,m,band,cap):
    lathe(x,y,z,[(r*1.25,0),(r*1.25,h*.05),(r*1.05,h*.07),(r*.72,h*.82)],m,24)
    for t in (.3,.52,.74): 
        rr=r*(1.05-(t-.07)/.75*.33); lathe(x,y,z+h*t,[(rr*1.04,0),(rr*1.02,h*.055)],band,24)
    lathe(x,y,z+h*.82,[(r*.72,0),(r*1.05,h*.035),(r*1.05,h*.05)],M.white(),24)
    cyl(x,y,z+h*.87,r*.62,h*.075,M.dark(),seg=16)
    for i in range(8):
        a=i*math.pi/4+.2; rod((x+math.cos(a)*r*.86,y+math.sin(a)*r*.86,z+h*.87),(x+math.cos(a)*r*.86,y+math.sin(a)*r*.86,z+h*.945),r*.1,m)
    lathe(x,y,z+h*.945,[(r*.9,0),(r*1.02,h*.015),(r*.9,h*.03)],M.white(),24); dome(x,y,z+h*.97,r*.85,cap,ribs=12)
def flag(x,y,z,h,m,s=1):
    rod((x,y,z),(x,y,z+h),.022*s,M.woodl()); ball(x,y,z+h,.04*s,M.gold(),sub=2)
    n=9; vs=[];fs=[]; L=.55*s;H=.32*s
    for i in range(n):
        t=i/(n-1); w=.045*s*math.sin(t*7)*t**.5; hh=H*(1-.55*t)
        for q in (0,1): vs.append((-t*L*.72+w,t*L*.72+w,h-.05*s-(H-hh)/2-q*hh))
    for i in range(n-1): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('fl'); me.from_pydata(vs,[],fs); uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices: vi=me.loops[li].vertex_index; uv.data[li].uv=((vi//2)/(n-1),1-vi%2)
    o=obj('fl',me,m,smooth=True); o.location=(x,y,z); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012; return o
def sack(x,y,z,s,m=None,fillm=None):
    lathe(x,y,z,[(.1*s,0),(.17*s,.03*s),(.19*s,.13*s),(.15*s,.24*s),(.12*s,.27*s),(.15*s,.31*s)],m or M.rope(),14); 
    ball(x,y,z+.29*s,.12*s,fillm or M.straw(),sz=.55,sub=2)
def jar(x,y,z,s,m):
    lathe(x,y,z,[(.09*s,0),(.19*s,.14*s),(.2*s,.26*s),(.1*s,.42*s),(.09*s,.47*s),(.125*s,.52*s)],m,18)
def crate(x,y,z,s,m=None,rot=0): 
    m=m or M.woodl(); box(x,y,z,s,s,s*.8,m,bev=.02,rot=rot); 
    for q in (.02,.6): box(x,y,z+s*q,s*1.06,s*1.06,s*.12,M.wood(),bev=.01,rot=rot)
def tree(x,y,z,s=1,kind='chinor',seed=0):
    r=random.Random(seed)
    if kind=='terak':
        rod((x,y,z),(x,y,z+.7*s),.06*s,M.wood(),.04*s)
        for i in range(7):
            t=i/6; ball(x+r.uniform(-.05,.05)*s,y+r.uniform(-.05,.05)*s,z+(.55+t*1.75)*s,(.34-.24*abs(t-.25)**1.1)*s,M.leaf() if i%2 else M.leafd(),sz=1.35,rough=.45,seed=seed*9+i)
        return
    if kind=='archa':
        rod((x,y,z),(x,y,z+.4*s),.07*s,M.wood())
        for i in range(4): lathe(x,y,z+(.25+i*.33)*s,[((.48-i*.1)*s,0),((.3-i*.07)*s,.22*s),(.03*s,.55*s)],M.leafd(),11)
        return
    top=Vector((x+r.uniform(-.1,.1)*s,y+r.uniform(-.1,.1)*s,z+.85*s)); rod((x,y,z),top,.12*s,M.wood(),.08*s)
    n=9 if kind!='meva' else 7
    for i in range(n):
        a=i*2.4+r.random(); d=(.44 if i<6 else .15)*s; h=(.95+r.random()*.35+(.35 if i>=6 else 0))*s; p=(x+math.cos(a)*d,y+math.sin(a)*d,z+h)
        rod(top-Vector((0,0,.2*s)),p,.05*s,M.wood(),.02*s); ball(*p,(.34+r.random()*.1)*s,M.leaf() if r.random()<.6 else M.leafd(),sz=.82,rough=.5,seed=seed*31+i)
        if kind=='meva':
            for k in range(5):
                b=r.random()*6.28;q=r.uniform(-.2,.7); ball(p[0]+math.cos(b)*.34*s,p[1]+math.sin(b)*.34*s,p[2]+q*.3*s,.05*s,mat('orik','ff9a2e','f0701c',bump=0),sub=2)
def tufts(pts,name='tuft',c1='5f9a26',c2='a4d048',h=.13,seed=0):
    """maysa tutamlari: bitta to'rda uchburchak yaproqchalar"""
    r=random.Random(seed); v=[];f=[];c=[]; A,B=lin(c1),lin(c2)
    for (x,y,z,s) in pts:
        for k in range(5):
            a=r.random()*6.28; l=h*s*r.uniform(.6,1.1); w=.022*s; dx,dy=math.cos(a),math.sin(a); o=len(v); bx,by=x+dx*.03*s,y+dy*.03*s; t=r.uniform(.25,.6)*l
            v+=[(bx-dy*w,by+dx*w,z),(bx+dy*w,by-dx*w,z),(bx+dx*t,by+dy*t,z+l)]; f.append((o,o+1,o+2)); c+=[A,A,B]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); ca=me.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',[q for k in c for q in k])
    if name not in MATS:
        m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.1; a=n.new('ShaderNodeVertexColor'); a.layer_name='c'; m.node_tree.links.new(a.outputs[0],b.inputs['Base Color']); MATS[name]=m
    return obj(name,me,MATS[name])
def flowers(pts,seed=0):
    r=random.Random(seed)
    for (x,y,z,s) in pts:
        m=r.choice([M.white(),mat('fly','ffd83c',bump=0),mat('flr','f0483c',bump=0)])
        lathe(x,y,z+.05*s,[(.012*s,0),(.038*s,.016*s),(.012*s,.026*s)],m,7)
def base(n,m,h=.05,inset=.12,edge=None):
    """to'q yashil maydoncha + ichida supa"""
    r=random.Random(int(n*7)); k=n/2-.05; q=48; pts=[]
    for side in range(4):
        for i in range(q//4*max(1,int(n/2))):
            t=-k+2*k*i/(q//4*max(1,int(n/2))); o=r.uniform(-.045,.03); a,b=[(t,-k-o),(k+o,t),(-t,k+o),(-k-o,-t)][side]; pts.append((a,b,0))
    me=bpy.data.meshes.new('plot'); N=len(pts); me.from_pydata([(a,b,.0) for a,b,_ in pts]+[(a*.985,b*.985,.035) for a,b,_ in pts],[],[tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)])
    obj('plot',me,mat('plot','62a026','4c8a20',nscale=1.6,bump=.3,bscale=16,rough=.95,spec=.05,ao=False))
    e=[]; 
    for i in range(int(26*n)): a=r.uniform(-k,k); w=k-abs(r.gauss(0,.09)); x,y=[(a,w),(w,a),(a,-w),(-w,a)][r.randrange(4)]; e.append((x,y,.03,r.uniform(.7,1.25)))
    tufts(e,'tuft','4c8a1e','96cc3c',seed=int(n)); flowers([p for p in e if r.random()<.07],int(n))
    inset=.46 if n>2 else .30; box(0,0,.02,n-inset,n-inset,h,m,bev=.03)
    if edge:
        k=(n-inset)/2
        for a,b,c,d in ((0,k,2*k,.12),(0,-k,2*k,.12),(k,0,.12,2*k),(-k,0,.12,2*k)): box(a,b,0,c,d,h+.07,edge,bev=.025)
def awning(x,y,z,w,d,h,m,face='x'):
    """bozor soyaboni"""
    n=14; vs=[];fs=[]
    for i in range(n):
        u=i/(n-1)
        for j in range(6):
            v=j/5; sag=-.05*math.sin(math.pi*v); vs.append(((v-.5)*d,(u-.5)*w,h+ (.5-v)*.35+sag+.012*math.sin(u*math.pi*12)*(v)))
    for i in range(n-1):
        for j in range(5): a=i*6+j; fs.append((a,a+1,a+7,a+6))
    me=bpy.data.meshes.new('aw'); me.from_pydata(vs,[],fs); uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices: vi=me.loops[li].vertex_index; uv.data[li].uv=((vi//6)/(n-1),(vi%6)/5)
    o=obj('aw',me,m,smooth=True); o.modifiers.new('s','SOLIDIFY').thickness=.02; o.location=(x,y,z)
    if face=='y': o.rotation_euler[2]=math.pi/2
    ps=[(-d/2,-w/2+.04),(-d/2,w/2-.04),(d/2-.03,-w/2+.04),(d/2-.03,w/2-.04)]
    for i,(a,b) in enumerate(ps):
        if face=='y': a,b=-b,a
        rod((x+a,y+b,z),(x+a,y+b,z+h+(.17 if i<2 else -.17)),.028,M.wood())
def pile(x,y,z,r,m,n=26,s=.05,seed=0,layers=3,sz=1):
    rr=random.Random(seed)
    for l in range(layers):
        k=max(1,int(n*(1-l/layers)**1.3))
        for i in range(k):
            a=i*2.399; d=r*(1-l/layers)*math.sqrt((i+.5)/k); ball(x+math.cos(a)*d,y+math.sin(a)*d,z+s*.7+l*s*1.4,s*(1+rr.uniform(-.1,.1)),m,sub=2,sz=sz)
def column(x,y,z,h,m=None):
    """o'yma ayvon ustuni"""
    m=m or M.woodl(); lathe(x,y,z,[(.07,0),(.075,.06),(.035,.1),(.075,.2),(.06,.32),(.04,h-.12),(.05,h-.08),(.11,h)],m,12)
