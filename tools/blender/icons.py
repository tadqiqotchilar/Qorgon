import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
import units as U
def coin(x,y,z,r=.16,rx=0,ry=0):
    o=lathe(0,0,0,[(r,0),(r,.045),(r*.86,.05),(r*.84,.04),(r*.4,.04),(r*.36,.055),(.001,.055)],mat('coin','ffd23e','f2a41c',metal=.12,rough=.3,bump=.02,spec=.7),24); o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(ry,4,'Y')
def oltin():
    r=random.Random(2)
    for i in range(46): a=i*2.4; d=.42*math.sqrt(i/46); coin(d*math.cos(a),d*math.sin(a),.32*(1-d/.45)+.02,.15,r.uniform(-.5,.5),r.uniform(-.5,.5))
    coin(.42,.42,.18,.17,-.5,1.0)
def don():
    lathe(0,0,0,[(.26,0),(.4,.08),(.43,.3),(.35,.5),(.28,.55),(.36,.63)],M.rope(),22); ball(0,0,.6,.3,M.straw(),sz=.5)
    for i in range(7): a=i*.9; e=(.16*math.cos(a),.16*math.sin(a)); rod((e[0],e[1],.6),(e[0]*2.4,e[1]*2.4,.98),.016,M.straw()); [ball(e[0]*(1.7+k*.18),e[1]*(1.7+k*.18),.83+k*.05,.045,M.straw(),sub=2,sz=1.5) for k in range(5)]
def lal():
    m=mat('rub','ff2048','c8002c',bump=0,rough=.05,spec=1,ao=False,emit=.25); lathe(0,0,.05,[(.001,0),(.42,.42),(.42,.48),(.26,.66),(.001,.66)],m,8,smooth=False)
def qilichlar():
    for s in (-1,1):
        U.LINE[0]=.006; b=set(bpy.data.objects); U.sword(4); bpy.context.view_layer.update()
        for o in set(bpy.data.objects)-b: o.matrix_world=Matrix.Translation(RIGHT*(.33*s)+Vector((0,0,.05))+CAMDIR*.05*s)@Matrix.Rotation(-math.pi/4 if s>0 else -math.pi/4+math.pi,4,'Z')@Matrix.Rotation(math.radians(-48),4,'Y')@Matrix.Scale(1.62,4)@o.matrix_world
def bolga():
    rod(RIGHT*.32+Vector((0,0,0)),RIGHT*-.18+Vector((0,0,.72)),.05,M.woodl()); o=box(0,0,0,.2,.52,.22,M.iron(),bev=.03); o.matrix_world=Matrix.Translation(RIGHT*-.22+Vector((0,0,.68)))@Matrix.Rotation(-math.pi/4+math.pi/2,4,'Z')@Matrix.Rotation(.6,4,'Y')@Matrix.Rotation(math.pi/2,4,'Z')
def xarita():
    m=mat('perg','f0dba8','d8b878',bump=.1); o=box(0,0,.0,.62,.9,.03,m,bev=.005); 
    for y in (-.47,.47): rod((-.36,y,.05),(.36,y,.05),.07,m); [ball(x,y,.05,.06,M.wood()) for x in (-.4,.4)]
    for i in range(6): box(-.18+i*.07,-.25+i*.09,.03,.05,.05,.012,M.red(),bev=0,rot=.8)
    box(.2,.25,.03,.14,.03,.016,M.red(),bev=0,rot=.8); box(.2,.25,.03,.14,.03,.016,M.red(),bev=0,rot=-.8); lathe(-.18,.2,.03,[(.1,0),(.1,.01)],M.water(),20)
def qalqon():
    U.LINE[0]=.006; bf=set(bpy.data.objects); U.shield(4,'blue',.19); bpy.context.view_layer.update(); q=CAMDIR.to_track_quat('X','Z').to_matrix().to_4x4()
    for o in set(bpy.data.objects)-bf: o.matrix_world=Matrix.Translation((0,0,.4))@q@Matrix.Scale(2.3,4)@o.matrix_world
def yulduz():
    q=CAMDIR.to_track_quat('Z','Y').to_matrix().to_4x4(); pts=[((.46 if i%2==0 else .33)*math.sin(i*math.pi/8),(.46 if i%2==0 else .33)*math.cos(i*math.pi/8)) for i in range(16)]
    o=shape(0,0,0,'x',pts,[],.1,M.gold(),.03); o.matrix_world=Matrix.Translation((0,0,.4))@q
    p2=[(x*.55,y*.55) for x,y in pts]; o=shape(0,0,0,'x',p2,[],.1,M.turq(),.02); o.matrix_world=Matrix.Translation((0,0,.4))@q@Matrix.Translation((0,0,.06))
def sandiq():
    box(0,0,0,.5,.8,.34,M.wood()); lathe(0,-.4,.34,[(.25,0),(.25,.8)],M.woodl(),20).rotation_euler=(-math.pi/2,0,0)
    for y in (-.3,0,.3): box(0,y,0,.53,.07,.36,M.gold(),bev=.01); lathe(0,y-.035,.34,[(.265,0),(.265,.07)],M.gold(),20).rotation_euler=(-math.pi/2,0,0)
    ball(.29,0,.32,.06,M.gold())
def kitob():
    box(0,0,0,.62,.46,.05,M.blue(),bev=.015); box(.01,.01,.05,.58,.42,.12,M.white(),bev=.005); box(0,0,.17,.62,.46,.05,M.blue(),bev=.015); box(0,0,.22,.44,.3,.006,GTI(),bev=0); box(0,-.23,0,.62,.03,.22,M.blue(),bev=.01)

# ---------------- interfeys belgilari (kameraga qaragan, sal burilgan)
QF=CAMDIR.to_track_quat('Z','Y').to_matrix().to_4x4()
def bb(o,x=0,y=0,z=0,ry=-.42,rx=-.12,rz=0,s=1,base=False):
    """(o'ng, yuqori, oldinga) tekisligiga qo'yish"""
    m=Matrix.Translation((0,0,.4))@QF@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4)
    o.matrix_world=m@o.matrix_world if base else m; return o
def grp(f,**k):
    b=set(bpy.data.objects); f(); bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-b: bb(o,base=True,**k)
def circ(r,n=28): return [(r*math.cos(i*2*math.pi/n),r*math.sin(i*2*math.pi/n)) for i in range(n)]
def gear(x,y,r,n,m,m2,a0=0,z=0):
    p=[]
    for i in range(n):
        for da,k in ((-.27,.80),(-.17,1),(.17,1),(.27,.80)): a=a0+(i+da)*2*math.pi/n; p.append((r*k*math.cos(a),r*k*math.sin(a)))
    bb(shape(0,0,0,'x',p,[circ(r*.30)],r*.34,m,r*.05),x,y,z); bb(shape(0,0,0,'x',circ(r*.62),[circ(r*.46)],r*.40,m2,r*.03),x,y,z)
def sozlama(): gear(-.13,.10,.36,10,M.bronze(),M.gold(),.1); gear(.27,-.22,.24,8,M.iron(),mat('st2','c3cad4','8d97a4',metal=.6,rough=.35,bump=.05),.25,.05)
def dubulga():
    U.LINE[0]=.004
    def f(): U.helmet('gold',.37); U.wrapband('1f9aa0',.193,.125,.022,.016,.03,4); U.plume('2450d0',.325); U.mail(.05,.13)
    b=set(bpy.data.objects); f(); bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-b: o.matrix_world=Matrix.Translation((0,0,.32))@Matrix.Rotation(-math.pi/4+.75,4,'Z')@Matrix.Scale(2.75,4)@Matrix.Translation((.02,0,-.235))@o.matrix_world
def urush():
    U.LINE[0]=.005; qilichlar(); bf=set(bpy.data.objects); U.shield(4,'blue',.19); bpy.context.view_layer.update(); q=CAMDIR.to_track_quat('X','Z').to_matrix().to_4x4()
    for o in set(bpy.data.objects)-bf: o.matrix_world=Matrix.Translation(Vector((0,0,.36))-CAMDIR*.35)@q@Matrix.Scale(1.75,4)@o.matrix_world
def daraxt():
    rod((0,0,0),(0,0,.45),.085,M.wood(),.06); r=random.Random(4)
    for i,(x,y,z,s) in enumerate([(0,0,.68,.30),(.2,-.16,.55,.22),(-.18,.18,.55,.22),(.17,.15,.6,.2),(-.12,-.18,.62,.2),(0,0,.9,.18)]): ball(x,y,z,s,M.leaf() if i%2 else M.leafd(),rough=.42,seed=i+3)
    for i in range(9): a=i*2.3; v=(RIGHT*(.33*math.cos(a)*r.uniform(.4,1))+UP*(.27*math.sin(a)*r.uniform(.3,1))); ball(*(Vector((0,0,.64))+v+CAMDIR*.27),.042,mat('orik','ff9a2c','f0701c',bump=.02,rough=.4))
def yuqori():
    a=[(-.40,.02),(0,.46),(.40,.02),(.17,.02),(.17,-.42),(-.17,-.42),(-.17,.02)]; g=mat('yash','7ddb3a','3fa81e',bump=.02,rough=.3,spec=.6)
    bb(shape(0,0,0,'x',a,[],.16,M.gold(),.035),0,0,0,ry=-.3); bb(shape(0,0,0,'x',[(x*.70,y*.72+.02) for x,y in a],[],.16,g,.02),0,0,.05,ry=-.3)
def kochir():
    def ok(t,h,y,w):   # to'rt tomonga o'q: uchi, bosh kengligi, bosh asosi, tana kengligi
        q=[]
        for c,s in ((1,0),(0,-1),(-1,0),(0,1)): q+=[(x*c-v*s,x*s+v*c) for x,v in ((-w,w),(-w,y),(-h,y),(0,t),(h,y),(w,y))]
        return q
    g=mat('kok','5fd0f5','1f86c8',bump=.02,rough=.3,spec=.6)
    bb(shape(0,0,0,'x',ok(.54,.215,.285,.095),[],.16,M.gold(),.025),0,0,0,ry=-.3); bb(shape(0,0,0,'x',ok(.475,.135,.325,.052),[],.16,g,.012),0,0,.05,ry=-.3)
def soat():
    gl=mat('shisha','c8f1f4','8ed4de',bump=0,rough=.05,spec=1,ao=False)
    for z in (0,.80): lathe(0,0,z,[(.33,0),(.36,.03),(.36,.07),(.33,.10)],M.gold(),28)
    for i in range(4): a=i*math.pi/2; rod((.29*math.cos(a),.29*math.sin(a),.08),(.29*math.cos(a),.29*math.sin(a),.82),.032,M.wood())
    lathe(0,0,.10,[(.17,0),(.235,.08),(.20,.22),(.04,.345),(.20,.47),(.235,.61),(.17,.70)],gl,28); lathe(0,0,.105,[(.18,0),(.250,.08),(.235,.15),(.001,.27)],M.straw(),24); lathe(0,0,.46,[(.055,0),(.222,.11),(.245,.18),(.001,.20)],M.straw(),24)
def chokich():
    st=mat('st3','b9c2cd','7d8895',metal=.55,rough=.35,bump=.06)
    n=14; o=[]; i_=[]
    for i in range(n+1): t=-1+2*i/n; o.append((t*.50,.30-.23*t*t)); i_.append((t*.50*.98,.30-.23*t*t-.15*(1-abs(t)**1.7)))
    def f(): pass
    bb(shape(0,0,0,'x',o+i_[::-1][1:-1],[],.10,st,.018),.0,.0,0,rz=.62); w=box(0,0,0,.115,.86,.09,M.woodl(),bev=.03); w.matrix_world=Matrix.Translation((0,-.13,-.045)); bpy.context.view_layer.update(); bb(w,0,0,0,rz=.62,base=True); g=box(0,0,0,.17,.17,.15,M.gold(),bev=.02); g.matrix_world=Matrix.Translation((0,.225,-.075)); bpy.context.view_layer.update(); bb(g,rz=.62,base=True)
def hujjat():
    m=mat('perg2','f7e6bd','e0c288',bump=.08); bb(shape(0,0,0,'x',[(-.27,-.36),(.27,-.36),(.29,0),(.27,.36),(-.27,.36),(-.25,0)],[],.02,m,.006),ry=-.2)
    for y in (-.38,.38):
        o=lathe(0,0,-.34,[(.075,0),(.075,.68)],m,20); bpy.context.view_layer.update(); o.matrix_world=Matrix.Rotation(math.pi/2,4,'Y')@o.matrix_world; bb(o,0,y,.04,ry=-.2,base=True)
        for x in (-.38,.38): bb(ball(0,0,0,.075,M.gold()),x,y,.04,ry=-.2)
    d=mat('siyoh','6b4322',bump=0,ao=False)
    for i,w in enumerate((.36,.30,.36,.22)): bb(box(0,0,0,w,.030,.02,d,bev=0),-.18+w/2,.22-i*.095,.012,ry=-.2)
    bb(shape(0,0,0,'x',[(.115*(1+.10*(k%2))*math.cos(k*math.pi/9),.115*(1+.10*(k%2))*math.sin(k*math.pi/9)) for k in range(18)],[],.05,M.red(),.015),.12,-.20,.05,ry=-.2); bb(shape(0,0,0,'x',circ(.06),[],.05,mat('red3','f0563c','d03a2a',bump=0),.01),.12,-.20,.07,ry=-.2)
def karnay():
    br=mat('jez','ffcf4a','d98a1c',metal=.45,rough=.25,bump=.02,spec=.7); prof=[(.030,0),(.034,.02),(.022,.05),(.026,.30),(.034,.58),(.052,.80),(.092,.94),(.160,1.04),(.215,1.08),(.205,1.085),(.13,1.03),(.05,.93),(.001,.90)]
    o=lathe(0,0,-.56,prof,br,32); bpy.context.view_layer.update(); o.matrix_world=Matrix.Rotation(-math.pi/2,4,'X')@o.matrix_world; bb(o,0,0,0,ry=.55,rx=0,rz=-.85,base=True)
    for t in (-.28,.02,.26): o=lathe(0,0,t-.02,[(.045,0),(.058,.02),(.045,.04)] if t<.2 else [(.06,0),(.075,.02),(.064,.04)],M.gold(),24); bpy.context.view_layer.update(); o.matrix_world=Matrix.Rotation(-math.pi/2,4,'X')@o.matrix_world; bb(o,0,0,0,ry=.55,rx=0,rz=-.85,base=True)
    bb(shape(0,0,0,'x',[(-.16,.0),(.13,.0),(.12,-.32),(.06,-.26),(-.015,-.35),(-.08,-.26),(-.15,-.32)],[],.02,img('bayr','atlas_blue',(1,.5),'uv',.8),.004),.02,.0,.05,ry=-.1,rx=0,rz=.0)
def oqlar():
    st=mat('st4','dfe6ee','98a4b2',metal=.5,rough=.3,bump=.03)
    for k,(x,y) in enumerate(((-.26,.10),(.02,-.04),(.24,.16))):
        def one(o): bpy.context.view_layer.update(); o.matrix_world=Matrix.Rotation(-math.pi/2,4,'X')@o.matrix_world; bb(o,x,y,k*.1,ry=-.1,rx=0,rz=math.pi-.35,base=True)
        one(lathe(0,0,-.40,[(.020,0),(.020,.66)],M.woodl(),12)); one(lathe(0,0,.24,[(.075,0),(.05,.08),(.001,.22)],st,4,smooth=False)); one(lathe(0,0,.21,[(.032,0),(.032,.05)],M.gold(),12))
        for a in (0,math.pi/2): f=shape(0,0,0,'x',[(0,-.40),(.075,-.46),(.075,-.30),(0,-.22),(-.075,-.30),(-.075,-.46)],[],.008,M.red() if k!=1 else mat('oq2','f6efe0','e2d6bc',bump=0),.002); f.matrix_world=Matrix.Identity(4); bpy.context.view_layer.update(); f.matrix_world=Matrix.Rotation(a,4,'Y')@f.matrix_world; bb(f,x,y,k*.1,ry=-.1,rx=0,rz=math.pi-.35,base=True)
def bunyod():
    b=M.brk()
    box(0,0,0,.78,.78,.20,b,bev=.02); box(-.08,-.08,.20,.52,.52,.20,b,bev=.02); dome(-.08,-.08,.40,.23,M.turq(),ribs=8)
    q=set(bpy.data.objects); bolga(); bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-q: o.matrix_world=Matrix.Translation(CAMDIR*.75+RIGHT*.33+UP*-.16)@Matrix.Scale(.9,4)@o.matrix_world
def xazna():
    box(0,0,0,.52,.84,.32,M.wood()); r=random.Random(5)
    for y in (-.32,0,.32): box(0,y,0,.55,.07,.34,M.gold(),bev=.01)
    for i in range(40): a=i*2.4; d=math.sqrt(i/40); coin(.22*d*math.cos(a),.36*d*math.sin(a),.50-.18*d,.10,r.uniform(-.5,.5),r.uniform(-.5,.5))
    o=box(0,0,0,.10,.84,.42,M.wood()); o.location=(-.30,0,.30); o.rotation_euler=(0,-.35,0)
    for y in (-.32,0,.32): o=box(0,0,0,.13,.07,.44,M.gold(),bev=.01); o.location=(-.30,y,.30); o.rotation_euler=(0,-.35,0)
    ball(.29,0,.25,.065,M.gold()); lathe(.30,-.18,.30,[(.001,0),(.07,.07),(.05,.11),(.001,.11)],mat('rub','ff2048','c8002c',bump=0,rough=.05,spec=1,ao=False,emit=.25),8,smooth=False)
GTI=lambda:img('gti','girih_turq',2.2,'floor')
I=dict(oltin=oltin,don=don,lal=lal,jang=qilichlar,qurish=bolga,xarita=xarita,qalqon=qalqon,yulduz=yulduz,sandiq=sandiq,kitob=kitob,sozlama=sozlama,dubulga=dubulga,urush=urush,daraxt=daraxt,yuqori=yuqori,soat=soat,chokich=chokich,hujjat=hujjat,karnay=karnay,oqlar=oqlar,bunyod=bunyod,kochir=kochir,xazna=xazna)
if __name__=='__main__':
    os.makedirs(f'{OUT}/i',exist_ok=True)
    for k,f in [q for q in I.items() if len(sys.argv)<=sys.argv.index('--')+1 or q[0] in sys.argv]:
        reset(80,amb=1.2); f(); camera(256,256,200 if k!='don' else 220,2.0 if k!='don' else 1.8); render(f'{OUT}/i/{k}.png'); print('OK',k)
