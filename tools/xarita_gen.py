"""Yurish xaritasi: relyef, rang, daraxt joylari va viloyat chegaralari (hammasi o'zimizniki, sun'iy yo'ldosh surati ishlatilmaydi).
python xarita_gen.py  -> out/x/{h.npy,rang.png,joy.json}, ../src/xarita.ts ; keyin ./r.sh xarita ; python pack.py m"""
import numpy as np, json, os
from PIL import Image, ImageDraw
H0=os.path.dirname(os.path.abspath(__file__)); O=H0+'/out/x'; W,H=3000,1760; Q=1.5; MX,MT,MB=90,210,270
NU,NV=int((W+2*MX)/Q),int((H+MT+MB)/Q); U=(np.arange(NU)*Q-MX)[None,:].repeat(NV,0).astype('f4'); V=(np.arange(NV)*Q-MT)[:,None].repeat(NU,1).astype('f4')
HOME=(1440,890)
C=dict(nurota=(1470,610),gijduvon=(1200,770),buxoro=(1110,1000),qorakol=(925,1185),xiva=(600,985),urganch=(385,715),qarshi=(1375,1230),shahrisabz=(1660,1205),termiz=(1800,1500),jizzax=(1975,745),toshkent=(2190,480),qoqon=(2420,740),andijon=(2720,600),samarqand=(1715,985))
ALL=dict(karmana=HOME,**C)
def up(a,shape=(NV,NU)): return np.asarray(Image.fromarray(a.astype('f4'),'F').resize((shape[1],shape[0]),Image.BICUBIC))
def fbm(cell,octs=4,seed=0,shape=(NV,NU),ridge=False):
    r=np.random.default_rng(seed); out=np.zeros(shape,'f4'); amp=1;tot=0; c=cell/Q
    for _ in range(octs):
        g=r.random((max(2,int(shape[0]/c)+3),max(2,int(shape[1]/c)+3))).astype('f4'); big=up(g,(int(g.shape[0]*c)+1,int(g.shape[1]*c)+1)); k=int(c//2); n=big[k:k+shape[0],k:k+shape[1]]*2-1
        out+=amp*((1-2*np.abs(n)) if ridge else n); tot+=amp; amp*=.5; c/=2
        if c<2: break
    return out/tot
def cr(p,n=10):
    p=[np.array(q,float) for q in p]; p=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=p[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[p[-2]])
S6=4; WU=fbm(170,4,1); WV=fbm(170,4,2); u6,v6=(U+WU*16)[::S6,::S6],(V+WV*16)[::S6,::S6]; u6b,v6b=(U+WU*60)[::S6,::S6],(V+WV*60)[::S6,::S6]
def dist(pts,warp=0):
    x,y=(u6b,v6b) if warp else (u6,v6); d=np.full(x.shape,1e9,'f4')
    for (a,b),(c,e) in zip(pts,pts[1:]):
        dx,dy=c-a,e-b; t=np.clip(((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy+1e-6),0,1); d=np.minimum(d,np.hypot(x-a-t*dx,y-b-t*dy))
    return up(d)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---------------- suvlar
RIV=dict(
 amu=([(3080,1500),(2760,1440),(2480,1500),(2200,1590),(1960,1600),(1700,1585),(1500,1500),(1280,1420),(1060,1350),(890,1285),(790,1130),(715,960),(610,830),(520,690),(455,560),(400,450)],17),
 sir=([(3080,690),(2860,700),(2660,700),(2520,640),(2340,630),(2170,630),(2060,560),(1985,430),(1830,300),(1560,215),(1240,190),(930,150),(680,190),(500,290)],15),
 zar=([(2420,985),(2200,985),(2020,985),(1880,900),(1720,880),(1580,850),(1470,800),(1330,820),(1210,880),(1060,890),(1000,1020),(960,1080)],8),
 qash=([(1850,1160),(1740,1130),(1560,1190),(1460,1290),(1300,1300),(1180,1250)],6),
 chir=([(2480,330),(2330,430),(2250,540),(2120,600)],7),
 surx=([(1960,1230),(1930,1380),(1900,1500),(1890,1600)],6))
RP={k:cr(p) for k,(p,_) in RIV.items()}
aral=(np.hypot((U+WU*75-255)/245,(V+WV*75-330)/215)-1)*220
ayd=(np.hypot((U+WU*50-1760)/125,(V+WV*30-575-(U-1760)*-.12)/30)-1)*36
water=np.minimum(aral,ayd)
for k,(p,w) in RIV.items():
    d=dist(RP[k]); pp=RP[k]; water=np.minimum(water,d-w*(1+.25*WU))
# ---------------- yo'llar
RD=[('karmana','nurota'),('karmana','gijduvon'),('gijduvon','buxoro'),('buxoro','qorakol'),('qorakol','xiva'),('xiva','urganch'),('buxoro','qarshi'),('qarshi','shahrisabz'),('qarshi','termiz'),('karmana','samarqand'),('samarqand','shahrisabz'),('samarqand','jizzax'),('jizzax','toshkent'),('jizzax','qoqon'),('toshkent','qoqon'),('qoqon','andijon')]
via={('jizzax','qoqon'):[(2200,745)],('qorakol','xiva'):[(845,1165),(730,1100)],('toshkent','qoqon'):[(2330,560)],('qarshi','termiz'):[(1530,1370),(1650,1470)],('samarqand','jizzax'):[(1860,850)],('xiva','urganch'):[(470,860)],('buxoro','qarshi'):[(1220,1150)]}
road=np.full((NV,NU),1e9,'f4'); RDP={}
for a,b in RD:
    p=cr([ALL[a],*via.get((a,b),[]),ALL[b]],14); RDP[a+'-'+b]=p; road=np.minimum(road,dist(p))
cityd=np.min([np.hypot(U-x,(V-y)*1.25) for x,y in ALL.values()],0)
# ---------------- tog'lar: (nuqtalar, balandlik, kenglik)
MT_=[([(2360,300),(2520,330),(2690,410),(2880,430),(3090,480)],2.9,125),([(2380,60),(2600,140),(2800,170),(3090,250)],3.2,140),([(2660,150),(2720,400)],2.3,90),
 ([(2110,890),(2280,850),(2480,880),(2700,850),(2900,880),(3090,860)],2.3,82),([(2080,1100),(2260,1070),(2480,1120),(2700,1050),(2900,1100),(3090,1060)],3.3,125),([(2270,1330),(2450,1280),(2640,1320),(2850,1260),(3090,1310)],2.9,115),([(2560,880),(2600,1090),(2540,1290)],2.4,95),([(2860,1080),(2840,1290)],2.6,100),
 ([(1800,1230),(1815,1350)],1.35,62),([(1580,730),(1690,770),(1810,785)],1.1,52),([(2040,1790),(2300,1720),(2560,1740),(2800,1690),(3090,1720)],2.5,125),([(-80,1560),(160,1640),(420,1660),(640,1750),(900,1810)],2.1,125),([(1950,140),(2090,220),(2200,210)],1.2,66),([(1130,470),(1240,500)],.6,46),([(820,640),(890,660)],.55,40)]
mt=np.zeros((NV,NU),'f4'); rn=fbm(95,5,7,ridge=True); rn2=fbm(38,3,8,ridge=True)
for p,h,w in MT_:
    d=dist(cr(p),1); f=np.clip(1-d/(w*1.95),0,1); mt=np.maximum(mt,h*f**1.45*(.34+1.0*np.clip(rn*.95+.42,0,1.15)**1.25)+.30*rn2*f**1.5*min(1,h/2))
flat=sm(75,190,cityd)*sm(6,34,road)*sm(2,60,water); mt*=np.maximum(flat,0)
# ---------------- iqlim: cho'l / voha / dasht
n1,n2,n3=fbm(260,4,11),fbm(70,4,12),fbm(18,3,13)
des=lambda x,y,rx,ry:np.exp(-(((U-x)/rx)**2+((V-y)/ry)**2)*1.0)
desert=np.clip(1.4*des(860,540,430,290)+1.45*des(520,1380,600,290)+.95*des(1200,520,260,170)+.8*des(120,1000,260,230)+.65*des(1400,1420,280,120)+.35*des(1650,430,280,120)+.28*n1,0,1)
wet=np.exp(-np.maximum(water,0)/52)*(aral>40)+.95*np.exp(-(cityd/150)**2)+.35*np.exp(-np.maximum(aral,0)/40); desert=np.clip(desert-wet*1.15,0,1); desert=sm(.22,.62,desert+.12*n2)
rel=.10*fbm(120,3,21); dw=U*.045+V*.075+3.2*fbm(150,3,22); dune=(np.abs((dw/np.pi)%2-1)**1.6)*.26*desert*sm(40,130,cityd)*sm(8,26,road)*sm(6,40,water)
h=np.maximum(mt,0)+(rel+.10+.05*n2*(1-desert))*sm(50,150,cityd)*sm(6,24,road)+dune
h=np.where(water<0,-.10,h*sm(0,26,water)-.10*(1-sm(0,9,water)))
# ---------------- rang
hx=lambda c:np.array([int(c[i:i+2],16) for i in (0,2,4)],'f4')/255
def mix(a,b,t): t=np.clip(t,0,1)[...,None]; return a*(1-t)+b*t
g=mix(hx('86a93a')[None,None],hx('648a2c')[None,None],sm(-.25,.3,n1+n2*.4)); g=mix(g,hx('a6b84a')[None,None],sm(.12,.45,n2)*.7)
dry=sm(-.1,.5,n1*.9+n2*.5+.15)*(1-np.clip(wet,0,1)); g=mix(g,hx('bdb05a')[None,None],dry*.62)
sand=mix(hx('ecc67c')[None,None],hx('dba95c')[None,None],sm(-.3,.35,n2+n1*.4)); sand=mix(sand,hx('f7dda0')[None,None],sm(.12,.24,dune)*.55)
c=mix(g,sand,desert)
rock=mix(hx('a88c62')[None,None],hx('86705a')[None,None],sm(-.3,.4,n2+n3*.6)); gy,gx=np.gradient(h); slope=np.hypot(gx,gy)
c=mix(c,rock,sm(.55,1.15,mt+.25*n2)); c=mix(c,hx('6e5c4e')[None,None],sm(.05,.12,slope)*sm(.6,1.2,mt)*.6); c=mix(c,hx('f6f9ff')[None,None],sm(2.2,2.55,mt+.35*n2+.2*n3)); c=mix(c,hx('7d9c3a')[None,None],sm(.12,.4,mt)*(1-sm(.5,.85,mt+.2*n2))*.7*(1-desert))
# ekin dalalari
im=Image.new('RGBA',(NU,NV)); dr=ImageDraw.Draw(im); R=np.random.default_rng(5); FC=['d8b83c','e6cf5e','7fae34','a7c84a','94753e','c9a23a']; fields=0; occ=[]
at=lambda a,x,y:a[int(np.clip((y+MT)/Q,0,NV-1)),int(np.clip((x+MX)/Q,0,NU-1))]
for _ in range(14000):
    x,y=R.uniform(0,W),R.uniform(0,H); cd=at(cityd,x,y); wa=at(water,x,y)
    if not(30<wa<120 or 95<cd<190) or cd<88 or wa<26 or at(road,x,y)<26 or at(mt,x,y)>.12 or at(aral,x,y)<120 or any(abs(x-a)<44 and abs(y-b)<34 for a,b in occ): continue
    occ.append((x,y)); a=R.uniform(-.35,.35); w,hh=R.uniform(30,42),R.uniform(20,28); ca,sa=np.cos(a),np.sin(a)
    P=lambda p,q:((x+p*ca-q*sa+MX)/Q,(y+(p*sa+q*ca)*.8+MT)/Q); col=hx(R.choice(FC)); cc=lambda k:tuple(int(np.clip(z*k,0,1)*255) for z in col)+(235,)
    dr.polygon([P(-w/2-2,-hh/2-2),P(w/2+2,-hh/2-2),P(w/2+2,hh/2+2),P(-w/2-2,hh/2+2)],fill=(108,128,48,220)); dr.polygon([P(-w/2,-hh/2),P(w/2,-hh/2),P(w/2,hh/2),P(-w/2,hh/2)],fill=cc(1))
    for i in range(1,6): q=-hh/2+hh*i/6; dr.line([P(-w/2,q),P(w/2,q)],fill=cc(.8),width=2)
    fields+=1
    if fields>230: break
f=np.asarray(im).astype('f4')/255; c=mix(c,f[...,:3],f[...,3])
c=mix(c,hx('d9b478')[None,None],1-sm(42,78,cityd+n2*22)); c=mix(c,hx('a97f46')[None,None],(1-sm(7.5,11,road+n3*3))*.75); c=mix(c,hx('ecd096')[None,None],1-sm(4.5,8,road+n3*2.5))
c=mix(c,hx('ead9a0')[None,None],(1-sm(3,11,water+n3*4))*.85); c=mix(c,hx('6f8f38')[None,None],sm(8,14,water)*(1-sm(14,30,water+n2*14))*.55*(aral>60))
wc=mix(hx('59cfd0')[None,None],hx('1f86b4')[None,None],sm(2,40,-water)); wc=mix(wc,hx('186a9c')[None,None],sm(60,170,-water)); wc=mix(wc,hx('e9fbf6')[None,None],(1-sm(1,3.4,-water+n3*1.5))*.8); wav=sm(.42,.6,fbm(26,2,31)*.9+.25*np.sin(V*.16+3*n2)); wc=mix(wc,hx('8fe0e2')[None,None],wav*.32*sm(12,30,-water))
c=np.where((water<0)[...,None],wc,c*(1+.07*n3)[...,None]*(1+.05*fbm(6,1,41))[...,None])
Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(O+'/rang.png'); np.save(O+'/h.npy',h[::2,::2].astype('f4'))
# ---------------- narsalar: tur, x, y, balandlik, o'lcham
it=[]; ex=[]
def put(k,x,y,s): it.append([k,round(float(x),1),round(float(y),1),round(float(at(h,x,y)),3),round(float(s),2)])
fo=fbm(110,3,51); fm=f[...,3]
for _ in range(90000):
    x,y=R.uniform(-60,W+60),R.uniform(-120,H+150)
    if at(water,x,y)<9 or at(road,x,y)<15 or at(cityd,x,y)<84 or at(fm,x,y)>.1: continue
    m,d,w_,k=at(mt,x,y),at(desert,x,y),at(water,x,y),at(fo,x,y); r=R.random()
    if .25<m<1.35 and k>-.05 and r<.75: t='archa'
    elif m>.2: continue
    elif d>.6:
        if r>.02: continue
        t='buta' if R.random()<.8 else 'tosh'
    elif d<.35 and k>.16: t=R.choice(['chinor','chinor','terak','meva'])
    elif w_<40 and r<.25: t=R.choice(['terak','meva','chinor'])
    elif r<.02: t='chinor'
    else: continue
    if any((x-a)**2+((y-b)*1.4)**2<q for a,b,q in ex[-900:]): continue
    ex.append((x,y,150 if t!='archa' else 110)); put(t,x,y,R.uniform(.8,1.25))
    if len(it)>3000: break
nt=len(it)
for (x0,y0) in ALL.values():   # shahar atrofidagi qishloqlar
    n=0
    for _ in range(400):
        a=R.uniform(0,6.28); r=R.uniform(88,165); x,y=x0+np.cos(a)*r,y0+np.sin(a)*r*.8
        if at(water,x,y)<14 or at(road,x,y)<15 or at(fm,x,y)>.1 or at(mt,x,y)>.15 or any((x-a)**2+(y-b)**2<650 for _,a,b,_,_ in it[nt:]): continue
        put('uy',x,y,R.uniform(.85,1.15)); n+=1
        if n>6: break
for x,y in ((1010,330),(1330,320),(1560,360),(2010,330),(760,330),(130,820),(1120,620)): 
    for dx,dy in ((0,0),(34,12),(-20,24)): put('otov',x+dx,y+dy,1)
q=RDP['qorakol-xiva']; 
for i in range(5): p=q[int(len(q)*.70)+i*2]; put('tuya',p[0],p[1]-2,1)
q=RDP['buxoro-qarshi'];
for i in range(4): p=q[int(len(q)*.55)+i*2]; put('tuya',p[0],p[1]-2,1)
for x,y in ((215,300),(330,400),(140,410)): put('qayiq',x,y,1)
# ko'priklar: yo'l suvni kesgan joylar
br=[]
for p in RDP.values():
    ins=[i for i in range(len(p)) if at(water,*p[i])<1]
    fine=np.array([p[i]+(p[i+1]-p[i])*t for i in range(len(p)-1) for t in np.linspace(0,1,8,endpoint=False)]); w_=[at(water,*z)<2 for z in fine]; i=0
    while i<len(w_):
        if w_[i]:
            j=i
            while j<len(w_) and w_[j]: j+=1
            a,b=fine[max(0,i-1)],fine[min(len(fine)-1,j)]; br.append([*map(float,a),*map(float,b)]); i=j
        i+=1
json.dump(dict(it=it,br=br),open(O+'/joy.json','w'))
# ---------------- viloyatlar: buzilgan Voronoy, G px katak
G=10; gu,gv=np.meshgrid(np.arange(G/2,W,G),np.arange(G/2,H,G)); wu,wv=[np.array([[at(z,a,b) for a,b in zip(r1,r2)] for r1,r2 in zip(gu,gv)]) for z in (WU,WV)]; wat=np.array([[at(aral,a,b) for a,b in zip(r1,r2)] for r1,r2 in zip(gu,gv)])
D=np.array([np.hypot(gu+wu*90-x,(gv+wv*90-y)*1.12) for x,y in ALL.values()]); lab=D.argmin(0); mn=D.min(0); lab[(mn>285+40*wu)|(wat<6)|(gu<25)|(gu>W-25)|(gv<25)|(gv>H-25)]=-1
sh={}
for i,(k,(cx,cy)) in enumerate(ALL.items()):
    m=np.zeros((lab.shape[0]+2,lab.shape[1]+2),bool); st=[(int(cy//G)+1,int(cx//G)+1)]; L=np.pad(lab==i,1)
    while st:
        a,b=st.pop()
        if L[a,b] and not m[a,b]: m[a,b]=1; st+=[(a+1,b),(a-1,b),(a,b+1),(a,b-1)]
    e={}
    for a,b in zip(*np.nonzero(m)):
        for da,db,p,q_ in ((-1,0,(b,a),(b+1,a)),(0,1,(b+1,a),(b+1,a+1)),(1,0,(b+1,a+1),(b,a+1)),(0,-1,(b,a+1),(b,a))):
            if not m[a+da,b+db]: e.setdefault(p,[]).append(q_)
    best=[]
    while e:
        s0=next(iter(e)); c_=s0; lp=[]
        while c_ in e:
            lp.append(c_); n_=e[c_].pop()
            if not e[c_]: del e[c_]
            c_=n_
        if len(lp)>len(best): best=lp
    P_=(np.array(best,float)-1)*G
    for _ in range(3): P_=(np.roll(P_,1,0)+2*P_+np.roll(P_,-1,0))/4
    P_=np.stack([sum(np.roll(P_,j,0) for j in range(-2,3))/5][0:1])[0][::2]; mid=(P_+np.roll(P_,-1,0))/2; r=lambda z:f'{z[0]:.0f} {z[1]:.0f}'
    sh[k]='M'+r(mid[-1])+''.join(f'Q{r(P_[j])} {r(mid[j])}' for j in range(len(P_)))+'Z'
def pth(p,a,b,rev=False): p=p[a:b]; p=p[::-1] if rev else p; p=p[::3]; return 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in p)
ts=f"""// tools/xarita_gen.py yaratadi, qo'lda o'zgartirmang. Koordinatalar xarita pikselida
export const MW = {W}, MH = {H};
export const MPOS: Record<string, [number, number]> = {json.dumps(ALL)};
/** viloyat chegaralari (SVG yo'li) */
export const MREG: Record<string, string> = {json.dumps(sh,indent=1)};
/** qo'shni viloyatlar: yo'l bilan bog'langan */
export const MROAD: [string, string][] = {json.dumps(RD)};
export const MRIV: Record<string, string> = {json.dumps(dict(amu=pth(RP['amu'],68,112,True),sir=pth(RP['sir'],72,118,True)))};
"""
open(H0+'/../src/xarita.ts','w',encoding='utf8').write(ts); print('narsa',len(it),'daraxt',nt,'dala',fields,'koprik',len(br),{k:len(v) for k,v in sh.items()})
