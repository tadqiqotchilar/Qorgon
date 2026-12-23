import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
GB=lambda:img('gb','girih_blue',.9); GT=lambda:img('gt','girih_turq',1.1); BAND=lambda:img('bandm','band',(1.2,2.6))
BANDU=lambda:img('bandu','band',(1,.5),'uv')
def house(x,y,z,sx,sy,h,m,face='x',door=True,wins=1,roof=True):
    box(x,y,z,sx,sy,h,m,top=.95,bev=.03)
    if roof:
        box(x,y,z+h-.02,sx*1.04,sy*1.04,.07,M.mudd(),bev=.02); box(x,y,z+h+.02,sx*.86,sy*.86,.05,M.dirt(),bev=0)
        d=sx if face=='x' else sy; w=sy if face=='x' else sx
        for i in range(int(w/.2)):
            t=-w/2+.1+i*.2; f=d/2
            a=(x+f*.8,y+t,z+h-.07) if face=='x' else (x+t,y+f*.8,z+h-.07); b=(x+f+.12,y+t,z+h-.07) if face=='x' else (x+t,y+f+.12,z+h-.07); rod(a,b,.025,M.wood())
    dx,dy=offs(face,(sx if face=='x' else sy)/2*.985); w=sy if face=='x' else sx
    if door: archdoor(x+dx,y+dy,z,face,.24,h*.68,M.wood(),M.plast())
    for i in range(wins):
        t=(w*.31)*(1 if i==0 else -1); 
        archdoor(x+dx+(t if face=='y' else 0),y+dy+(t if face=='x' else 0),z+h*.38,face,.15,h*.32,M.dark(),M.plast(),.04)
def wallring(k,h,m,t=.32,gate=True,crown=True):
    for (x,y,sx,sy) in ((k,0,t,2*k),(-k,0,t,2*k),(0,k,2*k,t),(0,-k,2*k,t)):
        box(x,y,0,sx,sy,h,m,top=.62 if sx<sy else 1,topy=.62 if sy<sx else 1,bev=.03)
    if crown:
        o=t*.22
        kungura(k+o,-k+.3,k+o,k-.3,h-.01,m); kungura(-k-o,-k+.3,-k-o,k-.3,h-.01,m); kungura(-k+.3,k+o,k-.3,k+o,h-.01,m); kungura(-k+.3,-k-o,k-.3,-k-o,h-.01,m)
def storey(x,y,z,s,h,m,rows,n,mw,fr,tw=.24):
    """saroy qavati: ko'rinadigan ikki tomonida ravoqli derazalar (rows qator, n ustun)"""
    box(x,y,z,s,s,h,m,top=.97,bev=.02); rh=h/rows
    for r in range(rows):
        for i in range(n):
            o=(i-(n-1)/2)*s*.86/n; d=s/2*(.997-.03*(r+.5)/rows)
            archdoor(x+d,y+o,z+rh*(r+.22),'x',tw,rh*.62,mw,fr,.06); archdoor(x+o,y+d,z+rh*(r+.22),'y',tw,rh*.62,mw,fr,.06)
def crownsq(x,y,z,s,m):
    k=s/2; kungura(x-k,y+k,x+k,y+k,z,m); kungura(x+k,y-k,x+k,y+k,z,m); kungura(x-k,y-k,x+k,y-k,z,m); kungura(x-k,y-k,x-k,y+k,z,m)
WH=[.8,1.08,1.38,1.68,2.0,2.35]   # ark devorining balandligi: 1..6-daraja
def ark(l):
    """Ark: qal'a devori ichida ko'p qavatli baland saroy. Devorlar har darajada o'sadi (WH), saroy ham birga ko'tariladi"""
    t=(l+1)//2; e=(l+1)%2   # t: saroy uslubi 1..3, e: uslub ichidagi ikkinchi bosqich
    base(5,M.pave(),.05,edge=M.stone() if t>1 else None)
    k=2.02; h=WH[l-1]; m=[M.mud(),M.mudb(),M.brk()][t-1]; px,py=-.42,-.42; th=.34+.03*l
    wallring(k,h,m,th)
    o=k+th/2
    if l>=2:   # tayanch ustunlar
        for q in ((-1.35,-.68,0,.68,1.35) if l<5 else (-1.0,1.0)):
            box(q,o-.02,0,.2,.2,h*.8,m,top=.55,bev=.03)
            if abs(q)>1.2: box(o-.02,q,0,.2,.2,h*.8,m,top=.55,bev=.03)
    if l>=4:   # koshin hoshiya
        zz=h-.3; w=th*.62+.02
        for sx in (-1,1): box(sx*k,0,zz,w+.03,2*k,.13,BAND(),bev=.01); box(0,sx*k,zz,2*k,w+.03,.13,BAND(),bev=.01)
    r=.36+.018*l; bh=h+.32+.05*l
    for sx in (-1,1):
        for sy in (-1,1):
            bastion(sx*k,sy*k,0,r,bh,m,cm=m)
            if l>=4: lathe(sx*k,sy*k,bh*.62,[(r*1.05,0),(r*1.03,.15)],BANDU(),28)
            if l>=6: lathe(sx*k,sy*k,bh*.3,[(r*1.14,0),(r*1.12,.15)],BANDU(),28)
            if l>=5: dome(sx*k,sy*k,bh+.04,r*.74,M.turq() if l==6 else M.blue(),ribs=12,drum=BANDU(),drumh=.16)
    if l>=5:   # devor o'rtasidagi burjlar
        for x,y in ((0,k+.04),(-k-.04,0),(0,-k-.04)): bastion(x,y,0,r*.86,h+.3,m,cm=m); lathe(x,y,h*.66,[(r*.9,0),(r*.885,.14)],BANDU(),28)
    # darvoza (chap old tomonda)
    gh=h+.5+.08*l
    for s in (-1,1): bastion(k+.12,s*.62,0,.25+.012*l,gh,m)
    pishtoq(k+.12,0,.04,'x',1.02,gh-.05,.42,m,GB() if t>1 else M.plast(),M.blue() if t>1 else M.mudd(),[M.plast(),M.turq(),M.gold()][t-1])
    kungura(k+.12,-.4,k+.12,.4,gh-.02,m)
    if t==1:
        house(.95,-1.2,.05,.9,.9,.85,M.mud(),'x'); house(-1.2,1.15,.05,.95,.95,.9,M.mud(),'y'); hh=1.5+.35*e
        storey(px,py,.05,2.0,hh,M.mud(),2,3,M.dark(),M.plast()); crownsq(px,py,hh+.03,1.86,M.mud())
        for a,b in ((1,1),(1,-1),(-1,1)): bastion(px+a*.98,py+b*.98,.05,.24,hh+.3,M.mud(),cm=M.mud())
        archdoor(px+1.0,py,.05,'x',.44,.8,M.wood(),M.plast(),.12); archdoor(px,py+1.0,.05,'y',.44,.8,M.wood(),M.plast(),.12)
        storey(px,py,hh+.03,1.25,.8,M.mudb(),1,2,M.dark(),M.plast(),.2); box(px,py,hh+.81,1.34,1.34,.08,M.mudd(),bev=.02)
        dome(px,py,hh+.87,.56,M.mudb(),drum=M.mudb() if l==1 else M.white(),drumh=.24); flag(px,py,hh+1.75,.6,img('ff','atlas_red',(1,.3),'uv',.8),.8)
    else:
        house(1.0,-1.25,.05,.85,.85,1.0,m,'x'); house(-1.25,1.2,.05,.9,.85,1.05,m,'y')
        hh={3:2.15,4:2.45,5:2.8,6:3.2}[l]; sz=2.12; u=[.8,1.0][t-2]; uz=.05+hh
        storey(px,py,.05,sz,hh,m,2,3,M.blue(),M.white(),.3)
        archdoor(px,py+sz/2,.05,'y',.56,hh*.52,M.wood(),BAND(),.14)
        pishtoq(px+sz/2+.06,py,.05,'x',1.15,hh+.55,.3,m,GB(),M.blue(),M.turq() if t==2 else M.gold())
        box(px,py,.05+hh*.5-.05,sz+.03,sz+.03,.11,BAND(),bev=.01); box(px,py,uz-.02,sz+.08,sz+.08,.15,BAND(),bev=.01); crownsq(px,py,uz+.12,sz-.04,m)
        # yuqori qavat, baland baraban va gumbaz
        storey(px,py,uz+.1,1.52,u,m,1,3,M.blue(),M.white(),.24); vz=uz+.1+u; box(px,py,vz-.02,1.62,1.62,.13,BAND(),bev=.01)
        dome(px,py,vz+.1,[.72,.80][t-2],M.turq(),ribs=16 if t==3 else 0,drum=BANDU(),drumh=[.5,.66][t-2])
        c=sz/2-.02
        if t==2:
            for a,b in ((1,-1),(-1,1),(1,1)): bastion(px+a*c,py+b*c,.05,.22,hh+.5,m,cm=m)
            for a,b in ((1,-1),(-1,1)): dome(px+a*c,py+b*c,hh+.55,.2,M.blue(),drum=BANDU(),drumh=.14)
        else:
            for a,b in ((1,-1),(-1,1)): minaret(px+a*(c+.08),py+b*(c+.08),.05,.23,5.2+.4*e,M.brk(),BANDU(),M.turq() if l<6 else M.gold())
            bastion(px+c,py+c,.05,.24,hh+.42,m,cm=m); dome(px+c,py+c,hh+.47,.22,M.blue(),ribs=10,drum=BANDU(),drumh=.16)
            for a,b in ((1,1),(1,-1),(-1,1)): dome(px+a*.64,py+b*.64,vz+.08,.15,M.gold(),drum=GT(),drumh=.06)
            dome(-1.25,1.2,1.12,.3,M.blue(),drum=GT(),drumh=.15); dome(1.0,-1.25,1.07,.28,M.blue(),drum=GT(),drumh=.15)
    flag(k+.12,.62,gh+.05,.9,img('ff','atlas_red',(1,.3),'uv',.8),1.1); flag(k+.12,-.62,gh+.05,.9,img('ff','atlas_red',(1,.3),'uv',.8),1.1)
    tree(1.25,1.3,.05,.62,'meva',3)
    if t>1: tree(1.35,.6,.05,.45,'archa',4)
def lv(l):
    """daraja -> (uslub 1..3, uslub ichidagi ikkinchi bosqich 0/1, silliq o'sish 1..3.5). 1->2 kichik, keyingilari sezilarli"""
    return (l+1)//2,(l+1)%2,1+(l-1)*.5
FL=lambda:img('ff','atlas_red',(1,.3),'uv',.8)
def fence(pts,h=.3):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        d=math.hypot(x1-x0,y1-y0); n=max(1,round(d/.32))
        for i in range(n+1): x,y=x0+(x1-x0)*i/n,y0+(y1-y0)*i/n; rod((x,y,0),(x,y,h),.028,M.wood())
        for z in (h*.45,h*.85): rod((x0,y0,z),(x1,y1,z),.018,M.woodl())
def charx(x,y,z,r):
    """charxpalak: suv g'ildiragi, o'qi x bo'ylab"""
    n=12; P=[(math.cos(2*math.pi*i/n)*r,math.sin(2*math.pi*i/n)*r) for i in range(n)]
    for s in (-.07,.07):
        for i in range(n):
            a,b=P[i],P[(i+1)%n]; rod((x+s,y+a[0],z+a[1]),(x+s,y+b[0],z+b[1]),.022,M.wood())
            if i%2==0: rod((x+s,y,z),(x+s,y+a[0],z+a[1]),.016,M.woodl())
    for a in P: ball(x,y+a[0],z+a[1],.055,M.brk2(),sub=2)
    rod((x-.16,y,z),(x+.16,y,z),.04,M.iron())
    for s in (-.17,.17): rod((x+s,y-.28,.03),(x+s,y,z),.03,M.wood()); rod((x+s,y+.28,.03),(x+s,y,z),.03,M.wood())
def dala(l):
    t,e,s=lv(l); base(3,M.dirt(),.05,edge=M.stone() if l>=5 else None); r=random.Random(5); N=7+(l+1)//2+(l==6)
    for i in range(N):
        y=1.25-i*(1.85/(N-1)); box(.18,y,.04,2.3,.13,.05,mat('soil','8f6236','6f4823',bump=.6),bev=.03)
        for j in range(22):
            x=-.92+j*.105+r.uniform(-.02,.02); h=.3+r.uniform(-.05,.07)+.055*s; rod((x,y,.06),(x+r.uniform(-.03,.05),y+r.uniform(-.03,.03),h),.012,M.straw(),seg=5); ball(x+.02,y,h+.03,.034,M.straw(),sz=2.0,sub=1)
    hh=[.72,.74,.82,.9,.95,1.05][l-1]; m=[M.mud(),M.mudb(),M.brk()][t-1]
    house(-.55,-1.0,.05,1.3,.72,hh,m,'x',wins=1)
    if l>=3:
        for i in range(4): column(-.95+i*.35,-.5,.05,hh-.1)
        box(-.43,-.52,hh-.06,1.3,.34,.05,M.wood())
    if l>=4:   # boloxona
        box(-.8,-1.02,hh+.05,.62,.6,.42,m,top=.96,bev=.02); archdoor(-.49,-1.02,hh+.12,'x',.17,.25,M.dark(),M.plast(),.05); archdoor(-.8,-.72,hh+.12,'y',.17,.25,M.dark(),M.plast(),.05); box(-.8,-1.02,hh+.45,.68,.66,.06,M.mudd() if l==4 else BAND(),bev=.01)
    if l>=5: dome(-.8,-1.02,hh+.5,.27,M.turq(),ribs=10,drum=BANDU(),drumh=.08)
    if l==6: dome(-.2,-1.02,hh+.03,.24,M.blue(),ribs=10,drum=BANDU(),drumh=.1); box(-.55,-1.0,hh-.12,1.32,.74,.1,BAND(),bev=.01)
    if l<4: lathe(1.05,-1.05,.05,[(.28,0),(.31,.12),(.2,.4),(.03,.58)],M.straw(),14)
    else:   # don minorasi
        H=[.62,.74,.9][l-4]; lathe(1.12,-1.1,.05,[(.27,0),(.3,H*.4),(.28,H)],m,22)
        for q in (.25,.65): lathe(1.12,-1.1,.05+H*q,[(.3,0),(.31,.03),(.3,.05)],M.wood(),22)
        if l==4: lathe(1.12,-1.1,.03+H,[(.35,0),(.2,.13),(.001,.3)],M.straw(),20)
        else: dome(1.12,-1.1,H+.03,.29,M.turq(),ribs=10)
        lathe(.78,-1.2,.05,[(.2,0),(.22,.09),(.14,.3),(.02,.42)],M.straw(),14)
    if l<6: sack(.45,-1.1,.05,.85); sack(.68,-.95,.05,.8)
    if l==2: sack(.3,-.88,.05,.75); lathe(1.32,-.72,.05,[(.15,0),(.17,.07),(.1,.22),(.02,.32)],M.straw(),12)
    if l>=2: jar(.28,-.72 if l==2 else -.85,.05,.7,M.brk2())
    if l>=3: fence([(1.4,1.4),(1.4,-.6)]); fence([(1.4,1.4),(-1.1,1.4)])
    if l==6: charx(.42,-1.0,.56,.5)
    # qo'riqchi (qo'g'irchoq)
    rod((.5,.35,0),(.5,.35,.85),.03,M.wood()); rod((.5,.05,.62),(.5,.65,.62),.025,M.wood()); lathe(.5,.35,.4,[(.17,0),(.09,.28)],img('cf','chopon_farm',(1,1),'uv'),12); ball(.5,.35,.8,.09,M.felt()); lathe(.5,.35,.86,[(.1,0),(.07,.09),(.0,.1)],M.dark(),4)
def bozor(l):
    t,e,s=lv(l); base(3,M.pave(),.06,edge=M.stone() if t>1 else None); A=[img('a1','awn_red',(4,1),'uv',.9),img('a2','awn_blue',(4,1),'uv',.9),img('a3','awn_yel',(4,1),'uv',.9)]
    m=[M.mudb(),M.brk(),M.brk()][t-1]; h=[.8,.8,.84,.98,1.08,1.2][l-1]
    box(-.72,-.1,.05,1.15,2.45,h,m,top=.98)   # toqi: ko'p gumbazli rasta
    if l>=4: box(-.72,-.1,h-.08,1.18,2.48,.12,BAND(),bev=.01)
    for i,y in enumerate((-.9,-.1,.7)):
        mid=i==1; cap=M.turq() if (mid and l>=3) or l>=4 else M.mudb(); R=[.38,.38,.4,.42,.42,.42][l-1]*(1.18 if mid and l>=4 else 1)
        if l==6 and mid:   # ikkinchi qavat va baland gumbaz
            storey(-.72,y,h+.04,.92,.5,m,1,2,M.blue(),M.white(),.2); box(-.72,y,h+.5,.98,.98,.1,BAND(),bev=.01); dome(-.72,y,h+.6,.46,M.turq(),ribs=14,drum=BANDU(),drumh=.2)
        else: dome(-.72,y,h+.04,R,cap,drum=(M.plast() if l==2 else m) if l<4 else BANDU(),drumh=.12+(.2 if mid and l>=3 else 0),ribs=10 if l>=5 else 0,finial=l>=3)
        archdoor(-.14,y,.05,'x',.42,h*.84,M.dark(),M.plast() if l<4 else BAND(),.07)
    if l>=4: pishtoq(-.72,1.17,.05,'y',.8,h+.28,.16,m,GT() if l<6 else GB(),M.blue(),M.turq() if l<6 else M.gold())
    else: archdoor(-.72,1.13,.05,'y',.5,.7,M.dark(),M.plast(),.07)
    if l>=5:
        for y in (-1.28,1.08): bastion(-.2,y,.05,.15,h+.22,m,crown=False); dome(-.2,y,h+.27,.17,M.blue() if l==5 else M.gold(),ribs=8,drum=BANDU(),drumh=.08)
    awning(.4,-.85,.05,.95,.7,.72,A[0]); awning(.55,.35,.05,1.0,.7,.72,A[1])
    if l>=3: awning(.55,1.12,.05,.62,.6,.62,A[2])
    if l>=4: awning(1.18,-.28,.05,.5,.5,.55,A[2])
    for y,w in ((-.85,.8),(.35,.85)): box(.45,y,.05,.42,w,.24,M.woodl())
    mel=mat('qovun','f2c435','d89a20',bump=.2); tar=mat('tarvuz','3f8a34','1f5522',nscale=9,bump=0); an=mat('anor','c8283a','a01c2c',bump=0)
    pile(.45,-1.05,.28,.17,mel,9,.075,1,2,1.2); pile(.45,-.65,.28,.16,an,12,.05,2,3); pile(.45,.15,.28,.17,tar,7,.085,3,2); pile(.45,.58,.28,.16,mat('orik','ff9a2e','f0701c',bump=0),14,.045,4,3)
    pile(1.15,-.35,.05,.2,mel,9,.085,6,2,1.2); sack(1.2,.9,.05,.7,fillm=M.red()); sack(1.05,-1.2,.05,.7)
    g=img('g1','gilam_red',1,'uv',.95); box(1.1,.32,.06,.36,.55,.02,g,bev=0)
    if l==2: pile(.95,1.05,.05,.19,tar,8,.085,9,2); jar(.45,1.15,.05,.55,M.brk2()); jar(.68,1.28,.05,.45,M.blue())
    if l in (2,3): box(-.1,1.33 if l==3 else 1.2,.35,.5,.03,.5,img('su','suzani',1,'uv',.95),bev=0)
    if l>=4: jar(1.25,1.25,.05,.65,M.blue()); jar(1.0,1.32,.05,.55,M.turq())
    if l>=5: sack(1.3,-.95,.05,.7,fillm=M.straw()); crate(1.25,.62,.05,.24,rot=.2)
    if l==6: jar(1.3,-1.3,.05,.6,M.gold()); flag(-.2,1.08,h+.5,.5,FL(),.8)
def ombor(l):
    t,e,s=lv(l); base(3,M.dirt() if t<2 else M.pave(),.05,edge=M.stone() if l>=4 else None); m=[M.mud(),M.mudb(),M.brk()][t-1]
    def silo(x,y,r,h,big=False):
        lathe(x,y,.05,[(r*.96,0),(r*1.04,h*.4),(r,h)],m,28)
        for q in (.25,.62): lathe(x,y,.05+h*q,[(r*1.05,0),(r*1.07,.03),(r*1.05,.06)],M.wood(),28)
        if l>=4 or (l==3 and big): lathe(x,y,h-.1,[(r*1.02,0),(r*1.02,.13)],BANDU(),28)
        if l==6 and big: lathe(x,y,h*.42,[(r*1.045,0),(r*1.04,.13)],BANDU(),28)
        if l<4 or (l==4 and not big): lathe(x,y,.03+h,[(r*1.2,0),(r*.75,r*.42),(.04,r*.95),(.001,r*1.0)],M.straw(),24)
        else: dome(x,y,h+.03,r*1.0,M.turq() if big or l<6 else M.blue(),ribs=0 if l==4 else 12,drum=BANDU() if l==6 else None,drumh=.12 if l==6 else 0)
        archdoor(x+r*.98,y,.05,'x',.26,.5,M.wood(),M.plast(),.08)
    silo(-.6,-.6,.68,[1.17,1.2,1.3,1.5,1.66,1.95][l-1],True); silo(-.65,.8,.48,[.95,.98,1.05,1.2,1.32,1.55][l-1]); silo(.75,-.85,.42,[.85,.88,.95,1.1,1.22,1.4][l-1])
    if l>=4: silo(.42,.62,.36,[.72,.84,1.0][l-4])
    if l==6: silo(1.12,-.12,.28,.78)
    P=((.55,.35),(.8,.2),(.72,.55),(1.05,.4),(.45,.75)) if l<4 else ((1.1,.42),(1.2,.68),(.98,.62),(1.22,.95),(.95,.9),(1.05,1.18))
    for x,y in P[:[3,4,5,5,6,6][l-1]]: sack(x,y,.05,.95)
    if l<4: crate(.95,.95,.05,.3,rot=.2); crate(.55,1.15,.05,.27,rot=-.2); jar(1.2,-.2,.05,.8,M.brk2())
    else: crate(.6,1.25,.05,.27,rot=-.2); crate(.28,1.28,.05,.24,rot=.2)
    if l>=5: jar(1.32,-.55 if l==5 else -1.25,.05,.8,M.brk2())
    if l==2: jar(1.28,.05,.05,.65,M.brk2()); crate(1.25,.82,.05,.24,rot=-.3)
    if l>=2:   # narvon
        H=[.98,1.05,1.2,1.32,1.55][l-2]; a,b=(-.02,1.3),(-.32,1.12)
        for q in (-.07,.07): rod((a[0]+q,a[1],.04),(b[0]+q,b[1],H),.018,M.woodl())
        for i in range(1,7): f=i/7; rod((a[0]+(b[0]-a[0])*f-.07,a[1]+(b[1]-a[1])*f,.04+(H-.04)*f),(a[0]+(b[0]-a[0])*f+.07,a[1]+(b[1]-a[1])*f,.04+(H-.04)*f),.013,M.woodl())
def xazina(l):
    t,e,s=lv(l); base(3,M.pave(),.06,edge=M.stone()); m=[M.mudb(),M.brk(),M.brk()][t-1]; h=[1.05,1.05,1.15,1.28,1.4,1.5][l-1]
    lathe(-.2,-.2,.05,[(1.08,0),(1.08,.1),(1.0,.12),(1.0,h)],m,8,smooth=False).rotation_euler[2]=math.pi/8
    pishtoq(.72,-.2,.05,'x',.85,h+.18+(.12 if l>=4 else 0),.2,m,(GT() if l<5 else GB()) if t>1 else M.plast(),M.blue(),M.gold() if l>=4 else M.turq())
    archdoor(-.2,.72,.05,'y',.42,.72,M.iron(),BAND() if t>1 else M.plast(),.1)
    lathe(-.2,-.2,h+.03,[(1.04,0),(1.08,.05),(1.04,.12)],BANDU() if t>1 else M.plast(),8,smooth=False).rotation_euler[2]=math.pi/8
    if l==2: lathe(-.2,-.2,h*.55,[(1.015,0),(1.02,.09)],M.plast(),8,smooth=False).rotation_euler[2]=math.pi/8
    z=h+.14; R=.78
    if l==6:   # ikkinchi sakkizqirra qavat
        lathe(-.2,-.2,z-.02,[(.84,0),(.82,.44)],m,8,smooth=False).rotation_euler[2]=math.pi/8
        archdoor(.57,-.2,z+.05,'x',.24,.32,M.blue(),M.white(),.05); archdoor(-.2,.57,z+.05,'y',.24,.32,M.blue(),M.white(),.05); archdoor(.35,.35,z+.05,'x',.01,.01,M.blue(),M.white(),.01) if False else None
        lathe(-.2,-.2,z+.4,[(.86,0),(.88,.04),(.86,.1)],BANDU(),8,smooth=False).rotation_euler[2]=math.pi/8; z+=.5; R=.74
    dome(-.2,-.2,z,R,[M.mudb(),M.turq(),M.gold()][t-1],ribs=[0,0,14,14,16,18][l-1],drum=(m if l==1 else M.plast()) if t==1 else BANDU(),drumh=[.16,.16,.16,.26,.2,.24][l-1])
    if l>=4:   # burchak minorachalari
        for a,b in ((1,1),(1,-1),(-1,1)):
            x,y=-.2+a*.83,-.2+b*.83
            if a==1 and b==1: x,y=x-.05,y-.05
            bastion(x,y,.05,.17,h+.12,m,crown=False); lathe(x,y,h-.06,[(.18,0),(.18,.12)],BANDU(),18); dome(x,y,h+.18,.19,M.blue() if l<6 else M.gold(),ribs=8,drum=GT(),drumh=.06)
    c=M.gold(); pile(1.12,.65,.05,.22+.014*l,c,26+4*l,.045,1,4 if l<5 else 5,.6); pile(.55,1.15,.05,.18+.014*l,c,20+4*l,.042,2,3 if l<5 else 4,.6)
    def chest(x,y):
        box(x,y,.05,.34,.46,.22,M.wood()); lathe(x,y-.23,.27,[(.17,0),(.17,.46)],M.woodl(),16).rotation_euler=(-math.pi/2,0,0)
        for q in (-.2,0,.2): box(x,y+q,.05,.37,.04,.24,M.bronze() if l<5 else M.gold(),bev=.005)
    chest(1.05,1.1)
    if l>=5: chest(1.25,-.05 if False else .22)
    if l>=2: jar(1.2,-.95,.05,.7,M.brk2() if l==2 else M.gold())
    if l>=4: jar(1.28,-.65,.05,.55,M.blue())
    if l==6: jar(-1.0,1.25,.05,.7,M.gold()); jar(-.7,1.32,.05,.5,M.turq())
def usta(l):
    t,e,s=lv(l); base(2,M.dirt() if l<5 else M.pave(),.05,edge=M.stone() if l>=4 else None); m=[M.mud(),M.mudb(),M.brk()][t-1]; h=[.75,.75,.8,.86,.92,1.0][l-1]
    house(-.3,-.3,.05,1.1,1.1,h,m,'x',wins=1)
    if l>=2: archdoor(-.3,.24,.05,'y',.3,.5,M.dark(),M.plast())
    if l>=4:   # boloxona
        u=[.45,.48,.56][l-4]; storey(-.42,-.42,h+.05,.72,u,m,1,2,M.dark() if l<6 else M.blue(),M.plast(),.16); box(-.42,-.42,h+u+.02,.78,.78,.08,M.mudd() if l==4 else BAND(),bev=.01)
        if l>=5: dome(-.42,-.42,h+u+.08,.34,M.turq(),ribs=10,drum=BANDU(),drumh=.06+.08*(l-5))
    if l==6: box(-.3,-.3,h-.05,1.14,1.14,.11,BAND(),bev=.01); dome(.1,.1,h+.12,.14,M.gold(),drum=GT(),drumh=.05)
    if l>=3:   # mo'ri
        H=h+[.35,.55,.75,1.0][l-3]; x,y=.1,-.72; box(x,y,.05,.22,.22,H,M.brk2(),top=.8,bev=.02); box(x,y,H,.24,.24,.07,M.stone(),bev=.01); lathe(x,y,H+.07,[(.07,0),(.07,.015)],M.fire(),10)
    n=3 if l<2 else 4
    for i in range(3):
        for j in range(n-i): rod((.35+j*.13+i*.065-(n-3)*.06,.45,.11+i*.11),(.35+j*.13+i*.065-(n-3)*.06,.9,.11+i*.11),.06,M.woodl())
    k=1+.05*(l-1); lathe(.62,-.55,.05,[(.2*k,0),(.22*k,.16*k),(.13*k,.32*k),(.12*k,.33*k)],M.brk2(),18); lathe(.62,-.55,.05+.31*k,[(.1*k,0),(.1*k,.015)],M.fire(),14)
    for i in range(6 if l<2 else 9): box(-.5+(i%3)*.17,.68,.05+(i//3)*.09,.15,.24,.08,M.brk2(),bev=.01)
    rod((.32,-.05,.05),(.26,-.02,.6),.02,M.wood()); box(.26,-.02,.58,.07,.17,.07,M.iron(),bev=.01)
    if l>=3: box(.72,.02,.05,.16,.16,.16,M.wood()); box(.72,.02,.2,.13,.3,.09,M.iron(),top=1.15,bev=.015)
    if l==5 or l==6: awning(.52,-.5,.05,.5,.75,.66,img('a1','awn_red',(4,1),'uv',.9)) if l==6 else None; jar(-.75,.8,.05,.55,M.blue())
def otov1(x,y,z,s,b,lines=None,top=None,wall=None):
    lathe(x,y,z,[(.62*s,0),(.65*s,.25*s),(.62*s,.5*s)],wall or M.felt(),32); lathe(x,y,z+.34*s,[(.655*s,0),(.645*s,.16*s)],b,32); lathe(x,y,z+.02*s,[(.645*s,0),(.655*s,.05*s)],b if lines is None else M.wood(),32)
    lathe(x,y,z+.5*s,[(.66*s,0),(.6*s,.1*s),(.42*s,.26*s),(.2*s,.38*s),(.14*s,.4*s)],M.felt(),32)
    for i in range(8):
        a=i*math.pi/4+.39; rod((x+.64*s*math.cos(a),y+.64*s*math.sin(a),z+.52*s),(x+.17*s*math.cos(a),y+.17*s*math.sin(a),z+.905*s),.014*s,lines or M.red(),seg=6)
    lathe(x,y,z+.89*s,[(.17*s,0),(.16*s,.05*s),(.05*s,.08*s)],top or M.wood(),16)
    archdoor(x+.6*s,y,z,'x',.32*s,.52*s,M.wood(),M.red(),.1*s)
def otov(l):
    t,e,s=lv(l); base(4,M.dirt(),.05,edge=M.stone() if l>=5 else None)
    R,G,BL=M.red(),img('u1','gilam_red',(9,1),'uv',.95),img('u2','gilam_blue',(9,1),'uv',.95)
    b1=[R,G,G,G,BL,BL][l-1]; b2=[R,R,G,BL,BL,G][l-1]; ln=R if l==1 else None; au=M.gold()
    main=[1.23,1.25,1.31,1.42,1.5,1.6][l-1]; otov1(-.85,-.8,.05,main,b1,ln,au if l>=5 else None); otov1(-.8,1.0,.05,[.9,.9,.95,1.0,1.03,1.08][l-1],b2,ln if l<3 else None,au if l==6 else None)
    if l>=3: otov1(1.0,-1.1,.05,[.9,.95,.98,1.04][l-3],[G,R,BL,G][l-3])
    if l>=4: otov1(.45,1.38,.05,[.56,.6,.64][l-4],[G,R,BL][l-4])
    if l==6:   # bosh o'tovning naqshli etagi
        lathe(-.85,-.8,.05+.5*main,[(.675*main,0),(.62*main,.1*main)],img('ga','band',(9,1),'uv',.6),32); lathe(-.85,-.8,.05+.12*main,[(.65*main,0),(.655*main,.12*main)],BANDU(),32)
    if l>=2: flag(1.62,-1.62 if l<3 else 1.62,.05,[1.2,1.3,1.5,1.7,1.9][l-2],FL(),1)
    if l>=4: flag(-.85,-.8,.05+.96*main,.7,FL(),.9)
    if l>=5: flag(1.62,-.45,.05,1.6,FL(),1)
    if l==6: flag(-1.6,1.62,.05,1.6,FL(),1)
    x,y=.75,.45
    for i in range(9): a=i*.7; ball(x+.27*math.cos(a),y+.27*math.sin(a),.09,.075,M.rock(),sub=2,rough=.4,seed=i)
    for i in range(5): a=i*1.25; rod((x+.2*math.cos(a),y+.2*math.sin(a),.07),(x,y,.24),.032,M.wood())
    for i in range(4): lathe(x+.05*math.cos(i*1.6),y+.05*math.sin(i*1.6),.1,[(.07,0),(.08,.07),(.001,.28+.05*(i%2))],M.fire(),8)
    for a in (0,2.1,4.2): rod((x+.36*math.cos(a),y+.36*math.sin(a),.03),(x,y,.8),.018,M.wood())
    lathe(x,y,.38,[(.02,0),(.13,.04),(.17,.13),(.18,.15)],M.iron(),16)
    box(1.45,1.1,.05,.6,.9,.02,img('g1','gilam_red',1,'uv',.95),bev=0)
    if l<4: box(.5,1.55,.05,.7,.5,.02,img('g2','gilam_blue',1,'uv',.95),bev=0)
    sack(1.55,.35,.05,.8); crate(1.6,-.2 if l<5 else .08,.05,.28,rot=.3)
    if l>=2: jar(1.25,.05,.05,.6,M.brk2()); sack(1.35,.42,.05,.7)
    if l>=4:   # nayza tirgagi
        rod((1.55,.6,0),(1.55,.6,.5),.025,M.wood()); rod((1.55,1.0,0),(1.55,1.0,.5),.025,M.wood()); rod((1.55,.55,.45),(1.55,1.05,.45),.02,M.wood())
        for i in range(4): q=.64+i*.1; rod((1.64,q,.05),(1.5,q,.9),.013,M.woodl()); lathe(1.494,q,.9,[(.028,0),(.001,.12)],M.iron(),6)
def sarboz(l):
    t,e,s=lv(l); base(3,M.dirt() if l<6 else M.pave(),.05,edge=M.stone() if t>1 else None); m=[M.mud(),M.mudb(),M.brk()][t-1]; h=[.98,.98,1.06,1.22,1.34,1.5][l-1]
    house(-.85,-.1,.05,1.05,2.4,h,m,'x',door=False,wins=0)
    if l>=4: box(-.85,-.1,h-.12,1.08,2.43,.12,BAND(),bev=.01); kungura(-.35,-1.25,-.35,-.6,h+.08,m); kungura(-.35,.4,-.35,1.05,h+.08,m); kungura(-1.3,1.08,-.4,1.08,h+.08,m)
    pishtoq(-.3,-.1,.05,'x',.85 if l<4 else .95,h+.35,.24,m,[M.plast(),GT(),GB()][t-1],M.red(),M.white() if l<6 else M.gold())
    for y in (-.95,.75): archdoor(-.33,y,.05,'x',.34,.62,M.wood(),M.plast() if l<4 else BAND(),.07)
    if l>=3:
        for y in (-1.15,.95):
            H=h+[.5,.62,.7,.85][l-3]; bastion(-1.15,y,0,.24 if l<6 else .27,H,m)
            if l>=4: lathe(-1.15,y,H*.72,[(.255 if l<6 else .285,0),(.25 if l<6 else .28,.12)],BANDU(),24)
            if l>=5: dome(-1.15,y,H+.03,.22 if l<6 else .25,M.blue() if l==5 else M.turq(),ribs=10,drum=BANDU(),drumh=.1)
    if l>=5: dome(-.95,-.1,h+.1,.42 if l<6 else .5,M.turq() if l==5 else M.gold(),ribs=12,drum=BANDU(),drumh=.12+.1*(l-5))
    # mashq maydoni
    for x,y in ((.75,-.95),(.75,-.35)):
        rod((x,y,0),(x,y,.8),.04,M.wood()); rod((x,y-.24,.55),(x,y+.24,.55),.035,M.wood()); lathe(x,y,.3,[(.1,0),(.15,.12),(.13,.32),(.06,.38)],M.straw() if l<5 else M.red(),12); ball(x,y,.8,.1,M.straw())
        if l>=5: lathe(x,y,.84,[(.12,0),(.1,.07),(.01,.16)],M.iron(),12)
    def nishon(X,Y):
        o=lathe(0,0,0,[(.3,0),(.3,.06)],M.straw(),24); o.matrix_world=Matrix.Translation((X,Y,.5))@Matrix.Rotation(math.radians(75),4,'Y')
        for r,mm in ((.22,M.red()),(.14,M.white()),(.07,M.red())): o=lathe(0,0,0,[(r,0),(r,.02*(4-r*10)/3+.012)],mm,24); o.matrix_world=Matrix.Translation((X+.06,Y,.515))@Matrix.Rotation(math.radians(75),4,'Y')
        rod((X-.1,Y-.15,0),(X,Y-.1,.6),.025,M.wood()); rod((X-.1,Y+.15,0),(X,Y+.1,.6),.025,M.wood())
    nishon(1.0,1.0)
    if l>=4: nishon(.35,1.2)
    for y in (.15,.65): rod((.35,y,.0),(.35,y,.5),.03,M.wood())
    rod((.35,.1,.45),(.35,.7,.45),.025,M.wood())
    for i in range(5): y=.18+i*.11; rod((.45,y,.05),(.3,y,.95),.014,M.woodl()); lathe(.293,y,.95,[(.03,0),(.001,.13)],M.iron(),6)
    for i,y in enumerate((-.62,.42)): lathe(0,0,0,[(.17,0),(.12,.04),(.03,.07)],[M.red(),M.blue()][i],18).matrix_world=Matrix.Translation((-.27,y,.62))@Matrix.Rotation(math.pi/2,4,'Y')
    flag(1.2,-1.25,.05,1.6,FL(),1.1)
    if l>=2: flag(1.2,1.35,.05,1.3+.05*l,FL(),1)
    if l==2: crate(1.25,-.15,.05,.26,rot=.3); lathe(0,0,0,[(.15,0),(.1,.04),(.03,.06)],M.blue(),18).matrix_world=Matrix.Translation((1.3,.12,.18))@Matrix.Rotation(math.radians(65),4,'Y')
    if l>=3: fence([(1.38,-1.0),(1.38,.45)],.28)
    if l==6: flag(-.2,.28,h+.45,.5,FL(),.8); flag(-.2,-.48,h+.45,.5,FL(),.8)
def madrasa(l):
    t,e,s=lv(l); base(4,M.pave(),.07,edge=M.stone()); m=[M.mudb(),M.brk(),M.brk()][t-1]; h=[1.12,1.12,1.24,1.4,1.52,1.68][l-1]
    gl=M.blue() if l>=2 else M.dark(); fr=BAND() if t>1 else M.plast()
    box(-.25,0,.05,2.7,3.3,h,m,top=.99)
    for y in (-1.3,-.85,.85,1.3):
        archdoor(1.1,y,.07,'x',.33,h*.42,gl,fr,.08); archdoor(1.1,y,.07+h*.5,'x',.33,h*.42,gl,fr,.08)
    for x in (-1.2,-.6,0,.6):
        if l<4: archdoor(-.25+x+.3,1.65,.07,'y',.38,h*.75,gl,M.white(),.08)
        else: archdoor(-.25+x+.3,1.65,.07,'y',.36,h*.42,gl,M.white() if l<6 else BAND(),.08); archdoor(-.25+x+.3,1.65,.07+h*.5,'y',.36,h*.42,gl,M.white(),.08)
    box(-.25,0,h,2.76,3.36,.13,fr,bev=.01); box(-.25,0,h+.08,2.4,3.0,.06,M.dirt(),bev=0)
    if l>=4: kungura(-1.55,1.62,1.0,1.62,h+.12,m); kungura(1.08,.75,1.08,1.55,h+.12,m); kungura(1.08,-1.55,1.08,-.75,h+.12,m)
    ph=h+[.77,.77,.89,.95,1.0,1.1][l-1]; pishtoq(1.12,0,.07,'x',1.4,ph,.42,m,[GT(),GB(),GB()][t-1],M.blue(),[M.turq(),M.turq(),M.gold()][t-1])
    z=h+.1
    if l==6:   # gumbaz ostidagi derazali qavat
        storey(-.55,0,z,1.62,.45,m,1,3,M.blue(),M.white(),.24); box(-.55,0,z+.42,1.7,1.7,.12,BAND(),bev=.01); z+=.52
    dome(-.55,0,z,[.72,.72,.74,.82,.84,.8][l-1],M.turq(),ribs=[0,0,14,16,18,20][l-1],drum=BANDU(),drumh=[.43,.43,.48,.54,.56,.6][l-1])
    if l>=3:
        for y in (-1.15,1.15): dome(-.55,y,h+.1,[.34,.38,.4,.36][l-3],M.blue() if l<6 else M.gold(),ribs=10,drum=BANDU(),drumh=[.12,.18,.2,.22][l-3])
    mh=h+[1.0,1.06,1.5,1.75,2.0,2.4][l-1]; cap=M.turq() if l<6 else M.gold()
    for y in (-1.62,1.62): minaret(1.08,y,.05,.17 if t==1 else .2,mh,m,BANDU(),cap)
    if l>=5: minaret(-1.6,1.62,.05,.19,mh-.25,m,BANDU(),cap); minaret(-1.6,-1.62,.05,.19,mh-.25,m,BANDU(),cap)
    tree(1.62,-1.0,.05,.42,'archa',1); tree(1.62,1.0,.05,.42,'archa',2)
    if l>=2: tree(1.62,-.62,.05,.3,'archa',3); tree(1.62,.62,.05,.3,'archa',4)
    if l>=4: jar(1.7,-.35,.05,.6,M.turq()); jar(1.7,.35,.05,.6,M.turq())
def burj(l):
    t,e,s=lv(l); base(2,M.dirt() if t<2 else M.pave(),.05,edge=M.stone() if t>1 else None); m=[M.mud(),M.mudb(),M.brk()][t-1]; h=[1.97,2.0,2.19,2.42,2.62,2.95][l-1]; g=1+.02*(l-1)
    lathe(0,0,.04,[(.72*g,0),(.6*g,h*.4),(.52*g,h*.82),(.63*g,h*.9),(.66*g,h)],m,28)
    if l==2: lathe(0,0,h*.62,[(.572,0),(.56,.09)],M.plast(),28)
    if l>=3: lathe(0,0,h*.62,[(.572*g,0),(.557*g,.14)],BANDU(),28)
    if l>=4: lathe(0,0,h*.3,[(.655*g,0),(.635*g,.14)],BANDU(),28)
    if l>=6: lathe(0,0,h*.905,[(.652*g,0),(.665*g,.15)],BANDU(),28)
    if l>=4:   # tayanch burjchalar
        for a in ([math.pi*.25] if l==4 else [math.pi*.25,-math.pi*.25,math.pi*.75]):
            x,y=math.cos(a)*.66,math.sin(a)*.66; H=[.7,.85,1.05][l-4]; lathe(x,y,.04,[(.21,0),(.17,H)],m,18); dome(x,y,.04+H,.19,M.blue() if l<6 else M.gold(),ribs=8,drum=BANDU(),drumh=.08)
    for i in range(9): a=2*math.pi*(i+.5)/9; box(math.cos(a)*.6*g,math.sin(a)*.6*g,h+.02,.12,.24,.24,m,top=.7,rot=a)
    archdoor(.68*g,0,.05,'x',.3,.6,M.wood(),M.plast() if l<5 else BAND(),.1); archdoor(.53*g,0,h*.68 if l<3 else h*.7,'x',.1,.24,M.dark(),M.plast(),.08); archdoor(0,.53*g,h*.7,'y',.1,.24,M.dark(),M.plast(),.08); archdoor(0,.62*g,h*.38,'y',.1,.24,M.dark(),M.plast(),.08)
    for i in range(4): a=i*math.pi/2+math.pi/4; rod((math.cos(a)*.46,math.sin(a)*.46,h),(math.cos(a)*.46,math.sin(a)*.46,h+.62),.035,M.wood())
    if l<4: lathe(0,0,h+.6,[(.68,0),(.4,.22),(.03,.46)],M.straw() if l<3 else M.wood(),20)
    elif l==4: lathe(0,0,h+.58,[(.68,0),(.7,.05),(.66,.08)],M.wood(),20); dome(0,0,h+.64,.54,M.turq())
    else: dome(0,0,h+.6,.58 if l==5 else .64,M.turq(),ribs=12 if l==5 else 16,drum=None if l==5 else BANDU(),drumh=0 if l==5 else .12)
    flag(0,0,h+[1.0,1.0,1.0,1.24,1.28,1.5][l-1],.55+.03*l,FL(),.8+.04*l)
    if l==2: crate(.72,.62,.05,.22,rot=.3); lathe(.45,.8,.05,[(.09,0),(.1,.12),(.09,.24)],M.wood(),12)
def tz(l): return .05*(1+(l-1)*.5)
def topbase(l):
    t,e,s=lv(l); z=tz(l); base(2,M.dirt() if l<5 else M.pave(),.05,edge=M.stone() if l>=4 else None); m=[M.mudb(),M.stone(),M.brk()][t-1]
    lathe(0,0,.04,[(.86,0),(.78,.32+z),(.78,.34+z)],m,28); lathe(0,0,.36+z,[(.7,0),(.7,.035)],M.pave(),28)
    n=11
    for i in range(n): a=2*math.pi*i/n; box(math.cos(a)*.74,math.sin(a)*.74,.36+z,.13,.26,.17+.015*(l-1),m,top=.75,rot=a)
    if l==2: lathe(0,0,.2,[(.83,0),(.82,.07)],M.plast(),28)
    if l>=4: lathe(0,0,.2,[(.835,0),(.815,.13)],BANDU(),28)
    if l>=4:   # chekka minorachalar
        for a in ([math.pi*.75,-math.pi*.25] if l==4 else [math.pi*.75,-math.pi*.25,-math.pi*.75]):
            x,y=math.cos(a)*.8,math.sin(a)*.8; H=[.5,.6,.72][l-4]; lathe(x,y,.04,[(.17,0),(.14,H)],m,18); dome(x,y,.04+H,.155,M.blue() if l<6 else M.gold(),ribs=8,drum=BANDU(),drumh=.06)
    pile(.72,.72,.05,.14,M.iron(),6,.075,1,2)
    if l==2 or l==3: pile(.82,-.5,.05,.12,M.iron(),4,.07,3,2)
    if l>=5: pile(.42,.9,.05,.13,M.iron(),6,.07,5,2)
def cannon(l,ang):
    """to'p - 16 yo'nalish, asos ustida. 6-darajada qo'sh og'iz"""
    t,e,s=lv(l); R=Matrix.Rotation(ang,4,'Z'); before=set(bpy.data.objects); z=.42+tz(l); k=.9+.08*s; m=[M.iron(),M.bronze(),M.gold()][t-1]; ring=[M.iron(),M.bronze(),M.bronze(),M.iron(),M.gold(),M.blue()][l-1]
    prof=[(.001,-.06),(.06,-.05),(.03,0),(.15,.03),(.17,.08),(.15,.12),(.14,.4),(.155,.42),(.155,.47),(.125,.49),(.11,.82),(.15,.87),(.15,.93),(.085,.94),(.08,.7)]
    for yy in ((0,) if l<6 else (-.135,.135)):
        f=1 if l<6 else .8; T=Matrix.Translation((-.3,yy,z+.27))@Matrix.Rotation(math.radians(78),4,'Y')
        o=lathe(0,0,0,[(r*k*f,h*k) for r,h in prof],m,22); o.matrix_world=T
        if l in (2,4,6):
            for q,rr in ((.2,.155),(.42,.158),(.62,.13)): o=lathe(0,0,q*k,[(rr*k*f,0),(rr*k*f*1.05,.02),(rr*k*f,.05)],ring,22); o.matrix_world=T@Matrix.Translation((0,0,q*k))
    w0=.2 if l<6 else .3; wr=.23*k if l<4 else .26*k
    for q in (-1,1):
        w=lathe(0,0,0,[(wr,0),(wr,.06)],M.wood(),20); w.matrix_world=Matrix.Translation((0,q*w0+(-.06 if q<0 else 0),z+.2))@Matrix.Rotation(-math.pi/2,4,'X'); w=lathe(0,0,0,[(.07*k,0),(.05,.1)],M.bronze() if l<5 else M.gold(),12); w.matrix_world=Matrix.Translation((0,q*w0,z+.2))@Matrix.Rotation(-q*math.pi/2,4,'X')
        box(-.12,q*(w0-.07),z+.1,.72,.07,.17,M.woodl() if l<5 else M.red(),bev=.015)
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-before: o.matrix_world=R@o.matrix_world
def manjaniq(l):
    t,e,s=lv(l); base(3,M.dirt() if l<5 else M.pave(),.05,edge=M.stone() if l>=4 else None); m=[M.mudb(),M.stone(),M.brk()][t-1]; H=.04*s+(.06 if l>=4 else 0)+(.08 if l==6 else 0)
    lathe(0,0,.04,[(1.28,0),(1.18,.26+H),(1.18,.28+H)],m,8,smooth=False); z=.3+H
    if l==2: lathe(0,0,.16,[(1.245,0),(1.225,.07)],M.plast(),8,smooth=False)
    if l>=4: lathe(0,0,.1,[(1.275,0),(1.235,.14)],BAND(),8,smooth=False)
    W=M.woodl(); D=M.wood(); I=M.iron() if l<6 else M.gold(); bpy.context.view_layer.update(); before=set(bpy.data.objects)
    for q in (-1,1):
        rod((-.75,q*.4,z+.06),(.85,q*.4,z+.06),.07,D); rod((-.55,q*.4,z),(.05,q*.3,z+1.25),.06,W); rod((.65,q*.4,z),(.05,q*.3,z+1.25),.06,W); rod((-.25,q*.38,z+.6),(.35,q*.38,z+.6),.045,D)
        if l>=2: rod((-.23,q*.352,z+.67),(-.15,q*.342,z+.83),.072,M.iron()); rod((.33,q*.352,z+.67),(.25,q*.342,z+.83),.072,M.iron())
        if l>=4: rod((-.42,q*.4,z+.25),(.52,q*.4,z+.25),.045,D); rod((.05,q*.4,z),(.05,q*.3,z+1.2),.05,W)
    for x in (-.6,.7): rod((x,-.5,z+.06),(x,.5,z+.06),.06,D)
    rod((.05,-.42,z+1.22),(.05,.42,z+1.22),.055,I); a=Vector((.05,0,z+1.25)); d=Vector((-.80,0,.62)).normalized()
    rod(a-d*.5,a+d*1.25,.065,W,.035); p=a-d*.5; c=.42 if l<4 else .5; box(p.x,p.y,p.z-.5-(c-.42),c,c,c,D)
    if l>=4:
        for q in (.06,.36): box(p.x,p.y,p.z-.58+q,c+.03,c+.03,.06,I,bev=.005)
    pile(p.x,p.y,p.z-.13,.16,M.rock(),7,.085,2,2); rod(p,(p.x,p.y,p.z-.1),.04,M.iron())
    u=a+d*1.25; rod(u,(u.x+.12,0,u.z-.55),.014,M.rope()); ball(u.x+.12,0,u.z-.62,.12 if l<6 else .15,M.rock() if l<6 else M.iron(),rough=.3)
    if l>=3:
        for q in (-1,1): w=lathe(0,0,0,[(.2,0),(.2,.07)],D,18); w.matrix_world=Matrix.Translation((.72,q*.52,z+.2))@Matrix.Rotation(-math.pi/2,4,'X')
    if l>=5: flag(.05,.42,z+1.2,.7,FL(),.8)
    if l==6: flag(.05,-.42,z+1.2,.7,FL(),.8)
    bpy.context.view_layer.update(); k=[1,1,1,1.12,1.16,1.27][l-1]; S=Matrix.Translation((0,0,z))@Matrix.Scale(k,4)@Matrix.Translation((0,0,-z))
    for o in set(bpy.data.objects)-before: o.matrix_world=S@o.matrix_world
    pile(.75,.95,z if l<4 else z-.0,.2,M.rock(),8 if l<2 else 12,.1,3,2 if l<2 else 3)
    if l>=5:   # sakkizqirra qirg'oq kunguralari
        for i in range(8):
            a=math.pi/4*i; x,y=math.cos(a)*1.1,math.sin(a)*1.1
            if x+y<1.0 or l==6: box(x,y,z-.02,.2,.2,.2 if l==5 else .28,m,top=.75,rot=a)
            if l==6 and x+y<.9: dome(x,y,z+.26,.11,M.blue(),finial=False)
def devor(l,cx,cy):
    """1 katakli devor: cx - blender +x qo'shni, cy - +y qo'shni"""
    t,e,s=lv(l); m=[M.mud(),M.mudb(),M.brk()][t-1]; h=[.72,.76,.86,.98,1.1,1.24][l-1]; r=[0,0,0,.015,.02,.035][l-1]
    lathe(0,0,0,[(.34+r,0),(.29+r,h*.8),(.31+r,h*.86),(.31+r,h+.08)],m,20)
    if t==1:
        lathe(0,0,h+.08,[(.3,0),(.2,.1),(.001,.16)],m,20)
        if l==2: lathe(0,0,h*.88,[(.325,0),(.325,.07)],M.plast(),20)
    elif l<5:
        for i in range(5): a=2*math.pi*i/5+.3; box(math.cos(a)*.24,math.sin(a)*.24,h+.07,.1,.17,.15,m,top=.65,rot=a)
    if l>=4: lathe(0,0,h*.62,[(.315+r,0),(.31+r,.13)],BANDU(),20)
    if l>=5: dome(0,0,h+.08,.2 if l==5 else .25,M.turq() if l==5 else M.blue(),ribs=8,finial=l==6)
    if l==6: lathe(0,0,h*.26,[(.36,0),(.352,.12)],BANDU(),20); lathe(0,0,h+.02,[(.355,0),(.355,.06)],M.gold(),20)
    w=.36+r*1.5; H=h*.88
    if cx: box(.5,0,0,1.0,w,H,m,topy=.66,bev=.01); kungura(.24,.07,.76,.07,H-.01,m,.18,.17,.1,.07)
    if cy: box(0,.5,0,w,1.0,H,m,top=.66,bev=.01); kungura(.07,.24,.07,.76,H-.01,m,.18,.17,.1,.07)
    if l>=4:   # koshin hoshiya
        if cx: box(.5,0,H-.24,.5,w*.8,.1,BAND(),bev=.005)
        if cy: box(0,.5,H-.24,w*.8,.5,.1,BAND(),bev=.005)
    if l==2:   # yog'och to'sin uchlari
        if cx: [rod((x,0,H*.62),(x,.24,H*.62),.028,M.wood()) for x in (.4,.6)]
        if cy: [rod((0,y,H*.62),(.24,y,H*.62),.028,M.wood()) for y in (.4,.6)]
def chinor(t): tree(0,0,0,1.25,'chinor',7)
def meva(t): tree(0,0,0,.62,'meva',11)
def archa(t): tree(0,0,0,.8,'archa',1)
def terak(t): tree(0,0,0,.95,'terak',4)
def hovuz(t):
    base(3,M.pave(),.05); 
    lathe(0,0,.03,[(1.12,0),(1.12,.2),(1.0,.22),(.94,.2),(.94,.05)],M.stone(),8,smooth=False); lathe(0,0,.1,[(.96,0),(.96,.06)],M.water(),8,smooth=False)
    lathe(0,0,.1,[(.2,0),(.14,.1),(.09,.3),(.32,.38),(.35,.43),(.08,.4),(.06,.62),(.16,.68),(.17,.72),(.03,.7)],M.white(),20); lathe(0,0,.5,[(.31,0),(.31,.02)],M.water(),20)
    for a in (.78,2.36,3.93,5.5): tree(math.cos(a)*1.55*.82,math.sin(a)*1.55*.82,.04,.36,'archa',2)
def gulzor(t):
    lathe(0,0,0,[(.42,0),(.42,.12),(.36,.13)],M.brk2(),18); ball(0,0,.08,.36,M.leaf(),sz=.4,rough=.3); r=random.Random(3)
    for i in range(26): a=i*2.4;d=.35*math.sqrt(i/26); ball(math.cos(a)*d,math.sin(a)*d,.25-.1*d+r.random()*.04,.05,[M.red(),mat('gulp','f06ab0','d04a90',bump=0),M.straw(),M.white()][i%4],sub=2)
def bayroq(t): lathe(0,0,0,[(.26,0),(.2,.12),(.12,.16)],M.stone(),12); flag(0,0,.1,1.9,img('ff2','atlas_blue',(1,.3),'uv',.8),1.5)
def tosh(t):
    for i,(x,y,r) in enumerate(((0,0,.42),(.3,.25,.24),(-.25,.32,.2),(.35,-.25,.17))): ball(x,y,r*.45,r,M.rock(),sz=.8,rough=.5,seed=i+2)
def buta(t):
    for i,(x,y,r) in enumerate(((0,0,.3),(.22,.18,.2),(-.2,.2,.2))): ball(x,y,r*.6,r,M.leaf() if i else M.leafd(),sz=.8,rough=.5,seed=i)
def rubble(n):
    r=random.Random(n); base(n,mat('ash','8a6a48','5c452e',bump=.6),.04)
    for i in range(16*n):
        x,y=r.uniform(-.42,.42)*n,r.uniform(-.42,.42)*n; s=r.uniform(.08,.24); d=1-max(abs(x),abs(y))/(n*.5)
        o=box(x,y,.02+d*.12*r.random(),s*1.3,s,s*.8,r.choice([M.mudb(),M.mud(),M.brk(),M.mudd()]),bev=.02,rot=r.random()*3); o.rotation_euler[0]=r.uniform(-.5,.5)
    for i in range(4*n): x,y=r.uniform(-.3,.3)*n,r.uniform(-.3,.3)*n; a=r.random()*6.28; rod((x,y,.08),(x+.5*math.cos(a),y+.5*math.sin(a),r.uniform(.1,.5)),.04,mat('burnt','4a3222','2a1a12'))
    for s in ((-1,-1),(-1,1)): box(s[0]*n*.3,s[1]*n*.3,.02,.35,.5,.3+.15*n*r.random(),M.mudb(),top=.7)
def scaffold(n):
    k=n/2-.2; h=.7+.22*n; base(n,M.dirt(),.05); 
    for a,b in ((-k,-k),(k,-k),(-k,k),(k,k),(0,k),(k,0),(-k,0),(0,-k)): rod((a,b,0),(a,b,h),.04,M.woodl())
    for z in (h*.5,h*.92):
        for a,b in (((-k,-k),(k,-k)),((k,-k),(k,k)),((k,k),(-k,k)),((-k,k),(-k,-k))): rod((*a,z),(*b,z),.03,M.wood())
    box(0,-k,h*.5,2*k,.26,.03,M.woodl()); box(-k,0,h*.92,.26,2*k,.03,M.woodl()); rod((k,-k,0),(k,k*.2,h*.92),.025,M.wood())
    box(-.1,-.1,.04,n*.6,n*.6,h*.42,M.mudb()); box(-.3,-.3,h*.4,n*.32,n*.32,h*.25,M.mudb())
    for i in range(8): box(k*.6+(i%2)*.17,k*.45+(i//4)*.09,.05+(i%4)//2*.09,.15,.22,.08,M.brk2(),bev=.01)
    sack(-k*.3,k*.75,.05,.7)
# nom: (funksiya, o'lcham, balandlik)
B={'dala':(dala,3,2.3),'bozor':(bozor,3,3.2),'ombor':(ombor,3,3.6),'xazina':(xazina,3,3.6),'sarboz':(sarboz,3,3.4),'otov':(otov,4,3.2),'usta':(usta,2,2.6),'madrasa':(madrasa,4,5.4),'burj':(burj,2,5.6),'top':(topbase,2,1.5),'manjaniq':(manjaniq,3,3.9)}
D={'chinor':(chinor,2,2.6),'meva':(meva,1,1.6),'archa':(archa,1,1.8),'terak':(terak,1,3),'hovuz':(hovuz,3,1.5),'gulzor':(gulzor,1,.8),'bayroq':(bayroq,1,3),'tosh':(tosh,1,1),'buta':(buta,1,1)}
def go(name,fn,n,zmax,prev):
    reset(24 if prev else 96); fn(); catcher()
    k=.5 if prev else 1; name='prev_'+name if prev else name
    w=int((n+(3.4 if 'ark_' in name else 1.6))*128*k); top=int((zmax*PXU*.866+n*32)*k)+10; h=top+int((n*32+24)*k); w+=w%2;h+=h%2
    camera(w,h,top,k); render(f'{OUT}/b/{name}.png')
    META[name]={'ax':w/2,'ay':top}
META={}
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; prev='prev' in a; names=[x for x in a if x!='prev']; os.makedirs(f'{OUT}/b',exist_ok=True); jobs=[]
    for t in range(1,7):
        for k,(f,n,z) in B.items(): jobs.append((f'{k}_{t}',lambda f=f,t=t:f(t),n,z))
        for cx in (0,1):
            for cy in (0,1): jobs.append((f'devor_{t}_{cx}{cy}',lambda t=t,cx=cx,cy=cy:devor(t,cx,cy),2,2.2))
        for i in range(16): jobs.append((f'cannon_{t}_{i}',lambda t=t,i=i:cannon(t,i*math.pi/8),2,1.5))
    for l in range(1,7): jobs.append((f'ark_{l}',lambda l=l:ark(l),5,8))
    for k,(f,n,z) in D.items(): jobs.append((k,lambda f=f:f(1),n,z))
    for n in (1,2,3,4,5): jobs.append((f'rubble_{n}',lambda n=n:rubble(n),n,1.5)); jobs.append((f'scaf_{n}',lambda n=n:scaffold(n),n,2.6))
    if names and names[0].startswith('part'):
        i,m=map(int,names[0][4:].split('/')); jobs=jobs[i::m]
    elif names: jobs=[j for j in jobs if any(j[0]==x or j[0].startswith(x+'_') for x in names)]
    import time
    for j in jobs:
        t0=time.time()
        try: go(*j,prev)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAIL',j[0])
        print('OK',j[0],round(time.time()-t0,1),flush=True)
    json.dump(META,open(f'{OUT}/b/meta_{os.getpid()}.json','w'))
