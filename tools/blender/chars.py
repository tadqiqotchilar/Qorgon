"""Qahramonlar: namunalardagi o'zbek askari, kamonchisi va oddiy xalq. Old tomon +X, chap qo'l +Y"""
from sdf import *
pi=math.pi
SK='e2a578'; SKD='c07f55'; HR='2b1a12'
FN=lambda x,y,z,f=60,s=0:(np.sin(x*f+s)*np.sin(y*f*1.13+1.3+s)*np.sin(z*f*.93+2.1+s))
def wr(x,y,z,a=.003):
    """tabiiy mato burmasi"""
    t=np.arctan2(y,x); return a*(.62*np.sin(z*82+2.1*np.sin(t+1.1)+1.3*np.sin(t*2))+.38*np.sin(z*47-t*1.7+2*np.sin(z*30)))
# ------------------------------------------------ rang naqshlari
def plain(c,var=.07,f=38):
    return lambda x,y,z: np.clip(cc(c,x)*(1+var*FN(x,y,z,f))[...,None],0,1)
def damask(c,c2=None,n=9,sz=.030):
    """atlas gulli mato: xira naqsh"""
    a=rgb(c); b=rgb(c2) if c2 else np.clip(a*1.28+.06,0,1)
    def f(x,y,z):
        u=np.arctan2(y,x)*.125/sz*2; v=z/sz*2; q=np.abs((u*.5)%1-.5)*2+np.abs((v*.42)%1-.5)*2; m=sm(.42,.34,q)+sm(.78,.72,q)*sm(.56,.62,q); return cmix(cc(a,x),cc(b,x),np.clip(m,0,1)*.5)
    return f
def quilt(c,sz=.036):
    a=rgb(c)
    def f(x,y,z):
        u=np.arctan2(y,x)*.125/sz; v=z/sz; q=np.minimum(np.abs((u+v)%1-.5),np.abs((u-v)%1-.5)); return cmix(cc(a*.55,x),cc(a,x),sm(.03,.1,q))
    return f
def stripes(cs,n=26,ax='t'):
    """chopon yo'llari; ax: t-aylana bo'ylab, z-bo'yi bo'ylab"""
    P=np.stack([rgb(c) for c in cs])
    def f(x,y,z):
        u=(np.arctan2(y,x)/(2*pi)*n if ax=='t' else z*n*1.2)%1; k=np.minimum((u*len(cs)).astype(int),len(cs)-1); return P[k]
    return f
def ikat(sz=.075,cs=('f0b02c','c23322','e9dcae','2b8f8c')):
    A,B,C2,D=[rgb(c) for c in cs]
    def f(x,y,z,ax=None):
        u=np.arctan2(y,x)*.13/sz*.95; v=z/sz*.62; row=np.floor(v); u=u+.5*(row%2); fu=np.abs(u%1-.5)*2; fv=np.abs(v%1-.5)*2; j=.05*np.sin(z*420)+.03*np.sin(z*910); m=fu+fv*.95+j
        c=cc(A,x); c=cmix(c,cc(B,x),((m<.86)&(m>.6)).astype(F32)); c=cmix(c,cc(C2,x),((m<=.6)&(m>.45)).astype(F32)); c=cmix(c,cc(D,x),((m<=.45)&(m>.2)).astype(F32)); c=cmix(c,cc(B,x),(m<=.2).astype(F32)); return c
    return f
MET=dict(steel=('aab4c0','56606e'),bronze=('b57a40','5e361c'),gold=('e8a526','7c4a12'),dark=('6b727e','32373f'))
def met(kind,var=.1,f=45):
    a,b=[rgb(c) for c in MET[kind]]
    def g(x,y,z): t=np.clip(.12+var*FN(x,y,z,f),0,1); return cmix(cc(a,x),cc(b,x),t),.42,.34
    return g
def engr(kind,sz=.03):
    """o'yma naqshli metall"""
    a,b=[rgb(c) for c in MET[kind]]
    def g(x,y,z): u=np.arctan2(y,x)*.12/sz; v=z/sz; q=np.abs(np.cos(u*2*pi)+np.cos(v*2*pi)); return cmix(cc(a,x),cc(b,x),(sm(.32,.18,q)*.55)),.42,.34
    return g
def two(ca,cb,mask):
    """mask(x,y,z)->0..1 : ikkinchi rang ulushi"""
    def f(x,y,z):
        A,B=ca(x,y,z),cb(x,y,z); t=mask(x,y,z)
        if isinstance(A,tuple) or isinstance(B,tuple):
            A=A if isinstance(A,tuple) else (A,0,.75); B=B if isinstance(B,tuple) else (B,0,.75); return cmix(A[0],B[0],t),A[1]*(1-t)+B[1]*t,A[2]*(1-t)+B[2]*t
        return cmix(A,B,t)
    return f
# ------------------------------------------------ yuz
def fhead(x,y,z,fem=0):
    d=ell(x,y,z,-.004,0,.165,.103,.099,.104); d=smin(d,ell(x,y,z,.022,0,.09,.076,.076-.006*fem,.078),.045); d=smin(d,sph(x,y,z,.066,0,.036+.006*fem,.03-.006*fem),.035)
    ay=np.abs(y); d=smin(d,ell(x,ay,z,.055,.043,.086,.034,.032,.03),.03)
    if not fem: d=smin(d,cone(x,ay,z,(.086,0,.152),(.074,.055,.153),.013,.010),.016)
    d=-smin(-d,sph(x,ay,z,.121,.04,.128,.023),.014)
    n=cone(x,y,z,(.094,0,.14),(.118,0,.1),.009,.0165-.004*fem); n=smin(n,sph(x,ay,z,.103,.0135,.096,.0115-.002*fem),.008); d=smin(d,n,.011)
    return d
def fface(x,y,z,fem=0):
    d=fhead(x,y,z,fem); ay=np.abs(y); d=smin(d,ell(x,y,z,.093,0,.064,.014,.026,.0065+.002*fem),.006); d=-smin(-d,cone(x,ay,z,(.112,0,.0665),(.1,.024,.0675+.003*fem),.0022),.004)
    e=ell(x,ay,z,-.006,.101,.118,.02,.012,.031); e=-smin(-e,ell(x,ay,z,.002,.113,.12,.011,.008,.02),.005); d=smin(d,e,.008); return smin(d,cone(x,y,z,(-.012,0,.05),(-.016,0,-.05),.052,.056),.03)
def face(fem=0,mood=0,skin=SK):
    """mood: 0 xotirjam, 1 jiddiy"""
    s=rgb(skin); dk=rgb(SKD)
    def col(x,y,z):
        c=cc(s,x); ay=np.abs(y); ch=np.exp(-(((x-.07)/.05)**2+((ay-.052)/.022)**2+((z-.084)/.02)**2)); c=cmix(c,cc('e07f62',x),ch*(.5 if fem else .32)); no=np.exp(-(((x-.125)/.02)**2+(y/.016)**2+((z-.098)/.016)**2)); c=cmix(c,cc('dd8560',x),no*.45)
        zz=z-(.16 if fem else .06*(1-mood))*(ay-.008); lp=sm(1.15,.8,np.sqrt((y/(.030 if fem else .027))**2+((zz-.0655)/(.0095 if fem else .007))**2))*(x>.08); c=cmix(c,cc('c2414a' if fem else 'b56a52',x),lp*.9); ml=sm(.0035,.0012,np.abs(zz-.067))*(ay<.022)*(x>.08); c=cmix(c,cc('6e2f26',x),ml)
        sk=np.exp(-(((ay-.04)/.024)**2+((z-.131)/.014)**2))*(x>.05); return cmix(c,cc(dk,x),sk*.45)
    piece(lambda x,y,z:fface(x,y,z,fem),(-.13,-.13,-.06),(.15,.13,.285),col,0,.55,h=.0034)
    def eye(x,y,z):
        ay=np.abs(y); c=cc('f7f3ea',x); r=np.sqrt((ay-.0380)**2+(z-.1285)**2); c=cmix(c,cc('4a2814',x),sm(.0132,.0114,r)); c=cmix(c,cc('0c0605',x),sm(.0082,.0066,r)); c=cmix(c,cc('ffffff',x),sm(.0042,.0028,np.sqrt((y-(np.sign(y)*.0385+.004))**2+(z-.133)**2))); return cmix(c,cc('1a0c08',x),sm(.0112,.0132,z-.1285+(.12*(ay-.0385) if fem else 0)))
    piece(lambda x,y,z:ell(x,np.abs(y),z,.081,.0385,.1285,.0215,.0215,.0165+.002*fem),(.05,-.07,.1),(.115,.07,.155),eye,0,.18,h=.0021,line=0)
    i_,o_=((.158,.154) if not mood else (.150,.158)); m_=.1635 if not mood else .160; br=.0048 if fem else .0085; piece(lambda x,y,z:np.minimum(cone(x,np.abs(y),z,(.1035,.017,i_),(.0985,.042,m_),br,br*.95),cone(x,np.abs(y),z,(.0985,.042,m_),(.081,.064,o_),br*.95,br*.45)),(.05,-.09,.12),(.13,.09,.19),plain(HR),h=.0027,line=0)
def hair(kind='short',c=HR):
    def f(x,y,z):
        d=fhead(x,y,z)-.009+.0025*np.sin(np.arctan2(y,x)*26+z*30); top=np.where(x>.0,.205,.0); ay=np.abs(y); line=np.where(x>-.012,.122+.088*sm(.040,.066,x),.122-.092*sm(-.012,-.05,x)); d=smax(d,line-z,.006); d=smax(d,-(ell(x,ay,z,.0,.105,.115,.026,.03,.036)),.004)
        if kind=='long': b=ell(x,y,z,-.035,0,.06,.085,.112,.1); b=smax(b,x-.028,.01); d=smin(d,b+.004*np.sin(np.arctan2(y,x)*22),.02); d=smax(d,-(z+.045)+.012*np.sin(y*120),.006)
        return d
    piece(f,(-.15,-.14,-.07),(.13,.14,.3),plain(c,.18,70),h=.0045)
def beard(full=1,c=HR):
    def f(x,y,z):
        ay=np.abs(y); d=1.0
        mu=np.minimum(cone(x,ay,z,(.114,.0,.0845),(.105,.022,.0795),.0085,.009),cone(x,ay,z,(.105,.022,.0795),(.09,.042,.062),.009,.004)); d=mu
        if full:
            b=fhead(x,y,z)-.011*full+.002*np.sin(y*230)*np.sin(z*60); top=.055+np.maximum(0,.074-x)*1.15; b=smax(b,z-top,.008); b=smax(b,-(ell(x,y,z,.115,0,.067,.04,.021,.0085)),.004); b=smin(b,cone(x,y,z,(.072,0,.03),(.07,0,.004-.03*(full-1)),.03,.014),.02); b=smax(b,-(x+.02),.01); d=np.minimum(mu,b)
        return d
    piece(f,(-.04,-.12,-.09),(.15,.12,.15),plain(c,.2,80),h=.0032)
# ------------------------------------------------ bosh kiyimlar
def wrapband(c,cz,R,h,th,tilt=0,n=3,ey=.97,var=None):
    """salla bandi: qiyshiq burmalar bilan"""
    def f(x,y,z):
        zz=z-cz-tilt*x; a=np.arctan2(y,x); q=np.sqrt((x+.003)**2+(y/ey)**2)-R; e=np.sqrt((q/th)**2+(zz/h)**2); d=(e-1)*min(th,h); return d-.0035*np.sin((zz/h*1.6+np.sin(a*1.5+.5)*.9)*n)
    piece(f,(-.17,-.17,cz-h-.04),(.17,.17,cz+h+.04),var or plain(c,.06),h=.0037)
def skullcap(c,top=.29,c2=None):
    def f(x,y,z): d=np.abs(ell(x,y,z,-.004,0,.17,.113,.108,top-.17))-.004; return smax(d,.185-z,.004)
    piece(f,(-.14,-.14,.17),(.14,.14,top+.02),plain(c,.1,60) if not c2 else two(plain(c),plain(c2),lambda x,y,z:(np.sin(np.arctan2(y,x)*12)*np.sin(z*160)>.35).astype(F32)),h=.004)
def doppi(c='1e4632',w='eef0e4'):
    """to'rt qirrali do'ppi, oq bodom naqshli"""
    def f(x,y,z):
        t=np.clip((z-.18)/.09,0,1); hx=.108-.012*t; X,Y=(x+.004),y*1.03; r=(np.abs(X)**3.4+np.abs(Y)**3.4)**(1/3.4); d=r-hx; top=z-(.272-.25*r**2*1.1); d=smax(d,top,.014); return smax(d,.182-z,.004)
    def col(x,y,z):
        a=np.arctan2(y,x); u=(a/(2*pi)*16)%1-.5; v=(z-.205)/.016; arc=np.abs(np.sqrt((u*2.1)**2+np.maximum(v+.55,0)**2)-.75)<.2; band=np.abs(z-.19)<.0035
        top=(z>.235); q=(a/(2*pi)*4+.5)%1-.5; r=np.sqrt(x*x+y*y); bod=np.abs(np.sqrt((q*3.4)**2+((r-.058)/.03)**2)-.72)<.19; dot=np.sqrt((q*3.4)**2+((r-.058)/.03)**2)<.22
        m=np.where(top,bod|dot,(arc&(z<.23))|band).astype(F32); return cmix(cc(c,x)*(1+.1*FN(x,y,z,90))[...,None],cc(w,x),m)
    piece(f,(-.13,-.13,.17),(.13,.13,.3),col,0,.8,h=.0027)
def furhat(c='a8472e',fur='ece0c4',tip=.35):
    piece(lambda x,y,z:smax(smin(ell(x,y,z,-.004,0,.2,.108,.105,.1),cone(x,y,z,(-.006,0,.27),(-.012,0,tip),.045,.008),.05),.19-z,.004),(-.14,-.14,.18),(.14,.14,tip+.03),plain(c,.1,50),h=.004)
    piece(lambda x,y,z:torus(x,y,z,(-.004,0,.198),.112,.034,.98,.036)+.004*np.sin(np.arctan2(y,x)*34+z*90)*np.sin(z*130),(-.17,-.17,.14),(.17,.17,.26),plain(fur,.14,75),0,.95,h=.004)
def helmet(kind,tip,rim='gold',front=True,h1=.298):
    m=engr(kind) if kind=='gold' else met(kind)
    def f(x,y,z):
        a=np.arctan2(y,x); d=ell(x,y,z,-.004,0,.175,.121,.116,h1-.175)-.0018*np.abs(np.sin(a*5)); d=smin(d,cone(x,y,z,(-.004,0,h1-.03),(-.004,0,h1+.012),.034,.012),.03); return smax(d,.168-z,.004)
    piece(f,(-.15,-.15,.16),(.15,.15,h1+.04),m,h=.0038)
    g=met(rim); piece(lambda x,y,z:np.minimum(torus(x,y,z,(-.004,0,.180),.121,.0085,.965,.0125),smax(np.abs(ell(x,y,z,-.004,0,.175,.125,.12,h1-.171))-.004,np.maximum(np.abs(y)-.011,.18-z),.003)),(-.15,-.15,.16),(.15,.15,h1+.02),g,h=.0036)
    piece(lambda x,y,z:np.minimum(chain(x,y,z,[(-.004,0,h1+.005,.015),(-.004,0,h1+.02,.018),(-.004,0,h1+.035,.009),(-.004,0,tip,.002)],0),9),(-.04,-.04,h1-.02),(.04,.04,tip+.02),g,h=.003)
    if front:   # peshona yaprog'i
        def fr(x,y,z): t=np.clip((z-.15)/.16,0,1); w=.0165*np.sin(np.clip((z-.142)/.175,0,1)*pi)**.75+.001; X=.120-.45*np.maximum(z-.2,0)**1.35*1.6+.012; return smax(np.maximum(np.abs(y)-w,np.abs(x-X)-.007),np.maximum(.146-z,z-.318),.003)
        piece(fr,(.02,-.05,.13),(.16,.05,.335),g,h=.003)
def mail(low=-.02,flare=.148,c='9aa2ac',opening=.074):
    """zirh to'r: yuz ochiq"""
    def f(x,y,z):
        t=np.clip((.17-z)/(.17-low),0,1); R=.119-.009*np.sin(np.clip(t*1.5,0,1)*pi)+(flare-.119)*t**3.2; r=np.sqrt((x+.006*0+.004)**2+(y/1.04)**2); d=np.abs(r-R)*.95-.0055; d=smax(d,np.maximum(z-.18,low-z+.010*np.cos(np.arctan2(y,x)*2)),.003)
        op=np.maximum(np.sqrt((y/opening)**2+((z-.106)/.092)**2)*opening-opening,-x); a=np.arctan2(y,x); return smax(d,-op,.006)-.0012*np.sin(a*60)*np.sin(z*520)
    a,b=rgb(c),rgb(c)*.62
    def col(x,y,z): q=np.sin(np.arctan2(y,x)*60)*np.sin(z*520); return cmix(cc(b,x),cc(a,x),sm(-.9,.4,q)),.35,.42
    piece(f,(-.18,-.18,low-.03),(.18,.18,.2),col,h=.0036)
def plume(c,base,c2=None,big=1):
    b=base; pts=[(-.004,0,b,.007),(-.02,0,b+.05*big,.019*big),(-.055,0,b+.08*big,.027*big),(-.1,0,b+.075*big,.027*big),(-.13,0,b+.035*big,.018*big),(-.137,0,b-.012*big,.003)]
    k=rgb(c); k2=rgb(c2) if c2 else k*.7
    def col(x,y,z): t=sm(-.05,-.14,x); s=.5+.5*np.sin((x*1.1-z)*330+np.abs(y)*160); return cmix(cmix(cc(k,x),cc(k2,x),t if c2 else t*.3),cc(k*.6,x),s*.35)
    piece(lambda x,y,z:chain(x,y,z,pts,.02)+.003*np.sin((x*1.1-z)*330+np.abs(y)*160),(-.18,-.05,b-.03),(.04,.05,b+.13*big),col,0,.9,h=.0035)
def feather(c,b): piece(lambda x,y,z:np.maximum(chain(x,y,z,[(-.004,0,b-.01,.004),(-.01,0,b+.03,.012),(-.02,0,b+.065,.010),(-.032,0,b+.095,.002)],.01),np.abs(y)-.006),(-.06,-.03,b-.03),(.03,.03,b+.12),plain(c,.25,120),h=.0028)
# ------------------------------------------------ gavda (0 = bel bo'g'ini)
def ftor(x,y,z,w=1,fat=0):
    d=smin(ell(x,y,z,-.002,0,.16,.1*w,.137*w,.125),ell(x,y,z,.006,0,.045,(.1+fat)*w,(.118+fat)*w,.11),.05); return smin(d,cone(x,np.abs(y),z,(-.004,0,.222),(-.004,.112*w,.212),.052*w**.5,.05*w**.5),.045)
def torso(col,w=1,fat=0,neck=None):
    piece(lambda x,y,z:smax(ftor(x,y,z,w,fat),-.07-z,.01)+wr(x,y,z,.0022),(-.14*w,-.2*w,-.09),(.16*w,.2*w,.31),col,h=.0042)
def shirtcol(c,line,skin=False):
    """yoqa: qiyiq V chiziq"""
    base=c if callable(c) else plain(c)
    def f(x,y,z): o=base(x,y,z); k=np.abs((y+.02)-(z-.17)*.62); v=sm(.0095,.0075,k)*(x>.02)*(z>.02); e=sm(.0115,.0095,k)*(x>.02)*(z>.02); return cmix(cmix(o,cc('5a4028',x),(e-v)*.6),cc(line,x),v)
    return f
def vest(col,trim,w=1,bot=.0,gap=.036,arm=.118,stitch=True,v=.6):
    def reg(x,y,z): ay=np.abs(y); op=gap+np.maximum(0,z-.16)*v; return np.where(x>0,op-ay,-1.0),ay-arm*w+np.maximum(0,z-.2)*.2
    def f(x,y,z): d=ftor(x,y,z,w)-.0135; a,b=reg(x,y,z); d=smax(d,np.maximum(bot-z,z-.262),.004); d=smax(d,a,.005); return smax(d,b,.005)
    t=col if callable(col) else plain(col,.1,80)
    def c(x,y,z): a,b=reg(x,y,z); o=t(x,y,z); e=np.maximum(np.maximum(a,b),bot-z); o=cmix(o,cc(trim,x),sm(-.013,-.0105,e)); return cmix(o,cc(rgb(trim)*1.5,x),(sm(-.0215,-.0205,e)*sm(-.017,-.018,e)*(np.sin(z*500)*np.sin(y*500+x*300)>0)) if stitch else np.zeros_like(x))
    piece(f,(-.16*w,-.17*w,bot-.03),(.17*w,.17*w,.29),c,h=.0038)
def chapan(col,trim,w=1,gap=.03,v=.45,fat=0):
    """old tomoni ochiq to'n (ustki qism)"""
    def reg(x,y,z): return np.where(x>0,gap+np.maximum(0,z-.1)*v-np.abs(y),-1.0)
    def f(x,y,z): return smax(smax(ftor(x,y,z,w,fat)-.012,np.maximum(-.03-z,z-.275),.005),reg(x,y,z),.006)-.0016*np.sin(np.arctan2(y,x)*14+z*20)
    piece(f,(-.16*w,-.21*w,-.06),(.18*w,.21*w,.3),lambda x,y,z:cmix(col(x,y,z),cc(trim,x),sm(-.017,-.0145,np.maximum(reg(x,y,z),(z-.262)))),h=.0038)
def lamel(kind,strap,w=1,bot=.035,top=.212,rows=6,arm=.108,trim=None):
    """plastinkali sovut + charm kamarlar"""
    a,b=[rgb(c) for c in MET[kind]]; H=(top-bot)/rows; N=26
    def uv(x,y,z): u=np.arctan2(y,x*1.25)/(2*pi)*N; v=(z-bot)/H; return np.abs(u%1-.5)*2,(v%1)
    def lim(x,y,z): return np.maximum(np.maximum(bot-z,z-top),np.abs(y)-arm*w-np.maximum(0,.1-z)*.8)
    def f(x,y,z): fu,fv=uv(x,y,z); g=np.maximum(sm(.80,.97,fu),np.maximum(sm(.13,.0,fv),sm(.93,1,fv))); return smax(ftor(x,y,z,w)-.0195+.0065*g-.0025*(1-fv),lim(x,y,z),.005)
    def c(x,y,z):
        fu,fv=uv(x,y,z); g=np.maximum(sm(.78,.94,fu),np.maximum(sm(.15,.05,fv),sm(.92,.99,fv))); s=sm(.1,.95,fv); o=cmix(cmix(cc(a*.82,x),cc(np.clip(a*1.14,0,1),x),s),cc(b*.6,x),g); riv=(np.sqrt((fu*.55)**2+((fv-.72)*1.0)**2)<.13); return cmix(o,cc(b,x),riv*.6),.35*(1-g),.36+.3*g
    piece(f,(-.17*w,-.17*w,bot-.03),(.18*w,.17*w,top+.03),c,h=.0033)
    t=trim or strap
    def st(x,y,z):      # bo'yin va yelka kamarlari, yon charm
        ay=np.abs(y); d=ftor(x,y,z,w)-.0215; s=smax(d,np.maximum(np.abs(ay-.083*w)-.017,.165-z),.004); r=smax(d,np.maximum(np.abs(ay-arm*w-.004)-.010,np.maximum(bot-z,z-.24)),.004); n=smax(d,np.maximum(np.abs(z-top-.004)-.0085,ay-.1*w),.004); return np.minimum(np.minimum(s,r),n)
    piece(st,(-.17*w,-.18*w,bot-.02),(.18*w,.18*w,.3),two(plain(strap,.12,90),met('gold'),lambda x,y,z:sm(.0095,.0075,np.sqrt((np.abs(y)-.083*w)**2+(z-.193)**2))*(np.abs(x)>.04)),h=.0036)
def belt(c,z0=.005,h=.026,w=1,buckle=None,studs=None,sash=False,tail=0,fat=0,pat=None):
    def f(x,y,z):
        d=ftor(x,y,z*.35+.02,w,fat)-.019; d=smax(d,np.abs(z-z0)-h,.008)
        if sash: a=np.arctan2(y,x); d=d-.0032*np.sin((z-z0)*260+np.sin(a*2)*2.2)
        return d
    base=pat or plain(c,.1,70)
    piece(f,(-.17*w-fat,-.2*w-fat,z0-h-.02),(.18*w+fat,.2*w+fat,z0+h+.02),two(base,met(studs),lambda x,y,z:sm(.0105,.0085,np.sqrt(((np.arctan2(y,x)/(2*pi)*14)%1-.5)**2*.0032+(z-z0)**2))) if studs else base,h=.0038)
    if buckle:
        X=.134*w+fat; piece(lambda x,y,z:np.minimum(np.maximum(np.sqrt(y**2+(z-z0)**2)-.031,np.abs(x-X)-.008),np.minimum(sph(x,y,z,X+.004,0,z0,.014),np.maximum(np.abs(np.sqrt(y**2+(z-z0)**2)-.026)-.005,np.abs(x-X)-.012))),(X-.03,-.05,z0-.05),(X+.04,.05,z0+.05),met(buckle),h=.003)
    if tail:        # osilgan uchi
        X=.134*w+fat; Y=.035 if tail>0 else 0.
        def tl(x,y,z):
            q=9
            for dy,L,a in ((0,.115,.10),(.024,.085,.22)): yy=y-Y-dy-a*(z0-z)*.6; q=np.minimum(q,smax(np.maximum(np.abs(yy)-(.014+.05*np.maximum(z0-z,0)),np.abs(x-X-.10*np.maximum(z0-z,0)-.004+.003*np.sin(yy*200))-.0075),np.maximum(z-z0-.012,z0-L-z),.004))
            return np.minimum(q,ell(x,y,z,X+.004,Y+.008,z0,.014,.022,.02)-.0012*np.sin(y*300))
        piece(tl,(X-.03,Y-.06,z0-.14),(X+.06,Y+.11,z0+.04),base,h=.0034)
def skirt(side,col,trim,z1=-.165,z0=.0,a0=.112,b0=.13,a1=.152,b1=.172,gap=.008,open_=.16,th=.0075,w=1,tw=.013,wave=.006,full=False,trim2=None):
    """etak: ikki pallali, old tomoni ochiq; har palla oyoqqa ergashadi"""
    def dim(z): t=np.clip((z0-z)/(z0-z1),0,1.1); return (a0+(a1-a0)*t)*w,(b0+(b1-b0)*t)*w,t
    def cut(x,y,z): t=np.clip((z0-z)/(z0-z1),0,1.1); return np.where(x>0,gap+open_*.25*t*t-np.abs(y),-1.0) if not full else np.full_like(x,-1.0)
    def f(x,y,z):
        A,B,t=dim(z); a=np.arctan2(y/B,x/A); r=np.sqrt((x/A)**2+(y/B)**2); d=np.abs(r-1-wave*8*t*np.sin(a*9+1)*.55)*np.minimum(A,B)-th; d=smax(d,np.maximum(z1-z,z-z0-.02),.005); return smax(smax(d,cut(x,y,z),.005),-side*y-.02,.003)
    def c(x,y,z):
        e=np.maximum(z1-z,cut(x,y,z)); o=col(x,y,z); o=cmix(o,cc('2a1a14',x),(sm(-tw*1.25,-tw*1.12,e)*sm(-tw*.9,-tw*1.0,e))*.5)
        if trim: o=cmix(o,cc(trim,x),sm(-tw,-tw*.86,e))
        if trim2: a=np.arctan2(y,x); k=(np.abs(np.abs(np.sin(a*18))*.012-(z-z1-tw*1.35))<.0028)&(z<z1+tw*2.6); o=cmix(o,cc(trim2,x),k.astype(F32)*.9)
        return o
    m=max(a1,b1)*w+.03; piece(f,(-m,-.04 if side>0 else -m,z1-.02),(m,m if side>0 else .04,z0+.035),c,h=.0042)
def tasset(side,col,trim,w=1,z1=-.085,scale=True):
    """yon to'shama (charm yoki plastinka)"""
    def reg(x,y,z): return (np.sqrt((x/.115)**2+((z-.005)/abs(z1-.005))**2)-1)*.085
    def f(x,y,z): t=np.clip((.0-z)/.17,0,1); A,B=(.112+.04*t)*w,(.13+.042*t)*w; r=np.sqrt((x/A)**2+(y/B)**2); return smax(smax(np.abs(r-1)*B-.0-.0155+.003*(np.sin(z*230+np.cos(x*150)*1.4) if scale else 0),reg(x,y,z),.005),np.maximum(-side*y+.03,z-.012),.004)
    piece(f,(-.15*w,.02 if side>0 else -.21*w,z1-.02),(.15*w,.21*w if side>0 else -.02,.03),two(col,met(trim) if trim in MET else plain(trim),lambda x,y,z:sm(-.0115,-.009,reg(x,y,z))),h=.0038)
def scarf(c,w=1):
    piece(lambda x,y,z:np.minimum(torus(x,y,z-.10*x,(.004,0,.272),.075,.024,1.15,.026),ell(x,y,z,.088,0,.232,.03,.06,.034))-.003*np.sin(z*190+x*60+np.abs(y)*40),(-.12,-.13,.17),(.15,.13,.32),plain(c,.12,50),h=.0038)
def cape(c,trim,w=1,z1=-.235):
    def f(x,y,z):
        t=np.clip((.27-z)/(.27-z1),0,1); X=-.070*w-.045*sm(0,.25,t)-.075*t-.016*np.sin(y*52+.6)*t+1.7*np.maximum(np.abs(y)-.05,0)**1.4*(1-.35*t); W=(.115+.05*sm(0,.2,t)+.055*t)*w; return smax(np.abs(x-X)*.75-.0065,np.maximum(np.abs(y)-W,np.maximum(z-.27+.35*np.maximum(np.abs(y)-.05,0),z1+.012*np.cos(y*30)-z)),.004)
    def cl(x,y,z): t=np.clip((.27-z)/(.27-z1),0,1); e=np.maximum(np.abs(y)-(.115+.05*sm(0,.2,t)+.055*t)*w,z1+.012*np.cos(y*30)-z); o=cmix(cc(c,x)*(1-.12*np.sin(y*52+.6)*t)[...,None],cc(trim,x),sm(-.014,-.012,e)); k=(np.abs(np.abs(np.sin(y*75))*.014-(z-z1-.022))<.003)&(z<z1+.042); return cmix(np.clip(o,0,1),cc(trim,x),k.astype(F32))
    piece(f,(-.25*w,-.24*w,z1-.02),(.08,.24*w,.30),cl,0,.8,h=.0042)
# ------------------------------------------------ qo'l-oyoq (bo'g'in = 0, pastga)
def sleeve(col,w=1,r0=.057,r1=.049,L=-.13,trim=None,flare=0,fold=.0028):
    """yelkadan tirsakkacha"""
    def f(x,y,z): R0=r0*w;R1=(r1+flare)*w; d=cone(x,y,z,(0,0,.0),(0,0,L),R0,R1); d=d-wr(x,y,z,fold); return smax(d,L-.004-z,.004) if trim else d
    piece(f,(-.09*w,-.09*w,L-.07),(.09*w,.09*w,.08*w),two(col,plain(trim),lambda x,y,z:sm(L+.014,L+.011,z)) if trim else col,h=.0038)
def cuff(col,w=1,r0=.046,r1=.05,L=-.105,trim=None,fold=.0025,h0=.0):
    def f(x,y,z): d=cone(x,y,z,(0,0,h0),(0,0,L),r0*w,r1*w)-wr(x,y,z,fold); return smax(d,L-z,.005)
    piece(f,(-.075*w,-.075*w,L-.02),(.075*w,.075*w,.07*w),two(col,plain(trim),lambda x,y,z:sm(L+.016,L+.013,z)) if trim else col,h=.0036)
def hand(w=1,s=1,skin=SK):
    """yarim qisilgan kaft, 4 barmoq + bosh barmoq"""
    k=w**.6
    def f(x,y,z):
        x,y,z=x/k,y/k,(z+.145)/k; d=smin(cone(x,y,z,(0,0,.045),(0,0,.018),.026,.025),ell(x,y,z,.004,0,-.004,.030,.027,.033),.018)
        for i in range(4): q=-.026+i*.0155; d=smin(d,np.minimum(cone(x,y,z,(.012,-.022*s,q+.004),(.031,-.012*s,q),.0095,.009),cone(x,y,z,(.031,-.012*s,q),(.030,.012*s,q),.009,.0078)),.004)
        d=smin(d,np.minimum(cone(x,y,z,(.0,.021*s,.018),(.022,.026*s,.024),.0115,.0100),cone(x,y,z,(.022,.026*s,.024),(.036,.012*s,.022),.0100,.0082)),.006); return d*k
    c=rgb(skin); piece(f,(-.05*k,-.055*k,-.195*k-.0),(.06*k,.055*k,-.08),lambda x,y,z:cmix(cc(c,x),cc(SKD,x),sm(.02,.045,x)*.18),0,.55,h=.0031)
def arm_skin(w=1,skin=SK,fore=False):
    if not fore: f=lambda x,y,z:smin(cone(x,y,z,(0,0,0),(0,0,-.13),.053*w,.040*w),ell(x,y,z,.012*w,0,-.065,.046*w,.044*w,.052),.02)
    else: f=lambda x,y,z:smin(cone(x,y,z,(0,0,.0),(0,0,-.13),.040*w,.027*w),ell(x,y,z,.0,0,-.03,.044*w,.044*w,.05),.02)
    piece(f,(-.09*w,-.09*w,-.18),(.09*w,.09*w,.08*w),plain(skin,.03),0,.55,h=.0042)
def bracer(plate='steel',lea='6d4426',w=1,trim=None):
    piece(lambda x,y,z:smax(cone(x,y,z,(0,0,-.03),(0,0,-.115),.050*w,.042*w)-.0022*np.sin(z*230),np.maximum(z+.028,-.118-z),.004),(-.07*w,-.07*w,-.13),(.07*w,.07*w,-.01),plain(lea,.12,90),h=.0036)
    if plate:   # tashqi po'lat qalqoncha (orqa va yon tomonda)
        def f(x,y,z): t=np.clip((z+.128)/.135,0,1); d=cone(x,y,z,(0,0,.0),(0,0,-.12),.060*w,.050*w); d=np.maximum(d,-(d+.010)); return smax(d,np.maximum(x-.012-.0*t,np.maximum(z-.012-.6*np.maximum(-x-.03,0),-.122-z)),.005)
        piece(f,(-.09*w,-.08*w,-.14),(.05,.08*w,.05),two(met(plate),met(trim or plate),lambda x,y,z:np.maximum(sm(-.002,.002,x),sm(-.108,-.112,z)) if trim else np.zeros_like(x)),h=.0033)
def pauldron(kind,trim,s,w=1,big=0):
    """yelka zirhi: ustma-ust plitalar (qo'l bo'g'inida)"""
    k=1+.16*big
    for i,(zz,r,cut) in enumerate(((.004,.074,.002),(-.028,.070,-.030),(-.055,.066,-.056))[:3 if big else 2]):
        def f(x,y,z,r=r*k*w**.8,zz=zz,cut=cut):
            Y=y-s*.004; d=ell(x,Y,z,0,0,zz,r*1.0,r*1.0,r*.86); d=np.maximum(d,-(d+.010))
            if big and i==0:    # sherboshga o'xshash qirralar
                d=d-.0085*np.exp(-((x)/.012)**2)-.006*np.exp(-((np.abs(x)-.03)/.009)**2)-.003*np.sin(z*210)
            return smax(d,np.maximum(cut-.012-z+.5*np.abs(x)**1.0*.35,-s*Y-.044),.005)
        e=lambda x,y,z,cut=cut:np.maximum(sm(cut-.012+.0115,cut-.012+.0085,z-.175*np.abs(x)),sm(.030,.034,-s*y))
        piece(f,(-.11*w*k,-.11*w*k,-.12),(.11*w*k,.11*w*k,.1*w*k),two(met(kind),met(trim),e),h=.0036)
    if big: piece(lambda x,y,z:cone(x,y,z,(0,-s*.02,.062*k),(-.0,s*.012,.103*k),.014,.003),(-.03,-.05,.04),(.03,.05,.14),met(trim),h=.0032)
def trouser(c,w=1): piece(lambda x,y,z:cone(x,y,z,(0,0,.02),(0,0,-.15),.066*w,.070*w)-wr(x,y,z,.004),(-.1*w,-.1*w,-.24),(.1*w,.1*w,.1),plain(c,.08,45),h=.0045)
def boot(pc,c,w=1,s=1,toe=1,metal=None,wrap=False,cuffc=None):
    piece(lambda x,y,z:ell(x,y,z,0,0,-.018,.076*w,.074*w,.062)-.0035*np.sin(np.arctan2(y,x)*8+z*40),(-.1*w,-.1*w,-.1),(.1*w,.1*w,.06),plain(pc,.08,45),h=.0042)
    m=met(metal) if metal else None
    def f(x,y,z):
        Y=y-s*.006*0; d=cone(x,Y,z,(0,0,-.07),(-.002,0,-.15),.0535*w,.0475*w)+(.0016*np.sin(z*(260 if wrap else 150)+y*40)); ft=smin(cone(x,Y,z,(-.004,0,-.172),(.07,s*.006,-.18),.046*w,.037*w),cone(x,Y,z,(.07,s*.006,-.18),(.108,s*.008,-.186+.03*toe),.034*w,.012),.02); d=smin(d,ft,.022); d=smax(d,-(z+.2),.005); return smax(d,z+.052,.006)
    b=rgb(c)
    def col(x,y,z):
        o=cc(b,x)*(1+.1*FN(x,y,z,60))[...,None]; o=cmix(o,cc(b*.45,x),sm(-.186,-.189,z)); tp=sm(-.066,-.063,z); o=cmix(o,cc(rgb(cuffc) if cuffc else np.clip(b*1.35,0,1),x),tp)
        if not m: return np.clip(o,0,1)
        A=m(x,y,z); k=sm(-.187,-.183,z)*(np.abs(np.sin(z*95+x*25))>.12); return cmix(np.clip(o,0,1),A[0],k),A[1]*k,.36+.35*(1-k)
    piece(f,(-.09*w,-.09*w,-.215),(.145*w,.09*w,-.03),col,0,.6,h=.0038)
def quiver(c,trim,back=True,feather_='efe6d2',shaft='9a6a3a'):
    a,b=((-.128,-.085,.02),(-.150,.085,.265)) if back else ((-.04,-.165,-.12),(-.02,-.155,.04)); d=Vector(b)-Vector(a); u=d.normalized(); L=d.length
    t_=lambda x,y,z:((x-a[0])*u.x+(y-a[1])*u.y+(z-a[2])*u.z)
    piece(lambda x,y,z:smax(cone(x,y,z,tuple(Vector(a)-u*.05),tuple(Vector(b)+u*.05),.036,.043),np.maximum(-t_(x,y,z),t_(x,y,z)-L),.004),(-.22,-.23,-.16),(.06,.16,.32),two(plain(c,.1,80),met('gold') if trim=='gold' else plain(trim),lambda x,y,z:np.maximum(sm(L-.03,L-.026,t_(x,y,z)),np.maximum(sm(.026,.022,t_(x,y,z)),sm(1.0,.8,np.sqrt(((t_(x,y,z)-L*.5)/.045)**2+((y-(a[1]+b[1])/2)/.022)**2)) if trim=='gold' else 0*x))),h=.004)
    s1=u.orthogonal().normalized(); s2=u.cross(s1)
    def ar(x,y,z):
        q=9
        for i in range(6):
            an=i*2.4; o=(s1*math.cos(an)+s2*math.sin(an))*.021*(i>0); p=Vector(b)+o; e=p+u*(.075+.012*(i%3))+o*.55; q=np.minimum(q,cone(x,y,z,tuple(p-u*.03),tuple(e),.0045)); m=p+(e-p)*.55; q=np.minimum(q,cone(x,y,z,tuple(m),tuple(e),.0105,.0085))
        return q
    piece(ar,(b[0]-.1,b[1]-.09,b[2]-.05),(b[0]+.09,b[1]+.13,b[2]+.14),lambda x,y,z:cmix(cc(shaft,x),cc(feather_,x),sm(.028,.036,t_(x,y,z)-L)*(.75+.25*np.sign(np.sin(t_(x,y,z)*500)))),h=.0033)
def strapx(c,w=1,both=True,over=.0225):
    """ko'krakdan o'tgan charm kamar"""
    def f(x,y,z):
        d=ftor(x,y,z,w)-over; q=np.abs(y*.74+(z-.135)*.68)-.0125
        if both: q=np.minimum(q,np.abs(-y*.74+(z-.135)*.68)-.0125)
        return smax(d,np.maximum(q,np.maximum(.03-z,z-.27)),.004)
    piece(f,(-.17*w,-.19*w,.01),(.18*w,.19*w,.3),plain(c,.1,90),h=.0036)
# ------------------------------------------------ qurollar (kaft = 0)
def p2(x,z,pts):
    """2D siniq chiziqqacha masofa va parametr"""
    best=None; n=len(pts)-1
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        bx,bz=b[0]-a[0],b[1]-a[1]; t=np.clip(((x-a[0])*bx+(z-a[1])*bz)/(bx*bx+bz*bz),0,1); d=np.hypot(x-a[0]-t*bx,z-a[1]-t*bz); u=(i+t)/n
        if best is None: best,B=d,u
        else: k=d<best; best=np.where(k,d,best); B=np.where(k,u,B)
    return best,B
def sword(tier,big=1.12):
    b=big; pts=[((.03+.5*t)*b,(.15*t**2.3)*b) for t in np.linspace(0,1,11)]
    def f(x,y,z): d,t=p2(x,z,pts); w=(.0215+.006*np.sin(t*pi))*(1-np.maximum(t-.72,0)**1.3*4.6)*b; return np.maximum((d-np.maximum(w,.0005))*.8,np.abs(y)-.0075+.12*d)
    piece(f,(.02,-.02,-.05),(.63,.02,.24),lambda x,y,z:(cmix(cc('eef3f8',x),cc('8f9cab',x),sm(.004,-.006,z-np.interp(x,[p[0] for p in pts],[p[1] for p in pts]))),.35,.22),h=.0036)
    g=['dark','bronze','gold','gold'][tier-1]; piece(lambda x,y,z:np.minimum(np.minimum(cone(x,y,z,(.028,0,-.055),(.028,0,.055),.010),sph(x,np.abs(y),np.abs(z),.028,0,.058,.0135)),np.minimum(ell(x,y,z,.032,0,0,.018,.017,.022),sph(x,y,z,-.082,0,.012,.018))),(-.12,-.04,-.09),(.07,.04,.09),met(g),h=.0033)
    piece(lambda x,y,z:cone(x,y,z,(-.075,0,.010),(.02,0,0),.0135,.0145)-.0014*np.sin(x*500),(-.1,-.03,-.03),(.04,.03,.04),plain({1:'6b4326',2:'5a341c',3:'5a341c',4:'24356e'}[tier]),h=.0032)
    if tier==4: piece(lambda x,y,z:chain(x,y,z,[(-.085,0,.0,.005),(-.09,.004,-.035,.006),(-.092,.0,-.06,.012),(-.095,0,-.085,.006)],.006),(-.12,-.03,-.11),(-.06,.03,.02),plain('c03040'),h=.0034)
def girih(y,z,r):
    """8 qirrali yulduz to'ri chizig'igacha masofa"""
    y2,z2=(y+z)*.7071,(y-z)*.7071; s1=np.maximum(np.abs(y),np.abs(z)); s2=np.maximum(np.abs(y2),np.abs(z2)); q=np.hypot(y,z); g=9
    for k in (.36,.62): g=np.minimum(g,np.minimum(np.abs(s1-k*r),np.abs(s2-k*r)))
    return np.where(q<r*.90,np.minimum(g,np.abs(q-r*.86)),9)
def shield(tier,tm,r=.19):
    """qalqon: 1 yog'och, 2 yulduzli, 3 po'lat, 4 girihli oltin. Yuzi +X"""
    R=red=tm=='red'; ac={'blue':'1f8f95','red':'a02430'}[tm]
    def P(y,z): return np.hypot(y,z),np.arctan2(z,y)
    def f(x,y,z):
        q,a=P(y,z); X=.055*(1-(q/r)**2); d=np.maximum(np.abs(x-X)-.010,q-r)
        if tier==1: d=d+.004*(np.abs(((y/r*3.0)%1)-.5)>.455)
        if tier==4: d=d-.004*sm(.0075,.004,girih(y,z,r))
        rim=np.sqrt((q-r)**2+(x)**2)-.0155; bs=ell(x,y,z,.05,0,0,.04,.045,.045) if tier<4 else ell(x,y,z,.052,0,0,.022,.03,.03); d=np.minimum(np.minimum(d,rim),bs)
        if tier>=3: n=8; aa=(a/(2*pi)*n)%1-.5; d=np.minimum(d,np.sqrt((q-.125)**2+(aa*2*pi/n*.125)**2+(x-.028)**2)-(.024 if tier==3 else .012))
        if tier<=2: n=12; aa=(a/(2*pi)*n)%1-.5; d=np.minimum(d,np.sqrt((q-r)**2+(aa*2*pi/n*r)**2+(x-.012)**2)-.010)
        return d*.85
    def col(x,y,z):
        q,a=P(y,z); 
        if tier==1:
            A,k1,k2=met('dark')(x,y,z); w=cc('9a6236',x)*(1+.16*np.sin(z*60+np.sin(y*40)*2)+.1*np.sin(np.floor(y/r*3)*7))[...,None]; w=cmix(w,cc('3c2211',x),(np.abs(((y/r*3.0)%1)-.5)>.45)*.9); m=((q>r-.014)|(q<.046)).astype(F32); return cmix(np.clip(w,0,1),A,m),.45*m,.75-.4*m
        if tier==2:
            A,_,_=met('bronze')(x,y,z); w=cc({'blue':'2f4f9a','red':'8a2028'}[tm],x); s=np.cos(((a/(2*pi)*8)%1-.5)*2*pi/8)*0; aa=np.abs((a/(2*pi)*8)%1-.5)*2; st=q<(.075+.085*(1-aa)); o=cmix(w,A,st.astype(F32)); o=cmix(o,cc('6b3a1c',x),((np.abs(q-(.075+.085*(1-aa)))<.0055))*1.); gem=np.hypot((q-.105),((a/(2*pi)*8)%1-.5)*2*pi/8*.105)<.0125; gm=gem&True; o=cmix(o,cc('2cc0b0',x),gm*1.); m=((q>r-.016)|(q<.047)|st).astype(F32); o=cmix(o,A,((q>r-.016)|(q<.047))*1.); return o,.4*m,.7-.33*m
        if tier==3:
            A,_,_=met('steel')(x,y,z); G,_,_=met('gold')(x,y,z); aa=(a/(2*pi)*8)%1-.5; g=(q>r-.016)|(q<.05)|(np.hypot(q-.125,aa*2*pi/8*.125)<.025)|(np.abs(q-.078)<.006); return cmix(A*(.86+.14*np.cos(a*16))[...,None],G,g*1.),.42,.33
        G,_,_=met('gold')(x,y,z); gd=girih(y,z,r); ln=sm(.0065,.0045,gd); o=cmix(G,cc({'blue':'1e5a86','red':'7a1428'}[tm],x),(q<r-.02)*(1-ln)*.62); o=cmix(o,cc('ffe28a',x),ln*.6); o=cmix(o,cc({'blue':'22b8b4','red':'d8283c'}[tm],x),((q<.031)|(np.hypot(q-.125,((a/(2*pi)*8)%1-.5)*2*pi/8*.125)<.0125))*1.); return o,.4*np.maximum(ln,(q>r-.02)),.32
    piece(f,(-.03,-r-.03,-r-.03),(.11,r+.03,r+.03),col,h=.0038)
def bow(tier,s=1.1):
    P=[(-.115,-.335),(-.075,-.33),(-.03,-.27),(.03,-.17),(.035,-.075),(.0,0),(.035,.075),(.03,.17),(-.03,.27),(-.075,.33),(-.115,.335)]; P=[(a*s,b*s) for a,b in P]
    base={1:'8a5a34',2:'6e4326',3:'5c3420',4:'1f8a86'}[tier]; tr={1:'6b4326',2:'a87848',3:'gold',4:'gold'}[tier]
    piece(lambda x,y,z:(lambda dt:np.sqrt(dt[0]**2+(y*.75)**2)-(.0085+.0085*np.sin(dt[1]*pi)))(p2(x,z,P)),(-.16*s,-.03,-.37*s),(.08*s,.03,.37*s),two(plain(base,.12,60),met('gold') if tr=='gold' else plain(tr),lambda x,y,z:((np.abs(z)<.045)|(np.abs(z)>.29*s)|((np.abs(np.abs(z)-.15*s)<.02)&(tier>1))).astype(F32)),h=.0036)
def bowstring(pull,s=1.1,shaft='9a6a3a'):
    def f(x,y,z): d=cone(x,y,np.abs(z),(-.115*s,0,.335*s),(-.115*s-pull,0,0),.0032); return np.minimum(d,np.minimum(cone(x,y,z,(-.115*s-pull,0,0),(.15,0,0),.0055),cone(x,y,z,(.145,0,0),(.19,0,0),.014,.001))) if pull>.02 else d
    piece(f,(-.36*s,-.03,-.39*s),(.22,.03,.39*s),lambda x,y,z:cmix(cc('f4ecd8',x),cc(shaft,x),((np.abs(z)<.012)&(x>-.05-pull))*1.),h=.0042,line=.003)
def spear(tier,tm,L=.68):
    g=['dark','steel','steel','gold'][tier-1]; piece(lambda x,y,z:cone(x,y,z,(-.46,0,0),(L,0,0),.0135)-.001*np.sin(x*90),(-.5,-.03,-.03),(L+.03,.03,.03),plain('9a6436',.15,40),h=.0045)
    piece(lambda x,y,z:np.minimum(np.maximum(chain(x,y,z,[(L,0,0,.014),(L+.045,0,0,.036),(L+.10,0,0,.026),(L+.185,0,0,.001)],.01),np.abs(y)-.012+.18*np.abs(z)),cone(x,y,z,(L-.04,0,0),(L+.02,0,0),.019,.016)),(L-.06,-.04,-.06),(L+.2,.04,.06),met(g),h=.0035)
    c={'blue':'2f55c0','red':'c02430'}[tm]; piece(lambda x,y,z:smax(cone(x,y,z,(L-.03,0,0),(L-.105,0,-.012),.018,.040)+.004*np.sin(np.arctan2(z,y)*9),L-.105-x,.004),(L-.13,-.06,-.07),(L,.06,.06),plain(c,.15,70),h=.0036)
def hoe():
    piece(lambda x,y,z:cone(x,y,z,(-.2,0,0),(.52,0,0),.0155,.017)-.0012*np.sin(x*70+z*200),(-.23,-.03,-.03),(.56,.03,.03),plain('a06a38',.16,40),h=.0042)
    piece(lambda x,y,z:np.minimum(cone(x,y,z,(.485,0,0),(.535,0,0),.027),smax(np.maximum(np.abs(x-.512+.35*np.abs(z)**1.3)-.0075,np.abs(y)-.052-.18*np.maximum(-z-.02,0)),np.maximum(-.165-z,z-.0),.006)),(.42,-.11,-.19),(.57,.11,.05),two(met('steel'),met('dark'),lambda x,y,z:sm(-.13,-.10,z)),h=.0036)
def mace(tier):
    m=['dark','dark','bronze','gold'][tier-1]; piece(lambda x,y,z:cone(x,y,z,(-.14,0,0),(.42,0,0),.021,.024)-.0015*np.sin(x*180)*(x<.05),(-.18,-.04,-.04),(.46,.04,.04),plain('7c4c28',.15,40),h=.0045)
    V=[]; 
    for i in range(14): zz=1-2*(i+.5)/14; q=math.sqrt(1-zz*zz); V.append((q*math.cos(i*2.4),q*math.sin(i*2.4),zz))
    def f(x,y,z):
        d=np.minimum(sph(x,y,z,.46,0,0,.09),torus(z,y,x,(0,0,.375),.030,.012))
        for v in V: d=np.minimum(d,cone(x,y,z,(.46+v[0]*.08,v[1]*.08,v[2]*.08),(.46+v[0]*.142,v[1]*.142,v[2]*.142),.021,.002))
        return d
    piece(f,(.29,-.16,-.16),(.62,.16,.16),two(met(m),met('steel'),lambda x,y,z:sm(.092,.10,np.sqrt((x-.46)**2+y*y+z*z))),h=.0045)
def staff(tier):
    piece(lambda x,y,z:cone(x+.006*np.sin(z*9),y+.005*np.sin(z*11),z,(0,0,-.38),(0,0,.44),.0145,.0175),(-.05,-.05,-.42),(.05,.05,.47),plain('8a5a32',.18,40),h=.0046)
    piece(lambda x,y,z:np.minimum(torus(x,y,z,(0,0,.445),.022,.012),np.abs(np.hypot(y,z-.515)-.052)*1.0-.0+np.maximum(np.abs(x)-.004,0)*1.0-.0105),(-.05,-.09,.41),(.05,.09,.6),met(['bronze','bronze','steel','gold'][tier-1]),h=.0036)
    piece(lambda x,y,z:ell(x,y,z,0,0,.515,.024,.03,.033),(-.05,-.05,.46),(.05,.05,.57),'4ae0a0',0,.2,.55,h=.0036)
def basket():
    def nz(x,y,z): return .0035*np.sin(np.arctan2(y,x)*24)*np.sin(z*190)
    piece(lambda x,y,z:np.minimum(smax(np.abs(np.hypot(x,y)-(.085+.35*(z+.0)))-.009,np.maximum(-z,z-.095),.004)-nz(x,y,z),np.minimum(torus(x,y,z,(0,0,.095),.119,.0115),np.maximum(np.hypot(x,y)-.09,np.abs(z-.005)-.008))),(-.15,-.15,-.02),(.15,.15,.12),plain('c08a48',.2,70),h=.004)
    def non(x,y,z):
        q=9
        for cx,cy,cz,t in ((-.02,.035,.105,.5),(.025,-.04,.115,-.4),(-.01,-.0,.135,.15)): Z=z-cz-t*(y-cy); r=np.hypot(x-cx,y-cy); q=np.minimum(q,np.sqrt(np.maximum(r-.055,0)**2+Z**2)-.017+.008*np.exp(-(r/.028)**2))
        return q
    piece(non,(-.12,-.13,.06),(.12,.13,.2),plain('eaa54c',.22,60),0,.6,h=.004)
