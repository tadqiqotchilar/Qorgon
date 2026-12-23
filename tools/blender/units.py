import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from chars import *
"""Askarlar: bo'g'inli figuralar (chars.py bo'laklaridan). Har birlik 4 ko'rinish darajasiga ega."""
DIRS=8
def T(x=0,y=0,z=0): return Matrix.Translation((x,y,z))
def RX(a): return Matrix.Rotation(a,4,'X')
def RY(a): return Matrix.Rotation(a,4,'Y')
def RZ(a): return Matrix.Rotation(a,4,'Z')
class Rig:
    """qism -> bo'g'in nomi; asl meshlar yashirin, kadrlar linked duplicate"""
    def __init__(s): s.parts=[]; s._seen=set(bpy.data.objects)
    def take(s,joint):
        bpy.context.view_layer.update()
        for o in list(bpy.data.objects):
            if o not in s._seen: s.parts.append((joint,o,o.matrix_world.copy())); s._seen.add(o)
    def stamp(s,J,W):
        for j,o,m in s.parts:
            d=o.copy(); d.matrix_world=W@J[j]@m; d.hide_render=False; bpy.context.scene.collection.objects.link(d)
    def hide(s):
        for _,o,_ in s.parts: o.hide_render=True
def cloth(name,file,sc=(2,1)): return img(name,file,sc,'uv',.9,.15,False)
def flatm(n,c,c2=None,**k): return mat(n,c,c2,bump=k.pop('bump',.05),ao=False,nscale=k.pop('nscale',8),**k)
TEAM={'blue':dict(main='1f56b0'),'red':dict(main='b3202c')}
def joints(p,w=1,hip=.4):
    """p: burchaklar lug'ati"""
    g=lambda k:p.get(k,0); J={}
    root=T(g('x'),0,hip+g('dz'))@RZ(g('yaw'))@RY(g('lean')); J['torso']=root@RY(g('tl'))@RZ(g('tw')); J['head']=J['torso']@T(0.006,0,.272)@RY(g('hd'))@RZ(-g('tw')*.7)
    for s,n in ((-1,'R'),(1,'L')):
        A=J['torso']@T(0,s*.153*w,.208)@RX(s*(.19+g('as'+n)))@RY(-g('a'+n)); J['arm'+n]=A; F=A@T(0,0,-.13)@RY(-g('f'+n)); J['fore'+n]=F; J['hand'+n]=F@T(0,0,-.145)
        Lg=root@T(0,s*.065*w,-.03)@RY(-g('l'+n)); J['leg'+n]=Lg; J['shin'+n]=Lg@T(0,0,-.16)@RY(g('k'+n)); J['sk'+n]=root@RY(-g('l'+n)*(.62 if g('l'+n)>0 else .4))
    return J
S=math.sin; C=math.cos; PI=math.pi
def walk(i,n,amp=.75,arms=True):
    t=2*PI*i/n; p=dict(lR=amp*S(t),lL=-amp*S(t),kR=max(0,C(t))*.95+.08,kL=max(0,-C(t))*.95+.08,dz=.018*abs(C(t))-.012,tw=.12*S(t),lean=.1)
    if arms: p.update(aR=-.6*S(t),aL=.6*S(t),fR=.5,fL=.5)
    return p
def hjoints(J,i,n,run=True,rear=0):
    t=2*PI*i/n; dz=(.03*S(t) if run else 0); B=T(0,0,.52+dz)@RY(-.06*S(t+.6) if run else 0)@RY(-rear); J['hb']=B; J['hh']=B@T(.26,0,.08)@RY(.08*S(t+1) if run else 0); J['ht']=B@T(-.4,0,.08)@RY(.35+.25*S(t))
    for q,(x,s,ph) in {'fr':(.25,-1,0),'fl':(.25,1,.7),'br':(-.27,-1,PI),'bl':(-.27,1,PI+.7)}.items():
        a=.75*S(t+ph) if run else 0; k=max(0,C(t+ph))*1.1 if run else .05
        if rear and q[0]=='f': a=.9*min(1,rear*4); k=1.3*min(1,rear*4)
        A=B@T(x,s*.09,-.09)@RY(-a+(rear if q[0]=='b' else 0)); J['h1'+q]=A; J['h2'+q]=A@T(0,0,-.17)@RY(k)
    return B

# ------------- kiyim palitralari
PAL={
 'sipoh':{'blue':[dict(cl='d9c394',ln='efe0b8',v='8a5a3a',vt='5c3a24',sash='b08d58',pt='8f8062',bt='74482a',hat='e6d8b4',cap='6e5a48'),dict(cl='44509c',tr='c0684a',strap='6b4224',pt='7d7058',bt='74482a'),dict(cl='1a9aa0',tr='e8bd58',strap='70452a',pt='6d6252',bt='7a4a2a',band='23a58c'),dict(cl='2c48b4',tr='f0bc40',strap='3b4c86',pt='5c2430',bt='8a5a2a',band='2b50c8',under='a82238',sc='2a56d0',pl='2450d0')],
  'red':[dict(cl='dcc6a0',ln='f0e0c0',v='5a2e2a',vt='3a1a18',sash='b02424',pt='6e5a4a',bt='4e3020',hat='b43030',cap='4a2a28'),dict(cl='942634',tr='d8a048',strap='4a2c1c',pt='5c4a40',bt='4e3020'),dict(cl='b41e34',tr='e8bd58',strap='4a2c1c',pt='4c3c3c',bt='4e3020',band='c02a34'),dict(cl='7c1230',tr='f0bc40',strap='5a1c34',pt='2c1c28',bt='5a3420',band='c01e34',under='241a2c',sc='c01e38',pl='d02030')]},
 'kamon':{'blue':[dict(cl='dcc89a',ln='b89a62',sash='8f7a48',pt='93866a',bt='74482a',hat='e6d8b4',cap='8a7a5c'),dict(cl='6a9a3e',tr='b8603a',sash='c88a78',pt='6e6048',bt='7a4a2a',hat='b2492e',sl='e0caa0'),dict(cl='1f8c56',tr='dcb250',sash='2f9a78',strap='70452a',pt='54483c',bt='54301e',under='8c2438',sl='8c2438'),dict(cl='18944e',tr='f0c040',sash='1f9a6c',strap='6a4a20',pt='54483c',bt='7a5024',under='9a2438',sl='1c9450',pl='f4f6fa',pl2='2f86c8',cape='149048')],
  'red':[dict(cl='dcc6a0',ln='b08a60',sash='a82424',pt='6e5a4a',bt='4e3020',hat='c03a34',cap='5a3a30'),dict(cl='a8472a',tr='e0a848',sash='6a2430',pt='54443c',bt='4e3020',hat='5a2a24',sl='d8bc94'),dict(cl='9c1e30',tr='e0b050',sash='c8483c',strap='4a2c1c',pt='443838',bt='3e2418',under='3a2030',sl='3a2030'),dict(cl='b01c34',tr='f0c040',sash='701a30',strap='4a2c1c',pt='34282c',bt='5a3420',under='2c1c30',sl='a01c30',pl='f0e8e0',pl2='c02030',cape='a8142c')]}}
def pal(k,tm,t): return dict(PAL[k][tm][t-1])
SIDES=((-1,'R'),(1,'L'))
def legs(R,p,w=1,toe=1,metal=None,wrap=False,cuffc=None):
    for s,n in SIDES: trouser(p['pt'],w); R.take('leg'+n); boot(p['pt'],p['bt'],w,s,toe,metal,wrap,cuffc); R.take('shin'+n)
def skirts(R,**k):
    for s,n in SIDES:
        skirt(s,**k); R.take('sk'+n)
def soldier(R,tm,t,p=None,w=1,facek=None,hat=None):
    """1-namuna: oddiy, tajribali, elita, xon askari"""
    p=p or pal('sipoh',tm,t); mood=0 if t==1 and tm=='blue' else 1
    if t==1:
        torso(shirtcol(p['cl'],p['ln']),w); vest(p['v'],p['vt'],w); belt(p['sash'],w=w,sash=True,tail=1,h=.027); R.take('torso'); skirts(R,col=plain(p['cl'],.1,30),trim=p['ln'],tw=.007,z1=-.15,w=w)
        for s,n in SIDES: sleeve(plain(p['cl'],.09,30),w); R.take('arm'+n); cuff(plain(p['cl'],.09,30),w,r1=.056,trim=p['ln']); hand(w,s); R.take('fore'+n)
        legs(R,p,w,.2)
    else:
        kind=['','','bronze','steel','gold'][t]; base=damask(p['cl']) if t<4 else damask(p['cl'],None,sz=.026)
        torso(base,w); lamel(kind,p['strap'],w,trim=p['strap']); 
        if t==2: belt(p['strap'],w=w,studs='steel',h=.024,z0=.004)
        elif t==3: belt(p['strap'],w=w,studs='gold',buckle='gold',h=.027,z0=.004)
        else: belt(p['strap'],w=w,buckle='steel',h=.026,z0=.004,tail=-1,pat=two(plain(p['strap']),met('steel'),lambda x,y,z:(np.abs(np.abs(z-.004)-.019)<.004)*1.)); scarf(p['sc'],w)
        R.take('torso'); 
        if t==4: skirts(R,col=plain(p['under']),trim=None,z1=-.205,a0=.10,b0=.118,a1=.145,b1=.165,gap=.004,open_=.05,w=w)
        skirts(R,col=base,trim=p['tr'],z1=-.165 if t<4 else -.17,w=w,trim2=p['tr'] if t>2 else None)
        if t>=3:
            for s,n in SIDES: tasset(s,plain('7a4a30' if t==3 else '8a4a32',.12,80),'gold',w); R.take('sk'+n)
        for s,n in SIDES:
            if t==2: sleeve(plain(p['cl'],.1),w,r0=.050,r1=.045); sleeve(base,w,r0=.061,r1=.060,L=-.088,trim=p['tr'],flare=.006)
            else: sleeve(base,w,r0=.056,r1=.051)
            if t>=3: pauldron('steel' if t==3 else 'gold','gold',s,w,int(t==4))
            R.take('arm'+n); cuff(base,w,L=-.06); bracer(['','','steel','steel','gold'][t],'6d4426',w,trim=None if t==2 else 'gold'); hand(w,s); R.take('fore'+n)
        legs(R,p,w,.6 if t<4 else .3,metal='gold' if t==4 else None,wrap=t==2)
    face(0,mood)
    if t==1:
        hair('short'); (hat or (lambda:(skullcap(p['cap'],.292),wrapband(p['hat'],.212,.117,.034,.019,.06))))()
        if tm=='red': beard(0)
    else:
        beard(1); mail(-.012 if t<4 else .03,.142 if t<4 else .128)
        if t==2: helmet('bronze',.385)
        elif t==3: helmet('steel',.40); wrapband(p['band'],.195,.124,.021,.015,.03,4)
        else: helmet('gold',.37); wrapband(p['band'],.193,.125,.022,.016,.03,4); plume(p['pl'],.325)
    R.take('head')
def archer(R,tm,t,w=.97):
    """2-namuna: kamonchining 4 darajasi"""
    p=pal('kamon',tm,t); mood=0 if t==1 and tm=='blue' else 1
    if t==1:
        torso(shirtcol(p['cl'],p['ln']),w); belt(p['sash'],w=w,sash=True,tail=1,h=.022); quiver('7a4a2c','a87848',False); R.take('torso'); skirts(R,col=plain(p['cl'],.1,30),trim=p['ln'],tw=.006,z1=-.145,w=w)
        for s,n in SIDES: arm_skin(w); sleeve(plain(p['cl'],.09,30),w,r0=.060,r1=.058,L=-.10,trim=p['ln']); R.take('arm'+n); arm_skin(w,fore=True); hand(w,s); R.take('fore'+n)
        legs(R,p,w,.2,wrap=True)
    else:
        q=quilt(p['cl']) if t==2 else damask(p['cl']); torso(shirtcol(q,p['tr']) if t==2 else q,w)
        if t==2: strapx('7a4a2c',w); belt(p['sash'],w=w,sash=True,h=.026,pat=two(plain(p['sash']),plain('6a80a8'),lambda x,y,z:((np.sin(np.arctan2(y,x)*24+z*60)>.2))*1.)); quiver('7a4a2c','c08a50')
        else: lamel('bronze' if t==3 else 'gold',p['strap'],w,trim=p['strap'] if t==3 else p['cl']); belt(p['sash'],w=w,sash=True,tail=-1,h=.024); quiver('7a4a2c','c08a50' if t==3 else 'gold',feather_='f4ecd8' if t==3 else 'f0c860')
        if t==3: strapx('6a4226',w,False,.031)
        if t==4: scarf(p['cl'],w); cape(p['cape'],p['tr'],w)
        R.take('torso')
        if t>=3: skirts(R,col=plain(p['under']),trim=p['tr'],tw=.008,z1=-.205,a0=.10,b0=.118,a1=.146,b1=.166,gap=.004,open_=.05,w=w)
        skirts(R,col=q,trim=p['tr'],z1=-.155 if t==2 else -.165,w=w,trim2=p['tr'] if t==4 else None)
        if t==4:
            for s,n in SIDES: tasset(s,lambda x,y,z:met('gold')(x,y,z),'gold',w,-.10); R.take('sk'+n)
        for s,n in SIDES:
            sleeve(plain(p['sl'],.1),w,r0=.050,r1=.046); sleeve(q,w,r0=.061,r1=.060,L=-.092,trim=p['tr'],flare=.004)
            if t==4: pauldron('gold','gold',s,w,1)
            R.take('arm'+n); cuff(plain(p['sl'],.1),w,L=-.06); bracer(None if t==2 else ('bronze' if t==3 else 'gold'),'6d4426',w,trim=None if t==3 else 'gold'); hand(w,s); R.take('fore'+n)
        legs(R,p,w,.3,metal='gold' if t==4 else None)
    face(0,mood)
    if t==1: hair('short'); skullcap(p['cap'],.285,p['hat']); wrapband(p['hat'],.197,.115,.021,.011,.03,2); piece(lambda x,y,z:np.minimum(sph(x,y,z,-.128,0,.195,.018),np.minimum(cone(x,y,z,(-.13,.0,.19),(-.142,.022,.125),.009,.016),cone(x,y,z,(-.13,0,.19),(-.145,-.02,.115),.009,.016))),(-.19,-.06,.09),(-.08,.06,.23),plain(p['hat']),h=.0036)
    elif t==2: hair('long'); beard(1); furhat(p['hat'])
    elif t==3: beard(1); mail(-.012,.140); helmet('steel',.36); feather('b8743c',.355)
    else: beard(1); mail(.02,.130); helmet('steel',.36,h1=.298); wrapband('f0bc40',.186,.121,.012,.010,0,1,var=met('gold')); plume(p['pl'],.335,p['pl2'])
    R.take('head')
def townsman(R,tm,t=1,p=None,w=1.0):
    """3-namuna: oddiy erkak. Dehqon askarining darajalari ham shundan o'sadi"""
    B=tm=='blue'; cs=('8a4a3a','6d7890','c08a5c','5a3a34','9aa4ac','a86848') if B else ('8a2430','5a2a34','c08a4c','3a2028','b05a3c','7a1c28'); tr='4f7396' if B else 'd09a40'; st=stripes(cs,9); sh=stripes(cs,17,'z'); p=dict(pt='6f624c' if B else '4e4038',bt='7a4a2c')
    torso(shirtcol('f2e6c8','d8c49a') if B else shirtcol('d8c4a0','b09068'),w,.012); chapan(st,tr,w,fat=.012); sp=two(plain('b8453a' if B else '3e2230'),plain('f0c89a'),lambda x,y,z:(np.sin(np.arctan2(y,x)*30+z*90)*np.sin(z*170-np.arctan2(y,x)*12)>.42)*1.)
    if t>=2: vest('70452a' if t==2 else '5a3622','d8a850',w*1.09,.0,.05,.125)
    if t>=3: lamel('steel' if t==3 else 'gold','5a3622',w*1.12,trim='5a3622')
    belt(0,w=w,sash=True,tail=1,h=.028,fat=.012,pat=sp); piece(lambda x,y,z:np.minimum(smin(ell(x,y,z,.105,-.095,-.055,.032,.036,.040),cone(x,y,z,(.105,-.092,-.02),(.103,-.09,.0),.012,.02),.012),torus(x,y,z,(.104,-.091,-.016),.013,.006))-.0015*np.sin(y*260),(.05,-.15,-.11),(.15,-.04,.03),plain('b89a68',.14,70),h=.0034)
    if t==4: scarf('1f8f95' if B else 'b01c34',w)
    R.take('torso'); skirts(R,col=st,trim=tr,z1=-.165,w=w,a0=.122,b0=.14,a1=.156,b1=.176,open_=.10,gap=.020); 
    for s,n in SIDES:
        sleeve(sh,w); 
        if t>=3: pauldron('steel' if t==3 else 'gold','gold',s,w,int(t==4))
        R.take('arm'+n); cuff(sh,w,r1=.055,trim=tr); 
        if t>=3: bracer('steel' if t==3 else 'gold','6d4426',w,'gold')
        hand(w,s); R.take('fore'+n)
    legs(R,p,w,.5,cuffc='9a6a40',metal='gold' if t==4 else None); face(0,0 if B else 1); beard(0) if B or t>1 else beard(1); 
    if t>=2 and not B: beard(1)
    if t<=2: hair('short'); doppi('1e4a34' if B else '4a1a24')
    elif t==3: hair('short'); mail(.03,.130); helmet('steel',.355,rim='bronze',front=False); wrapband('f2e8d0' if B else 'b43030',.192,.122,.018,.013,.03,3)
    else: hair('short'); mail(.03,.130); helmet('gold',.37); wrapband('1f9aa0' if B else 'c01e34',.193,.125,.022,.016,.03,4)
    R.take('head')
def townswoman(R,tm):
    """3-namuna: oddiy ayol - atlas ko'ylak, binafsha nimcha, ro'mol"""
    w=.9; ik=ikat(.085); torso(shirtcol(ik,'c23322'),w); vest('5c3448','b07a50',w,.0,.034,.112,v=.5); belt('b83434',.0,.012,w,sash=False)
    # nimcha etagi va ko'ylak
    R.take('torso'); skirts(R,col=plain('5c3448',.12,70),trim='b07a50',z1=-.085,a0=.112,b0=.128,a1=.128,b1=.146,open_=.2,gap=.03,w=w,tw=.008); skirts(R,col=ik,trim='c23322',tw=.007,z1=-.27,a0=.105,b0=.12,a1=.165,b1=.185,full=True,w=w,wave=.009)
    for s,n in SIDES:
        sleeve(ik,w,r0=.052,r1=.054); R.take('arm'+n); cuff(ik,w,r0=.054,r1=.046,L=-.10,trim='c23322'); piece(lambda x,y,z:np.minimum(torus(x,y,z,(0,0,-.108),.034,.006),torus(x,y,z,(0,0,-.119),.032,.005)),(-.05,-.05,-.13),(.05,.05,-.09),met('gold'),h=.003); hand(w*.85,s); R.take('fore'+n)
        trouser('a03a4a',.82); R.take('leg'+n); boot('a03a4a','7a4a30',.84,s,.5); R.take('shin'+n)
    face(1,0); hair('short'); rk=ikat(.07)
    def rom(x,y,z): d=ell(x,y,z,-.006,0,.168,.118,.113,.118); op=np.maximum(.215-z-.25*np.maximum(-x,0)*1.0-.0*np.abs(y),x*0-1); front=.226-1.35*np.maximum(.075-x,0)+0*y; return smax(np.maximum(d,-(d+.012)),np.maximum(front-z,.03-z),.004)-.0018*np.sin(x*90+z*60)
    piece(rom,(-.15,-.14,.0),(.14,.14,.31),rk,h=.0036)
    piece(lambda x,y,z:np.minimum(ell(x,y,z,-.125,0,.09,.024,.028,.022),np.minimum(cone(x,np.abs(y),z,(-.125,.01,.09),(-.15,.075,.045),.012,.030),cone(x,y,z,(-.12,0,.1),(-.13,0,.02),.02,.032)))-.0025*np.sin(y*200),(-.2,-.13,-.04),(-.08,.13,.14),rk,h=.0036)
    def br(x,y,z):
        ay=np.abs(y); q=9
        for i in range(9): t=i/8; q=smin(q,ell(x,ay,z,-.085-.035*math.sin(t*2.4)-.012*t,.062+.012*t+.004*(-1)**i,.02-t*.235,.021-.006*t,.021-.006*t,.021),.006)
        return q
    piece(br,(-.18,-.12,-.26),(-.02,.12,.07),plain('2e1a12',.25,90),h=.0036); piece(lambda x,y,z:np.minimum(sph(x,np.abs(y),z,.012,.110,.08,.009),ell(x,np.abs(y),z,.012,.112,.055,.007,.012,.018)),(-.01,-.14,.02),(.04,.14,.1),met('steel'),h=.0027); R.take('head')
def elder(R,tm,t=1):
    """tabib / oqsoqol: uzun to'n, oq soqol, katta salla"""
    B=tm=='blue'; cl=(['3a6ab0','2a7a9a','1f8f95','2a46a8'] if B else ['8a2a34','9a2430','a81c34','6a1230'])[t-1]; tr=['d8c090','e0b050','e8bd58','f0c040'][t-1]; base=damask(cl) if t>1 else stripes((cl,'e8dcc0',cl,'c89a50' if B else '3a1c24'),8); p=dict(pt='6f624c',bt='6a3e24'); w=1
    torso(plain('f4ead2'),w,.008); chapan(base,tr,w,gap=.022,fat=.008); belt(tr if t<3 else '6b4224',w=w,sash=t<3,tail=1 if t<3 else 0,h=.025,fat=.008,studs='gold' if t>=3 else None,buckle='gold' if t>=3 else None)
    piece(lambda x,y,z:smin(ell(x,y,z,-.02,.165,-.05,.05,.026,.045),cone(x,y,z,(-.02,.16,-.01),(-.03,.13,.05),.01),.01),(-.09,.09,-.12),(.05,.22,.08),plain('9a6a3c',.14,70),h=.0038)
    if t==4: scarf(tr,w)
    R.take('torso'); skirts(R,col=base,trim=tr,z1=-.275,a0=.12,b0=.137,a1=.165,b1=.182,open_=.09,gap=.014,w=w,trim2=tr if t>2 else None)
    for s,n in SIDES: sleeve(base,w); R.take('arm'+n); cuff(base,w,r1=.060,trim=tr); hand(w,s); R.take('fore'+n)
    legs(R,p,w,.4); face(0,0); beard(1.35,'f2eee4') ; hair('short','e8e2d6'); skullcap(cl,.32); wrapband('f8f2e2' if B else 'e8d0b0',.205,.122,.030,.024,.10); wrapband('f0e8d2' if B else 'd8b890',.238,.108,.026,.022,-.14)
    if t>=3: piece(lambda x,y,z:np.minimum(ell(x,y,z,.142,0,.222,.012,.018,.022),chain(x,y,z,[(.138,0,.24,.006),(.14,0,.28,.014),(.128,0,.325,.002)],.01)),(.1,-.04,.18),(.17,.04,.35),two(met('gold'),plain('d02040'),lambda x,y,z:sm(.24,.235,z)),h=.003)
    R.take('head')
def strongman(R,tm,t):
    """pahlavon: keng yelkali, yalang'och ko'krak -> sovutli"""
    w=1.42; B=tm=='blue'; cl=(['f0e2c2','3f66b8','1a9aa0','2c48b4'] if B else ['c8a884','8a2430','a81c34','6a1230'])[t-1]; tr=['b08d58','c0684a','e8bd58','f0bc40'][t-1]; p=dict(pt='8f8062' if B else '4e4038',bt='74482a')
    s_=rgb(SK)
    def fb(x,y,z): ay=np.abs(y); d=ftor(x,y,z,w); d=smin(d,ell(x,ay,z,.085*w,.055*w,.178,.045*w,.058*w,.042),.02); d=smin(d,ell(x,ay,z,.092,.028,.095,.05,.028,.018),.012); d=smin(d,ell(x,ay,z,.094,.028,.055,.05,.028,.018),.012); return smax(d,-.07-z,.01)
    piece(fb,(-.2,-.3,-.09),(.23,.3,.33),plain(SK,.03),0,.5,h=.0050)
    if t>=2: strapx('70452a',w,True,.016); piece(lambda x,y,z:np.maximum(np.hypot(y,z-.137)-.034,np.abs(x-.158)-.014),(.12,-.05,.08),(.2,.05,.19),met(['','','bronze','steel','gold'][t]),h=.0036)
    belt('70452a' if t>1 else tr,.0,.036,w,buckle=None if t==1 else ['','','bronze','gold','gold'][t],sash=t==1,tail=1 if t==1 else 0,studs=None if t<3 else 'gold')
    if t==4: scarf('c02838' if B else '241a2c',w*.95)
    R.take('torso'); skirts(R,col=damask(cl) if t>1 else plain(cl),trim=tr,z1=-.15,w=w*.97,trim2=tr if t>2 else None)
    for s,n in SIDES:
        arm_skin(w); 
        if t>=3: pauldron('steel' if t==3 else 'gold','gold',s,w,int(t==4))
        R.take('arm'+n); arm_skin(w,fore=True); bracer(None if t<3 else ('steel' if t==3 else 'gold'),'6d4426',w,None if t<3 else 'gold'); hand(w,s); R.take('fore'+n)
    legs(R,p,1.18,.4,wrap=t==1,metal='gold' if t==4 else None); face(0,1); 
    if t<=2: beard(1.1); hair('short'); wrapband(tr if t==1 else ('2f55c0' if B else 'c02430'),.195,.112,.014,.010,.02,2)
    elif t==3: beard(1.1); helmet('steel',.36,h1=.292); hair('short')
    else: beard(1.1); mail(.03,.13); helmet('gold',.36); plume('2450d0' if B else 'd02030',.32,None,1.0)
    R.take('head')
def horse(R,tm,t=1):
    B=tm=='blue'; h=rgb(['a8683a','8e5230','e8e0d2','4a3530'][t-1] if B else ['7a4a34','5a3428','3a2826','2c2226'][t-1]); mn=['3a2014','2a1810','b8b0a4','1c1214'][t-1] if B else '1a100e'; cl={'blue':['b8453a','44509c','1a9aa0','2c48b4'],'red':['6a2a24','942634','b41e34','7c1230']}[tm][t-1]; tr=['d8c090','c0684a','e8bd58','f0bc40'][t-1]
    coat=lambda x,y,z:np.clip(cc(h,x)*(1.02+.10*FN(x,y,z,22)+.35*np.clip(z,-.2,.15))[...,None],0,1)
    piece(lambda x,y,z:smin(smin(ell(x,y,z,.02,0,-.01,.30,.150,.165),ell(x,y,z,.235,0,.03,.15,.135,.17),.06),ell(x,y,z,-.245,0,.03,.155,.150,.165),.06),(-.44,-.2,-.22),(.42,.2,.25),coat,0,.55,h=.0058)
    # egar-jabduq
    ck=(damask(cl) if t>1 else stripes(('b8453a','f0c89a','3a5a88','e8bd58') if B else ('6a2a24','d09a40','3a2028'),14)); 
    def reg(x,y,z): return np.maximum(np.abs(x+.03)-(.19 if t>2 else .155),(-.12 if t>2 else -.07)-z)
    def bl(x,y,z): d=smin(smin(ell(x,y,z,.02,0,-.01,.30,.150,.165),ell(x,y,z,.235,0,.03,.15,.135,.17),.06),ell(x,y,z,-.245,0,.03,.155,.150,.165),.06)-.013; return smax(d,reg(x,y,z),.005)
    piece(bl,(-.27,-.21,-.16),(.22,.21,.24),lambda x,y,z:cmix(ck(x,y,z),cc(tr,x),sm(-.018,-.015,reg(x,y,z))),h=.0050)
    piece(lambda x,y,z:smin(smin(ell(x,y,z,-.03,0,.172,.13,.088,.032),ell(x,y,z,.085,0,.205,.026,.060,.042),.03),ell(x,y,z,-.145,0,.205,.026,.082,.045),.03),(-.2,-.12,.1),(.14,.12,.28),two(plain('74452a',.12,70),met('gold'),lambda x,y,z:sm(.222,.228,z)*(t>1)),h=.0045)
    piece(lambda x,y,z:smax(np.abs(ell(x,y,z,.235,0,.03,.163,.148,.183))-.007,np.abs(z-.03-.35*(x-.235))-.013,.004),(.05,-.18,-.12),(.42,.18,.2),two(plain('6b3f24'),met('gold'),lambda x,y,z:(np.sin(np.arctan2(y,x-.2)*12)>.55)*1.),h=.0048)
    if t>=3:    # ko'krak zirhi
        def pe(x,y,z): d=ell(x,y,z,.235,0,.02,.166,.150,.186)-.006; return smax(np.maximum(d,-(d+.012)),np.maximum(.24-x,np.maximum(-.13-z+.3*np.abs(y),z-.05)),.005)
        piece(pe,(.2,-.19,-.17),(.43,.19,.1),two(met('steel' if t==3 else 'gold'),met('gold'),lambda x,y,z:np.maximum(sm(.03,.037,z),(np.abs(((z*18)%1)-.5)>.42)*.8)),h=.0048)
    R.take('hb')
    def hd(x,y,z):
        d=chain(x,y,z,[(-.02,0,-.02,.125),(.07,0,.13,.098),(.15,0,.27,.075),(.195,0,.345,.070)],.03); d=smin(d,chain(x,np.abs(y),z,[(.195,.012,.35,.066),(.27,.006,.32,.058),(.36,.0,.275,.045),(.395,.0,.26,.043)],.02),.03); d=-smin(-d,sph(x,np.abs(y),z,.425,.022,.268,.009),.006); return smin(d,cone(x,np.abs(y),z,(.17,.036,.405),(.165,.050,.475),.022,.004),.012)
    def hc(x,y,z): o=coat(x,y,z*0+.05); o=cmix(o,cc(np.clip(h*.5,0,1),x),sm(.345,.41,x)*.75); return cmix(o,cc('f4ecdc',x),((np.abs(y)<.016)&(x>.22)&(z>.29+.2*(.3-x))&(t<3))*.9)
    piece(hd,(-.17,-.15,-.17),(.46,.15,.5),hc,0,.55,h=.0052)
    piece(lambda x,y,z:ell(x,np.abs(y),z,.262,.056,.345,.015,.010,.013),(.23,-.08,.31),(.3,.08,.38),lambda x,y,z:cmix(cc('140a06',x),cc('ffffff',x),sm(.006,.004,np.hypot(x-.267,z-.351))),0,.1,h=.0028,line=0)
    def mane(x,y,z):
        q=9
        for i in range(9): u=i/8; q=smin(q,cone(x,y,z,(-.075+u*.22,.0,.10+u*.33),(-.135+u*.20,.022*(-1)**i,.02+u*.33),.034,.014),.012)
        return np.minimum(q,cone(x,y,z,(.17,0,.43),(.255,0,.385),.026,.012))-.004*np.sin((x-z)*150)
    piece(mane,(-.21,-.09,-.06),(.32,.09,.51),plain(mn,.25,60),0,.8,h=.0052)
    def bri(x,y,z): return np.minimum(np.abs(x-.33-.2*(z-.29))-.007+np.maximum(chain(x,np.abs(y),z,[(.27,.006,.32,.058),(.36,.0,.275,.045)],.02)-.006,0)*1.0,9)
    piece(lambda x,y,z:np.maximum(chain(x,np.abs(y),z,[(.195,.012,.35,.066),(.27,.006,.32,.058),(.36,.0,.275,.045),(.395,.0,.26,.043)],.02)-.007,np.minimum(np.abs((x-.335)*.9-(z-.29)*.4)-.008,np.minimum(np.abs((x-.205)*.95-(z-.35)*.3)-.008,np.maximum(np.abs(z-.335+.4*(x-.27))-.007,-(x-.2))))),(.1,-.12,.2),(.44,.12,.46),two(plain('6b3f24'),met('gold'),lambda x,y,z:(np.abs(y)<.012)*1.) if t<4 else met('gold'),h=.0040)
    if t>=3: piece(lambda x,y,z:np.maximum(chain(x,y,z,[(.205,0,.35,.066),(.27,0,.32,.058),(.35,.0,.28,.047)],.02)-.011,np.maximum(np.abs(y)-.034+.08*(x-.2),.33-.5*(x-.25)-z)),(.14,-.06,.24),(.42,.06,.45),two(met('steel' if t==3 else 'gold'),met('gold'),lambda x,y,z:sm(.024,.027,np.abs(y))),h=.0040); plume({'blue':'2450d0','red':'d02030'}[tm],.44) if False else None
    if t>=2: piece(lambda x,y,z:chain(x,y,z,[(.215,0,.425,.008),(.205,0,.48,.020),(.175,0,.525,.017),(.14,0,.52,.004)],.012)-.002*np.sin(z*200),(.09,-.05,.39),(.26,.05,.57),plain(cl,.2,70),h=.0042)
    R.take('hh')
    piece(lambda x,y,z:chain(x,y,z,[(-.0,0,.02,.034),(-.07,0,-.02,.045),(-.115,0,-.13,.055),(-.12,0,-.25,.040),(-.105,0,-.33,.006)],.03)-.005*np.sin(x*140+np.arctan2(y,x+.1)*9),(-.21,-.09,-.36),(.06,.09,.08),plain(mn,.25,50),0,.8,h=.0052); R.take('ht')
    for n in ('fr','fl','br','bl'):
        b=n[0]=='b'; piece(lambda x,y,z:smin(cone(x,y,z,(0,0,.06),(0,0,-.17),.082 if b else .068,.040),ell(x,y,z,-.01 if b else 0,0,-.02,.075 if b else .060,.055,.095),.03),(-.12,-.1,-.23),(.11,.1,.17),coat,0,.55,h=.0052); R.take('h1'+n)
        hf=rgb('3a2a22'); wh=rgb('f0e8da') if t in(2,4) else h*.62
        piece(lambda x,y,z:smax(smin(cone(x,y,z,(0,0,0),(0,0,-.15),.040,.029),smin(sph(x,y,z,0,0,-.0,.042),cone(x,y,z,(.0,0,-.158),(.014,0,-.20),.033,.048),.012),.012),-.212-z,.004),(-.08,-.08,-.23),(.09,.08,.07),lambda x,y,z:cmix(cmix(coat(x,y,z*0),cc(wh,x),sm(-.07,-.10,z)),cc(hf,x),sm(-.168,-.172,z)),0,.55,h=.0042); R.take('h2'+n)
def woodc(c,ax=0,k=150):
    """yog'och tolasi: ax - tola yo'nalishi"""
    a=rgb(c)
    def f(x,y,z):
        q=(x,y,z); u=q[ax]; v,w=[q[i] for i in range(3) if i!=ax]; g=np.sin((v+w*.8)*k+2.2*np.sin(u*7+v*20)); return np.clip(cc(a,x)*(1+.10*g+.08*FN(x,y,z,18))[...,None],0,1)
    return f
def ikatf(sz=.13,cs=('f0b02c','c23322','f1e6c0','2b8f8c')):
    """tekis matoga atlas naqshi (x-z)"""
    P=[rgb(c) for c in cs]
    def f(x,y,z):
        u=x/sz; v=z/sz*.8; row=np.floor(v); u=u+.5*(row%2); m=np.abs(u%1-.5)*2+np.abs(v%1-.5)*1.9+.07*np.sin(z*520)
        c=cc(P[0],x); c=cmix(c,cc(P[1],x),(m<1.05)*1.); c=cmix(c,cc(P[2],x),(m<.72)*1.); c=cmix(c,cc(P[3],x),(m<.52)*1.); return cmix(c,cc(P[1],x),(m<.22)*1.)
    return f
AR=dict(z=1.08,e=.375,h=.44)   # tom: uchi, eni, balandligi
def ramhead(t,tm):
    """qo'chqor boshi: 1 yog'och, 2 bronza, 3 po'lat, 4 oltin"""
    B=tm=='blue'; X=.60
    skin=[woodc('c08a52',0,120),met('bronze',.14,30),met('steel',.12,30),engr('gold',.05)][t-1]; horn=[plain('5e4030',.15,50),met('dark'),met('gold'),plain('f2ead6',.08,60)][t-1]
    def hd(x,y,z):
        a=np.abs(y); d=smin(ell(x,y,z,X+.03,0,.02,.135,.104,.122),chain(x,y,z,[(X+.09,0,.035,.078),(X+.19,0,-.015,.056),(X+.275,0,-.080,.043),(X+.292,0,-.105,.036)],.03),.05); d=smin(d,chain(x,y,z,[(X+.05,0,-.075,.055),(X+.18,0,-.105,.038),(X+.255,0,-.135,.027)],.02),.022)
        d=smin(d,cone(x,a,z,(X+.085,.050,.088),(X+.150,.088,.062),.026,.020),.022); d=smin(d,cone(x,y,z,(X+.07,0,.105),(X+.235,0,.005),.034,.026),.03)
        d=smax(d,-cone(x,a,z,(X+.322,.012,-.098),(X+.305,.034,-.075),.009,.008),.005); return d
    piece(hd,(X-.13,-.15,-.17),(X+.36,.15,.17),skin,h=.0052)
    eye={1:'2a160c',2:'ffb02a',3:'ff5a2a' if not B else '35d0ff',4:'16c4d0' if B else 'e01a34'}[t]; piece(lambda x,y,z:ell(x,np.abs(y),z,X+.135,.088,.030,.026,.016,.021),(X+.11,-.11,-.0),(X+.19,.11,.06),plain(eye,.02),0,.15,emit=0 if t==1 else .7,h=.0034,line=0)
    n=26; pts=[]
    for i in range(n): u=i/(n-1); a=1.25+u*7.2; r=.112+.050*S(min(1,u*2.2)*PI/2)-.115*u; pts.append((X-.035+r*C(a),.050+.105*min(1,u*4)**.8+.075*u,-.005+r*S(a),.040+.010*S(min(1,u*3)*PI)-.034*u**1.3))
    piece(lambda x,y,z:chain(x,np.abs(y),z,pts,.004)-.0035*np.sin(np.arctan2(z+.005,x-X+.035)*20),(X-.22,-.29,-.21),(X+.18,.29,.22),horn,h=.0054)
    piece(lambda x,y,z:ell(x,np.abs(y)-.155+.4*(z+.05),z+.35*(np.abs(y)-.15),X+.045,0,-.055,.030,.058,.017),(X-.02,-.25,-.16),(X+.11,.25,.04),skin,h=.0046)
    if t==1: piece(lambda x,y,z:ell(x,y,z,X-.11,0,.0,.085,.125,.130)-.010*np.abs(np.sin(np.arctan2(y,z)*6)*np.sin(x*70)),(X-.23,-.16,-.16),(X,.16,.16),plain('e8dcc0',.18,60),0,.9,h=.0055)
    else: piece(lambda x,y,z:np.maximum(np.abs(np.sqrt(y*y+z*z)-.118)-.020,np.abs(x-X+.10)-.050)-.006*np.maximum(0,np.cos(np.arctan2(y,z)*10)),(X-.18,-.16,-.16),(X-.02,.16,.16),two(met('steel' if t==3 else 'gold'),plain('1f97a4' if B else 'b41e34'),lambda x,y,z:sm(.026,.022,np.abs(x-X+.10))*(t!=3)),h=.0050)
    if t>=3: piece(lambda x,y,z:np.maximum(np.abs(ell(x,y,z,X+.03,0,.02,.150,.120,.138))-.008,np.maximum(np.abs(y)-.034+.12*np.abs(x-X-.10),np.maximum(X+.0-x,.02-z))),(X-.02,-.06,.0),(X+.2,.06,.18),met('gold') if t==3 else two(plain('1f97a4' if B else 'b41e34'),met('gold'),lambda x,y,z:sm(.018,.023,np.abs(y))),h=.0044)
    if t==4: piece(lambda x,y,z:chain(x,y,z,[(X+.05,0,.135,.012),(X+.02,0,.215,.030),(X-.05,0,.265,.032),(X-.125,0,.245,.018),(X-.15,0,.19,.004)],.02)-.004*np.sin((x-z)*260),(X-.19,-.05,.1),(X+.1,.05,.32),plain('2450d0' if B else 'd02030',.2,70),h=.0046)
def roof(t,tm):
    B=tm=='blue'; Z,E,H=AR['z'],AR['e'],AR['h']; L=math.hypot(E,H); ny,nz=H/L,E/L; XL=.57
    N=lambda y,z:np.abs(y)*ny+(z-Z)*nz; Q=lambda y,z:np.abs(y)*nz-(z-Z)*ny
    end=lambda x,s:np.maximum(np.abs(x)-XL,np.maximum(s-L,-.03-s))
    box_=((-XL-.05,-E-.08,Z-H-.09),(XL+.05,E+.08,Z+.07))
    if t==1:
        w=L/5; pal_=np.stack([rgb(c) for c in ('b8814a','a06c3a','c89458','94602f','b07842')])
        def f1(x,y,z): s=Q(y,z); k=np.clip(np.floor(s/w),0,4); o=.018*np.sin(k*2.7+(y>0)*1.3); d=np.maximum(np.abs(N(y,z)-.014*(((s/w)%1)-.5))-.018,np.abs(x-o)-XL+.022*np.abs(np.sin(k*1.9))); return np.maximum(d,np.maximum(s-L,-.03-s))
        def col(x,y,z): s=Q(y,z); k=np.clip(np.floor(s/w),0,4).astype(int); g=1+.13*np.sin(s*260+2.5*np.sin(x*8+k))+.06*FN(x,y,z,20); c=pal_[(k*2+(y>0)*3)%5]*g[...,None]; q=np.minimum((s/w)%1,1-(s/w)%1); c=cmix(c,cc('4a2a14',x),sm(.075,.03,q)*.85); nail=np.sqrt((np.abs(np.abs(x)-.40))**2+((s/w)%1-.5)**2*w*w); return cmix(np.clip(c,0,1),cc('3a3a40',x),sm(.013,.009,nail))
        piece(f1,*box_,col,h=.0072)
        # jamoa rangidagi mato tomga tashlangan
        ca,cb=('2f62b8','244f98') if B else ('bc2c36','93202b'); hem=lambda x:L-.075+.016*np.sin(x*42)
        def dr(x,y,z): s=Q(y,z); return smax(np.abs(N(y,z)-.030-.005*np.sin(x*55+s*5))-.010,np.maximum(np.abs(x)-.215,np.maximum(s-hem(x),-.05-s)),.005)
        def dc(x,y,z): s=Q(y,z); e=np.minimum(.215-np.abs(x),hem(x)-s); c=cmix(cc(ca,x),cc(cb,x),sm(.36,.42,np.abs((s/.075)%1-.5))); return cmix(c,cc('f0dcae',x),sm(.030,.024,e)*sm(.010,.014,e))
        piece(dr,*box_,dc,0,.85,h=.0062)
    elif t==2:
        cl=('2f62b8','244f98') if B else ('b02c34','8e2029')
        def sc(x,s): return L-.035+.030*np.abs(np.sin(x*pi/.115))
        def f(x,y,z): s=Q(y,z); d=np.abs(N(y,z)-.010*np.sin(s*pi/.115)*np.sin(x*pi/.142)*.7-.004)-.020; return smax(d,np.maximum(np.abs(x)-XL,np.maximum(s-sc(x,s),-.03-s)),.008)
        def col(x,y,z):
            s=Q(y,z); u=x/.142; v=s/.115; g=np.minimum(np.abs((u+v)%1-.5),np.abs((u-v)%1-.5)); c=cmix(cc(np.clip(rgb(cl[1])*.6,0,1),x),cc(cl[0],x),sm(.03,.10,g)); e=np.minimum(XL-np.abs(x),sc(x,s)-s); c=cmix(c,cc('efd9a0',x),sm(.052,.046,e)); c=cmix(c,cc('c0684a' if B else '3a2028',x),sm(.034,.030,e)*sm(.016,.020,e))
            st=np.sqrt((((u+v)%1-.5)*.1)**2+(((u-v)%1-.5)*.1)**2); m=sm(.013,.010,st)*(e>.06); return cmix(c,cc('d99a3c',x),m),.4*m,.75-.4*m
        piece(f,*box_,col,h=.0066)
    else:
        sx,sy=(.105,.088) if t==3 else (.095,.080); A=met('steel') if t==3 else None; base=None if t==3 else (('1aa3b4','157f9c') if B else ('c42238','951a30'))
        def cell(x,s): r=np.floor(s/sy); u=(x/sx+.5*(r%2))%1-.5; v=(s/sy)%1; return u,v,r
        def f(x,y,z):
            s=Q(y,z); u,v,r=cell(x,s); q=np.sqrt((u*sx)**2+(np.maximum(v-.35,0)*sy*1.05)**2)-.47*sx; rel=.016*v*sm(.006,-.012,q); return smax(np.abs(N(y,z)-rel*.5)-.016-rel*.5,end(x,s),.004)
        def col(x,y,z):
            s=Q(y,z); u,v,r=cell(x,s); q=np.sqrt((u*sx)**2+(np.maximum(v-.35,0)*sy*1.05)**2)-.47*sx; e=np.minimum(XL-np.abs(x),L-s); edge=sm(.050,.044,e)
            if t==3: c,m,ro=A(x,y,z); c=c*(.78+.45*v)[...,None]; c=cmix(c,cc('2e343c',x),sm(-.008,.002,q)*.9); riv=sm(.010,.007,np.sqrt((u*sx)**2+((v-.62)*sy)**2)); g=np.maximum(edge,riv); m=np.full(x.shape,.42)
            else: h=np.sin(r*12.9+np.floor(x/sx+.5*(r%2))*7.7)*.5+.5; c=cmix(cc(base[0],x),cc(base[1],x),h*.8)*(.85+.35*v)[...,None]; g=np.maximum(edge,sm(-.0125,-.0075,q)*sm(.012,.004,q)*.95); m=np.zeros(x.shape)
            c=cmix(np.clip(c,0,1),cc('eeb234',x),g); return c,m*(1-g)+.42*g,.34*np.ones(x.shape) if t==3 else .22+.12*g
        piece(f,*box_,col,h=.0062)
    tr=[woodc('7a4c26'),woodc('7a4c26'),met('gold'),met('gold')][t-1]
    piece(lambda x,y,z:np.maximum(np.sqrt(y*y+(z-Z-.012)**2)-.036-(.006*np.cos(x*70) if t>2 else 0),np.abs(x)-XL-.035),(-XL-.06,-.06,Z-.05),(XL+.06,.06,Z+.08),tr,h=.0058)
    for sx_ in (-1,1):   # peshtaxta
        piece(lambda x,y,z:smax(np.maximum(np.abs(N(y,z)+.022)-.040,np.abs(x-sx_*(XL+.004))-.018),np.maximum(Q(y,z)-L-.02,-.05-Q(y,z)),.004),(sx_*(XL+.004)-.03,-E-.08,Z-H-.09),(sx_*(XL+.004)+.03,E+.08,Z+.08),[woodc('8a5a30',1),woodc('8a5a30',1),met('gold'),met('gold')][t-1],h=.0060)
        if t>=2: piece(lambda x,y,z:sph(x,y,z,sx_*(XL+.06),0,Z+.012,.040 if t<4 else .046),(sx_*(XL+.06)-.06,-.06,Z-.05),(sx_*(XL+.06)+.06,.06,Z+.07),met('bronze' if t==2 else 'gold'),h=.0048)
def wheel(t,tm):
    B=tm=='blue'; r0=.212; wd=[woodc('9a6434',0,130),woodc('8a5429',0,130),woodc('70401f',0,130),None][t-1] or plain('1c7f9c' if B else '8e1c30',.08,40); R_=lambda x,z:np.sqrt(x*x+z*z)
    if t==1:
        piece(lambda x,y,z:smax(np.abs(y)-.026-.004*(np.abs(((x/.105)%1)-.5)<.44),R_(x,z)-r0,.008),(-.23,-.05,-.23),(.23,.05,.23),two(wd,plain('4a2a14'),lambda x,y,z:sm(.40,.47,np.abs(((x/.105)%1)-.5))*.0+(np.abs(R_(x,z)-.175)<.006)*.8),h=.0058)
        piece(lambda x,y,z:np.maximum(np.minimum(np.abs(x),np.abs(z))-.028,np.maximum(np.abs(y)-.043,R_(x,z)-.188)),(-.21,-.06,-.21),(.21,.06,.21),two(woodc('b98448'),plain('3a3a40'),lambda x,y,z:sm(.016,.012,np.sqrt((np.maximum(np.abs(x),np.abs(z))-.135)**2+np.minimum(np.abs(x),np.abs(z))**2))),h=.0056)
    else:
        def f(x,y,z):
            r=R_(x,z); a=np.arctan2(z,x); n=8; b=(a+pi/n)%(2*pi/n)-pi/n; sp=np.maximum(np.sqrt((r*np.sin(b))**2+(y*.85)**2)-(.0175+.006*np.sin(np.clip(r/.16,0,1)*pi)),r-.18); return smin(np.maximum(np.abs(r-.182)-.030,np.abs(y)-.033),sp,.012)
        piece(f,(-.23,-.06,-.23),(.23,.06,.23),two(wd,met('dark' if t<4 else 'gold'),lambda x,y,z:sm(.196,.201,R_(x,z))),h=.0054)
        if t>=3: piece(lambda x,y,z:np.maximum(np.abs(R_(x,z)-.182)-.012,np.abs(np.abs(y)-.034)-.006),(-.21,-.06,-.21),(.21,.06,.21),met('gold'),h=.0046,line=0)
    piece(lambda x,y,z:np.minimum(np.maximum(R_(x,z)-.050,np.abs(y)-.060),ell(x,np.abs(y),z,0,.060,0,.032,.030,.032)),(-.07,-.11,-.07),(.07,.11,.07),[plain('5a3a22'),met('bronze'),met('gold'),met('gold')][t-1],h=.0046)
def u_arava(R,tm,t=1):
    """qal'a buzar qo'chqor arava: ikki askar itaradi, tomi va boshi darajaga qarab o'zgaradi"""
    B=tm=='blue'; soldier(R,tm,t);
    wd=['9c6a38','8a5629','75451f','6a3a1c'][t-1]; D=woodc(wd); Dz=woodc(wd,2); Dy=woodc(wd,1); Z,E,H=AR['z'],AR['e'],AR['h']
    piece(lambda x,y,z:rbox(x,np.abs(y),z,(-.02,.262,.255),(.56,.032,.040),.010),(-.62,-.32,.19),(.58,.32,.32),D,h=.0066)
    piece(lambda x,y,z:rbox(np.abs(x),y,z,(.38,0,.215),(.034,.305,.032),.010),(-.45,-.34,.16),(.45,.34,.27),Dy,h=.0066)
    def post(x,y,z): a,b=np.abs(x),np.abs(y); return np.minimum(cone(a,b,z,(.44,.262,.27),(.44,.262,.70),.034),np.minimum(cone(a,b,z,(.44,.262,.62),(.44,.0,Z-.07),.030),cone(a,b,z,(.40,.262,.66),(.10,.262,.67),.024)))
    piece(post,(-.5,-.32,.24),(.5,.32,Z+.02),Dz,h=.0068)
    piece(lambda x,y,z:np.minimum(cone(x,np.abs(y),z,(-.44,.262,.40),(-.70,.262,.515),.024),cone(x,y,z,(-.70,-.36,.515),(-.70,.36,.515),.027)),(-.76,-.42,.35),(-.40,.42,.57),two(Dy,met('dark' if t<3 else 'gold'),lambda x,y,z:sm(.325,.33,np.abs(y))),h=.0060)
    if t==1: piece(lambda x,y,z:np.minimum(torus(np.abs(x)-.44,np.abs(y)-.262,z,(0,0,.33),.038,.011),np.minimum(torus(np.abs(x)-.44,np.abs(y)-.262,z,(0,0,.355),.038,.011),torus(np.abs(x)-.44,np.abs(y)-.262,z,(0,0,.38),.038,.011))),(-.52,-.33,.30),(.52,.33,.41),plain('d8bf88',.25,150),h=.0056)
    else: piece(lambda x,y,z:rbox(np.abs(x),np.abs(y),z,(.44,.262,.335),(.043,.043,.026),.006),(-.5,-.33,.29),(.5,.33,.38),met('dark' if t==2 else 'gold'),h=.0052)
    if t>=2:   # yon atlas
        fr=lambda x:.375+.016*np.abs(np.sin(x*pi/.06))
        def sd(x,y,z): return np.maximum(np.abs(np.abs(y)-.318-.010*np.sin(x*24+z*6))-.0085,np.maximum(np.abs(x)-.36,np.maximum(fr(x)-z,z-.665)))
        ik=ikatf(.135,('f0b02c','c23322','f1e6c0','2b8f8c') if B else ('e8a93a','8a1c2c','f1dcc0','3a2038'))
        piece(sd,(-.40,-.35,.35),(.40,.35,.69),two(ik,plain('f0c040' if t>2 else 'e6d2a0',.2,120),lambda x,y,z:np.maximum(sm(.415,.410,z),sm(.335,.342,np.abs(x)))),0,.8,h=.0056)
    roof(t,tm)
    if t>=3:
        b4=set(bpy.data.objects); shield(t,tm,.135); bpy.context.view_layer.update(); nw=[o for o in bpy.data.objects if o not in b4]
        for o in nw:
            d=o.copy(); bpy.context.scene.collection.objects.link(d); m=o.matrix_world.copy(); o.matrix_world=T(0,.345,.53)@RZ(PI/2)@m; d.matrix_world=T(0,-.345,.53)@RZ(-PI/2)@m
        fl='2450d0' if B else 'c01e34'; zt=Z+.40 if t==4 else Z+.34
        piece(lambda x,y,z:np.minimum(cone(x,y,z,(-.44,0,Z),(-.44,0,zt),.013),chain(x,y,z,[(-.44,0,zt,.022),(-.44,0,zt+.035,.014),(-.44,0,zt+.075,.002)],.005)),(-.5,-.05,Z-.02),(-.38,.05,zt+.1),met('gold'),h=.0046)
        def fg(x,y,z): u=np.clip((-.44-x)/.34,0,1); hh=.090*(1-.80*u); return np.maximum(np.abs(y-.035*np.sin(u*6.5)*u)-.008,np.maximum(np.abs(z-(zt-.10+.02*np.sin(u*5)))-hh,np.maximum(x+.445,-.78-x)))
        piece(fg,(-.80,-.08,zt-.24),(-.42,.08,zt+.03),two(plain(fl,.12,60),plain('f0c040'),lambda x,y,z:np.maximum(sm(.024,.019,np.abs(np.hypot(x+.53,z-zt+.10)-.028)),sm(.018,.010,.090*(1-.80*np.clip((-.44-x)/.34,0,1))-np.abs(z-zt+.10-.02*np.sin(np.clip((-.44-x)/.34,0,1)*5))))),0,.8,h=.0050)
    R.take('frame')
    # to'sin
    lg=woodc(['a87442','8f5c30','744520','6a3a1c'][t-1],0,110)
    def bands(x): return np.minimum(np.abs(x+.42),np.minimum(np.abs(x+.05),np.abs(x-.30)))
    piece(lambda x,y,z:np.maximum(np.sqrt(y*y+z*z)-.078-.016*sm(.032,.026,bands(x)) if t>1 else np.sqrt(y*y+z*z)-.080-.004*np.sin(np.arctan2(y,z)*5+x*9),np.abs(x+.04)-.56),(-.62,-.11,-.11),(.54,.11,.11),two(lg,met(['dark','bronze','gold','gold'][t-1]),lambda x,y,z:sm(.033,.029,bands(x))*(t>1)),h=.0060)
    piece(lambda x,y,z:np.minimum(cone(np.abs(x+.06),y,z,(.24,0,.05),(.24,0,.52),.011),np.minimum(torus(y,z,x+.30,(0,0,0),.090,.014),torus(y,z,x-.18,(0,0,0),.090,.014))),(-.36,-.12,-.12),(.24,.12,.54),plain('d8bf88',.25,150) if t<3 else plain('c8a860',.25,150),h=.0056)
    ramhead(t,tm); R.take('ram'); wheel(t,tm); R.take('wheel')

def u_dehqon(R,tm,t): townsman(R,tm,t); hoe(); R.take('wR')
def u_erkak(R,tm,t): townsman(R,tm,1)
def u_ayol(R,tm,t): townswoman(R,tm); basket(); R.take('wR')
def u_sipoh(R,tm,t): soldier(R,tm,t,w=1.05); sword(t); R.take('wR'); shield(t,tm); R.take('wL')
def u_nayza(R,tm,t):
    p=pal('sipoh',tm,t); B=tm=='blue'; p.update([dict(v='5d7a8a' if B else '6a3a2a',vt='3c5262' if B else '40201a',sash='c0684a' if B else '5a2430'),dict(cl='b0562e' if B else '7a2a4a',tr='e0b050'),dict(cl='c8862a' if B else '8a1c44',tr='f4e2a0' if B else 'e8bd58',band='e09a30' if B else '8a1c44'),dict(cl='1a8a96' if B else '4a1238',sc='18a0a8' if B else '8a1238',pl='18b0b4' if B else 'a01848',band='18a0a8' if B else '8a1238',strap='2a6a78' if B else '4a1c34')][t-1])
    soldier(R,tm,t,p,1,hat=(lambda:furhat('6a86a0' if B else '5a2a24','6b4a34',.31)) if t==1 else None); spear(t,tm); R.take('wR'); shield(t,tm,.15); R.take('wL')
def u_kamon(R,tm,t):
    archer(R,tm,t); bow(t); R.take('wL')
    for k,pu in enumerate((0,.11,.22)): bowstring(pu); R.take(f's{k}')
def u_pahlavon(R,tm,t): strongman(R,tm,t); mace(t); R.take('wR')
def u_tabib(R,tm,t): elder(R,tm,t); staff(t); R.take('wR')
def u_oqsoqol(R,tm,t): elder(R,tm,4); staff(4); R.take('wR')
def u_otliq(R,tm,t):
    p=pal('sipoh',tm,t); soldier(R,tm,t,p); spear(t,tm); R.take('wR'); horse(R,tm,t); shield(t,tm,.15); R.take('wL')
def p_dehqon(a,i,n):
    if a=='walk': p=walk(i,n); p.update(aR=.5,fR=1.4,asR=.1); J=joints(p); J['wR']=T(*J['handR'].translation)@RX(.18)@RY(-2.2)@RX(PI); return J
    if a=='idle': J=joints(dict(aR=.3,fR=.9,dz=.004*i)); J['wR']=T(*J['handR'].translation)@RX(.18)@RY(-2.1)@RX(PI); return J
    k=[-.2,.9,1.0,.2,-.35,-.3][i]; J=joints(dict(aR=1.2+1.5*k,aL=1.1+1.5*k,fR=.6,fL=.7,asL=-.5,asR=-.15,tl=.25-.35*k,lR=-.3,lL=.35,kR=.2,kL=.2,dz=-.02)); J['wR']=T(*J['handR'].translation)@RY(-(.1+1.95*k)); return J
def p_sipoh(a,i,n):
    if a=='walk': p=walk(i,n,arms=False); p.update(aR=.3-.3*S(2*PI*i/n),fR=1.2,aL=.5,fL=1.0)
    elif a=='idle': p=dict(aR=.2,fR=1.1,aL=.45,fL=1.0,dz=.004*i)
    else: k=[0,1,1.1,.3,-.4,-.2][i]; p=dict(aR=1.0+1.5*k,fR=.5+.5*max(0,k),aL=.7,fL=1.0,tw=.35*k,tl=.12-.1*k,lR=-.35,lL=.45,kR=.25,kL=.3,dz=-.03)
    J=joints(p,1.05); J['wR']=T(*J['handR'].translation)@RX(.16)@RY(-(.12+1.75*k) if a=='attack' else 0); J['wL']=J['torso']@T(.205,.16,.09)@RZ(.28); 
    if a!='attack': J['wR']=T(*J['handR'].translation)@RX(.42)@RY(-1.25)@RX(-1.15)
    return J
def p_nayza(a,i,n):
    if a=='walk': p=walk(i,n,arms=False); p.update(aR=.25,fR=1.35,aL=.5,fL=1); q=-.55
    elif a=='idle': p=dict(aR=.2,fR=1.3,aL=.4,fL=1,dz=.004*i); q=-1.2
    else: k=[-.5,-.8,.3,1,.8,.1][i]; p=dict(aR=.35+.75*k,fR=1.2-.9*max(0,k)+.2,aL=.6,fL=1,tw=.3*k+.1,tl=.1+.12*k,lR=-.4,lL=.5,kR=.2,kL=.4,dz=-.03,x=.05*k); q=0
    J=joints(p); h=J['handR'].translation; J['wR']=T(*h)@RY(q); J['wL']=J['torso']@T(.195,.16,.10)@RZ(.28); return J
def p_kamon(a,i,n):
    far=T(0,0,-500)
    if a=='walk': p=walk(i,n,arms=False); p.update(aR=-.4*S(2*PI*i/n),fR=.6,aL=.35,fL=.9)
    elif a=='idle': p=dict(aR=.15,fR=.4,aL=.3,fL=.8,dz=.004*i)
    else: k=[0,.5,1,1,0,0][i]; p=dict(yaw=-.9,aL=1.55,fL=0,asL=.75,aR=1.4,fR=.25+1.9*k,asR=-.55+.85*k,hd=0,lR=-.25,lL=.25)
    J=joints(p,.96); 
    if a=='attack': J['head']=J['head']@RZ(.8); W=T(*J['handL'].translation); pi=[0,1,2,2,0,0][i]
    else: W=J['handL']@RY(.5); pi=0
    J['wL']=W
    for k in range(3): J[f's{k}']=W if k==pi else far
    return J
def p_pahlavon(a,i,n):
    w=1.5
    if a=='walk': p=walk(i,n,.6,False); p.update(aR=.4,fR=1.7,aL=.7*S(2*PI*i/n),fL=.6,asL=.15,asR=.1); 
    elif a=='idle': p=dict(aR=.35,fR=1.6,asL=.2,fL=.4,dz=.005*i,asR=.1)
    else: k=[.1,.9,1.1,.3,-.5,-.3][i]; p=dict(aR=1.0+1.6*k,fR=.5+.5*max(0,k),aL=.9+1.3*k,fL=.7,asL=-.4,tl=.25-.45*k,lR=-.45,lL=.5,kR=.25,kL=.35,dz=-.04)
    J=joints(p,w); J['head']=J['head']@T(0,0,.03); J['wR']=T(*J['handR'].translation)@(RX(.45)@RY(-1.15) if a!='attack' else RX(.1)@RY(-(.15+1.8*k))); return J
def p_tabib(a,i,n):
    if a=='walk': p=walk(i,n,.45); p.update(aR=.7,fR=.75)
    elif a=='idle': p=dict(aR=.7,fR=.7,fL=.4,dz=.004*i)
    else: k=[0,.5,1,1,.6,.2][i]; p=dict(aR=.7+1.0*k,fR=.7-.3*k,aL=.6+1.3*k,fL=.5,tl=-.08*k)
    J=joints(p); J['wR']=T(*J['handR'].translation)@RY(.15); return J
def p_otliq(a,i,n):
    J={}; 
    if a=='walk': B=hjoints(J,i,n); k=0
    elif a=='idle': B=hjoints(J,0,1,False); k=0
    else: k=[-.5,-.8,.3,1,.8,.1][i]; B=hjoints(J,0,1,False,.12*max(0,k)+.02)
    p=dict(lR=1.15,lL=1.15,kR=1.0,kL=1.0,aR=.35+.6*k,fR=1.3-.8*max(0,k),aL=.5,fL=1.0,tl=.12+.1*k)
    Q=joints(p,1,0); H=B@T(-.03,0,.27)
    for s,n2 in ((-1,'R'),(1,'L')): Q['leg'+n2]=T(0,s*.1,0)@RX(s*.35)@Q['leg'+n2]; Q['shin'+n2]=Q['leg'+n2]@T(0,0,-.16)@RY(1.0)
    for q,m in Q.items(): J[q]=H@m
    J['wR']=T(*J['handR'].translation)@RY((-.25 if a!='attack' else .12)); J['wL']=J['torso']@T(.18,.19,.08)@RZ(.4); return J
def p_arava(a,i,n):
    O=T(.13,0,0); k=[-.08,-.26,-.12,.25,.20,.05][i] if a=='attack' else 0; t=2*PI*i/n; J={'frame':O@T(0,0,.008*S(2*t) if a=='walk' else 0)@RY(.010*S(t) if a=='walk' else -.05*max(0,k))}
    J['ram']=O@T(k,0,.455+.35*k*k)@RY(-.25*k if a=='attack' else .015*S(t)); r=PI/2*i/n if a=='walk' else 0; J['wheel']=[O@T(x,s*.345,.212)@RY(r) for x in (-.38,.38) for s in (-1,1)]
    for s,ph in ((-1,0),(1,PI)):
        if a=='walk': u=t+ph; p=dict(lR=.62*S(u),lL=-.62*S(u),kR=max(0,C(u))*.9+.10,kL=max(0,-C(u))*.9+.10,dz=.014*abs(C(u))-.03,lean=.34,aR=1.42,aL=1.42,fR=.18,fL=.18,hd=-.22)
        elif a=='idle': p=dict(lean=.12,aR=1.12,aL=1.12,fR=.30,fL=.30,lR=-.25,lL=.22,kR=.12,kL=.12,dz=-.015)
        else: p=dict(lean=.26+.7*k,aR=1.32+.3*k,aL=1.32+.3*k,fR=.25-.5*k,fL=.25-.5*k,lR=-.50,lL=.42,kR=.15,kL=.45,dz=-.05,hd=-.15)
        for q,m in joints(p).items(): J.setdefault(q,[]).append(O@T(-1.02 if a!='idle' else -.98,s*.175,0)@m)
    return J
def p_ayol(a,i,n):
    p=walk(i,n,.4) if a=='walk' else dict(dz=.004*i); p.update(aR=.9,fR=.9,aL=.9,fL=.9,asR=-.25,asL=-.25,lean=0); J=joints(p,.92); J['wR']=J['torso']@T(.24,0,.08); return J

p_erkak=lambda a,i,n: joints(dict(walk(i,n,.6)) if a=='walk' else dict(dz=.003*i,asR=.05,asL=.05,fR=.25,fL=.25))
U={'dehqon':(u_dehqon,p_dehqon,1.85),'erkak':(u_erkak,p_erkak,1.4),'sipoh':(u_sipoh,p_sipoh,1.95),'nayza':(u_nayza,p_nayza,2.72),'kamon':(u_kamon,p_kamon,1.66),'pahlavon':(u_pahlavon,p_pahlavon,2.1),'tabib':(u_tabib,p_tabib,2.05),'otliq':(u_otliq,p_otliq,2.76),'arava':(u_arava,p_arava,2.9),'oqsoqol':(u_oqsoqol,p_tabib,2.05),'ayol':(u_ayol,p_ayol,1.5)}
NW=8; NA=6
def stampR(R,J,W):
    """J[bo'g'in] ro'yxat bo'lsa, bo'lak bir necha marta qo'yiladi"""
    for j,o,m in R.parts:
        for q in (J[j] if isinstance(J[j],list) else (J[j],)): d=o.copy(); d.matrix_world=W@q@m; d.hide_render=False; bpy.context.scene.collection.objects.link(d)
def build(name,tm,t=1): R=Rig(); U[name][0](R,tm,t); return R
SC=1.15
def sheet(name,tm,t,scale=SC,smp=40):
    import time; t0=time.time()
    """bitta katta render: ustun = kadr, qator = yo'nalish"""
    LINE[0]=.0085; reset(smp,sun=3.9,amb=1.02); R=build(name,tm,t); t1=time.time(); cell=int(U[name][2]*PXU*scale/2)*2; u=cell/PXU/scale; anims=['idle']+['walk']*NW+['attack']*NA; idx=[0]+list(range(NW))+list(range(NA))
    if name in('ayol','erkak'): anims=anims[:1+NW]
    cols=len(anims)
    for d in range(DIRS):
        ang=d*PI/4
        for c,(a,i) in enumerate(zip(anims,idx)):
            J=U[name][1](a,i,NW if a=='walk' else NA); k=d*cols+c
            stampR(R,J,T(*(RIGHT*((c-(cols-1)/2)*u)-UP*((d-(DIRS-1)/2)*u)+CAMDIR*((k%7)*9-27)))@RZ(ang))
    t2=time.time(); R.hide(); w=cell*cols; h=cell*DIRS; camera(w,h,h/2+cell*.24,scale); bpy.context.scene.render.film_transparent=True
    f=f'{OUT}/u/{name}_{tm}_{t}'; t3=time.time(); render(f+'.png'); print('OK  qurish',round(t1-t0,1),'nusxa',round(t2-t1,1),'render',round(time.time()-t3,1)); json.dump(dict(cell=cell,cols=cols,ax=.5,ay=.74),open(f+'.json','w'))
def portrait(name,tm,t,size=420,ang=.42):
    LINE[0]=.0042; reset(96,sun=3.7,amb=1.0); R=build(name,tm,t); J=U[name][1]('idle',0,1); big=name in('otliq','arava'); stampR(R,J,RZ(ang+PI/4 if name!='otliq' else ang+PI/4+.45)); R.hide()
    s=bpy.context.scene; s.render.resolution_x=size; s.render.resolution_y=size; cam=s.camera; cam.data.ortho_scale={'otliq':1.92,'arava':2.15,'pahlavon':1.42,'nayza':1.34}.get(name,1.24)
    dv=Vector((C(math.radians(14))/math.sqrt(2),C(math.radians(14))/math.sqrt(2),S(math.radians(14)))); cam.rotation_euler=(-dv).to_track_quat('-Z','Y').to_euler(); cam.location=Vector((0,0,{'otliq':.86,'arava':.72,'nayza':.62}.get(name,.575)))+dv*20
    render(f'{OUT}/p/{name}_{tm}_{t}.png')
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; os.makedirs(f'{OUT}/u',exist_ok=True); os.makedirs(f'{OUT}/p',exist_ok=True); import time
    for j in a[1:]:
        n,tm,t=j.split(':'); t0=time.time()
        for m,f,q in (('p',portrait,f'{OUT}/p/{n}_{tm}_{t}.png'),('s',sheet,f'{OUT}/u/{n}_{tm}_{t}.json')):
            if m in a[0] and not ('k' in a[0] and os.path.exists(q)): f(n,tm,int(t))
        print('OK',j,round(time.time()-t0,1),flush=True)
