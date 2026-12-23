import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from mathutils import noise
import numpy as np
TH={'vodiy':dict(g1='84ac34',g2='719c2c',g3='94b83e',dirt='c8a262',far='668f28',trees=[('terak',4),('meva',3),('chinor',3)],n=330,water='2fa3b4',rock='a59a84'),
    'sahro':dict(g1='dcb26c',g2='cc9e58',g3='e8c682',dirt='c49250',far='d0a25c',trees=[('buta',5),('tosh',3),('terak',1)],n=150,water='3aa6a8',rock='c4a57a'),
    'tog':dict(g1='8aa24c',g2='748c40',g3='9eb05e',dirt='a88e62',far='7c8c50',trees=[('archa',6),('tosh',4),('terak',1)],n=330,water='3f98b8',rock='8f8a80')}
F=20.6
def n2(x,y,s,o=0): return noise.noise((x*s+o,y*s-o,o*.37))
def rdist(x,y):
    """daryo: past-o'ng tomondan oqadi (blender +Y tomon)"""
    return abs(y-(29.5+3.2*math.sin(x*.075+.6)+1.6*n2(x,0,.09,4)))
def road(x,y):
    """darvoza yo'li: +X tomonga"""
    return abs(y-(1.8*math.sin(x*.12)*max(0,(x-F)/20))) if x>F-1 else 99
def main(name,scale):
    P=TH[name]; W,H=int(6144*scale)//2*2,int(3456*scale)//2*2
    reset(40 if scale>.5 else 20,sun=4.3)
    s=bpy.context.scene; s.render.film_transparent=False
    N=400; R=75; xs=np.linspace(-R,R,N); v=[];cols=[]
    def height(x,y):
        d=max(abs(x),abs(y)); o=max(0,min(1,(d-F-2)/9)); h=o*(1.1*(n2(x,y,.07,3)+.15)+.4*n2(x,y,.2,8))*(1.5 if name=='tog' else 1.0)
        if name=='sahro': h+=o*.35*math.sin(x*.5+y*.35+3*n2(x,y,.08,2))
        h=max(h,-.3)
        r=rdist(x,y); 
        if r<4.6: t=max(0,min(1,(4.6-r)/2.2)); t=t*t*(3-2*t); h=h*(1-t)-1.0*t
        q=road(x,y)
        if q<3: h*=min(1,max(0,(q-1)/2))
        return h
    for x in xs:
        for y in xs:
            v.append((x,y,height(x,y)))
            d=max(abs(x),abs(y)); r=rdist(x,y); w=.8*n2(x,y,.6,1)+.5*n2(x,y,1.7,5)
            edge=max(0,1-abs(d-F-.2+w*.7)/1.0); q=max(0,min(1,1.7-road(x,y)+w*.7)); shore=max(0,min(1,(4.2-r)/1.4+w*.3))
            dirt=max(edge*.9,q,shore); far=max(0,min(1,(d-F-2)/8+w*.3)); cols.append((dirt,far,1 if d<F-.3 else 0,1))
    f=[(i*N+j,(i+1)*N+j,(i+1)*N+j+1,i*N+j+1) for i in range(N-1) for j in range(N-1)]
    me=bpy.data.meshes.new('g'); me.from_pydata(v,[],f); ca=me.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.array(cols,dtype=np.float32).ravel())
    m=bpy.data.materials.new('g'); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.1
    g=n.new('ShaderNodeNewGeometry'); a=n.new('ShaderNodeVertexColor'); a.layer_name='c'; sp=n.new('ShaderNodeSeparateColor'); L.new(a.outputs[0],sp.inputs[0])
    def nz(sc,lo,hi,det=6):
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=det; L.new(g.outputs['Position'],t.inputs['Vector']); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; L.new(t.outputs[0],r.inputs[0]); return r.outputs[0]
    def mix(f,c1,c2,mode='MIX'):
        x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mode
        if isinstance(f,(int,float)): x.inputs[0].default_value=f
        else: L.new(f,x.inputs[0])
        for i,c in ((6,c1),(7,c2)):
            if isinstance(c,str): x.inputs[i].default_value=lin(c)
            else: L.new(c,x.inputs[i])
        return x.outputs[2]
    c=mix(nz(.22,.38,.64,3),P['g1'],P['g2']); c=mix(nz(.6,.54,.66,3),c,P['g3']); c=mix(nz(1.9,.60,.64,2),c,P['g2']); c=mix(sp.outputs[1],c,mix(nz(.4,.4,.6),P['far'],P['g2']))
    dirtc=mix(nz(2.2,.4,.62),P['dirt'],'bd9350' if name!='sahro' else 'c89850'); mu=n.new('ShaderNodeMath'); mu.operation='ADD'; k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; L.new(nz(.8,.64,.72,3),k.inputs[0]); k.inputs[1].default_value=.22
    L.new(k.outputs[0],mu.inputs[0]); L.new(sp.outputs[0],mu.inputs[1]); mu.use_clamp=True; c=mix(mu.outputs[0],c,dirtc)
    c=mix(nz(7,.42,.62,3),c,mix(1,c,'ecf0dc','MULTIPLY'))
    L.new(c,b.inputs['Base Color']); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=11; t.inputs['Detail'].default_value=8; L.new(g.outputs['Position'],t.inputs['Vector']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.05; L.new(t.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    obj('g',me,m,smooth=True)
    w=mat('riv',P['water'],'1b7f96',nscale=.5,bump=.18,bscale=3.2,rough=.05,spec=.9,ao=False); box(0,0,-.62,150,150,.02,w,bev=0)
    # maysa tutamlari, gullar, toshchalar
    rg=random.Random(5); tp=[]; nt={'vodiy':5200,'sahro':700,'tog':3600}[name]
    while len(tp)<nt:
        x,y=rg.uniform(-46,46),rg.uniform(-46,46)
        if rdist(x,y)<4.2 or road(x,y)<1.8 or n2(x,y,.3,9)<-.12+.4*rg.random(): continue
        tp.append((x,y,height(x,y)-.01,rg.uniform(.8,1.7)))
    cs={'vodiy':('5c8a20','a2cc46'),'sahro':('a89848','d8cc74'),'tog':('74903a','b8cc70')}[name]; tufts(tp,'gt',*cs,h=.17,seed=3)
    if name!='sahro': flowers([(x+rg.uniform(-.2,.2),y+rg.uniform(-.2,.2),z,1.3*s_) for x,y,z,s_ in tp if rg.random()<(.11 if name=='vodiy' else .05)],4)
    for x,y,z,_ in rg.sample(tp,70 if name=='vodiy' else 150): ball(x+.3,y,z+.03,rg.uniform(.05,.13),mat('rk0',P['rock'],bump=.3,nscale=2),sz=.7,sub=2,rough=.4,seed=int(x*9))
    # daraxt shablonlari
    protos={}; rnd=random.Random(12)
    def proto(kind,i):
        bf=set(bpy.data.objects)
        if kind=='tosh': 
            for k in range(3): ball(rnd.uniform(-.5,.5),rnd.uniform(-.5,.5),.15,rnd.uniform(.3,.8),mat('rk',P['rock'],bump=.6,bscale=6,nscale=2),sz=.8,rough=.55,seed=i*5+k)
        elif kind=='buta': 
            for k in range(3): ball(rnd.uniform(-.25,.25),rnd.uniform(-.25,.25),.15,rnd.uniform(.15,.3),mat('dry','9a9a4a','6f7030',bump=.6) if name=='sahro' else M.leafd(),sz=.8,rough=.6,seed=i*5+k)
        else: tree(0,0,0,{'terak':1.25,'chinor':1.35,'meva':1.0,'archa':1.35}[kind],kind,i+3)
        os_=[o for o in bpy.data.objects if o not in bf]; bpy.context.view_layer.update()
        for o in os_: o.hide_render=True
        return [(o,o.matrix_world.copy()) for o in os_]
    for k,_ in P['trees']: protos[k]=[proto(k,i) for i in range(4)]
    bag=[k for k,w_ in P['trees'] for _ in range(w_)]; placed=0; tries=0
    while placed<P['n'] and tries<9000:
        tries+=1; x,y=rnd.uniform(-60,60),rnd.uniform(-60,60); d=max(abs(x),abs(y))
        if d<F+2.0 or rdist(x,y)<4.4 or road(x,y)<2.4 or abs(x-y)>70 or abs(x+y)>80: continue
        if name=='vodiy' and any(fx-5<x<fx+5.5 and fy-6<y<fy+6 for fx,fy in ((-30,8),(-31,-6),(6,-30),(-10,-31))): continue
        if n2(x,y,.09,7)<-.04+.18*rnd.random(): continue
        k=rnd.choice(bag); q=rnd.uniform(.8,1.3); Mx=Matrix.Translation((x,y,height(x,y)-.05))@Matrix.Rotation(rnd.random()*6.28,4,'Z')@Matrix.Scale(q,4)
        for o,mm in rnd.choice(protos[k]): c2=o.copy(); c2.matrix_world=Mx@mm; c2.hide_render=False; s.collection.objects.link(c2)
        placed+=1
    if name=='vodiy':   # ariq bo'yidagi dalalar
        for (fx,fy,c1) in ((-30,8,'d9b23c'),(-31,-6,'7fae3a'),(6,-30,'e6e2cc'),(-10,-31,'d9b23c')):
            for i in range(12):
                for j in range(9): x,y=fx+i*.62-3.4,fy+j*1.0-4; ball(x,y,height(x,y)+.08,.3,mat('crop'+c1,c1,bump=.8,bscale=20),sz=.8,sy=1.6,sub=2,rough=.4,seed=i*9+j)
    camera(W,H,H/2,.75*scale); s.camera.location+=CAMDIR*60
    s.render.image_settings.color_mode='RGB'; os.makedirs(f'{OUT}/g',exist_ok=True); render(f'{OUT}/g/{name}{"" if scale==1 else "_p"}.png')
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; import time; t0=time.time(); main(a[0],float(a[1])); print('OK',a[0],round(time.time()-t0,1))
