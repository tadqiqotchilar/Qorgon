"""O'zbek milliy naqshlari: girih, atlas, gilam, suzani (o'zimiz chizamiz)."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')
S=1024
def star(cx,cy,r1,r2,n,rot=0):
    return [(cx+(r1 if i%2==0 else r2)*math.cos(rot+math.pi*i/n),cy+(r1 if i%2==0 else r2)*math.sin(rot+math.pi*i/n)) for i in range(2*n)]
def girih(name,bg,starc,crossc,line,gold):
    im=Image.new('RGB',(S,S),bg); d=ImageDraw.Draw(im); n=4; c=S/n
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            x=(i+.5)*c;y=(j+.5)*c
            p=star(x,y,c*.52,c*.375,8); d.polygon(p,fill=starc); d.line(p+[p[0]],fill=line,width=11)
            p=star(x,y,c*.30,c*.17,8,math.pi/8); d.polygon(p,fill=bg); d.line(p+[p[0]],fill=line,width=7)
            d.ellipse([x-c*.09,y-c*.09,x+c*.09,y+c*.09],fill=gold)
            x=i*c;y=j*c
            p=star(x,y,c*.2,c*.1,4); d.polygon(p,fill=crossc); d.line(p+[p[0]],fill=line,width=6)
    im.filter(ImageFilter.GaussianBlur(1)).save(f'{T}/{name}.png')
girih('girih_blue',(20,62,140),(28,160,190),(240,190,70),(238,244,240),(245,200,80))
girih('girih_turq',(18,130,150),(235,240,230),(26,70,150),(18,60,130),(245,195,70))
def bandtile(name,bg,a,b):
    im=Image.new('RGB',(S,S),bg); d=ImageDraw.Draw(im)
    for i in range(8):
        x=i*128+64
        for yy in (256,768):
            d.polygon([(x-56,yy),(x,yy-190),(x+56,yy),(x,yy+190)],fill=a); d.polygon([(x-26,yy),(x,yy-95),(x+26,yy),(x,yy+95)],fill=b)
        d.ellipse([x+64-22,512-22,x+64+22,512+22],fill=b); d.ellipse([x+64-22,-22,x+64+22,22],fill=b); d.ellipse([x+64-22,1002,x+64+22,1046],fill=b)
    im.save(f'{T}/{name}.png')
bandtile('band',(22,70,150),(240,244,236),(30,170,190))
def atlas(name,cols,seed):
    """Xon-atlas: abr naqshi, bo'yi bilan yo'llar va alangasimon uchlar"""
    random.seed(seed); im=Image.new('RGB',(S,S),cols[0]); d=ImageDraw.Draw(im); w=S//8
    for i in range(8):
        x=i*w; c1=cols[i%len(cols)]; c2=cols[(i+2)%len(cols)]; c3=cols[(i+3)%len(cols)]
        d.rectangle([x,0,x+w,S],fill=c1)
        for k in range(-1,3):
            y=k*512+(256 if i%2 else 0)
            for (hw,hh,c) in ((.46,235,c2),(.3,160,(250,240,215)),(.18,95,c3)):
                pts=[]
                for s in range(41):
                    t=s/40*2-1; ww=w*hw*(1-abs(t)**1.3); jag=(6 if s%2 else -6)
                    pts.append((x+w/2+ww+jag*(abs(t)<.95),y+256+t*hh))
                pts+= [(2*(x+w/2)-px,py) for px,py in reversed(pts)]
                d.polygon(pts,fill=c)
    im.save(f'{T}/{name}.png')
atlas('atlas_red',[(178,24,38),(245,178,40),(24,92,120),(120,20,60),(20,130,95)],1)
atlas('atlas_blue',[(24,70,160),(240,190,60),(26,150,170),(90,30,110),(220,60,60)],2)
atlas('atlas_green',[(20,110,70),(245,200,70),(150,24,44),(20,70,110)],3)
def gilam(name,bg,b,c):
    im=Image.new('RGB',(S,S),bg); d=ImageDraw.Draw(im)
    for k,(m,col) in enumerate(((0,b),(40,(238,220,180)),(60,bg),(110,c),(130,bg))): d.rectangle([m,m,S-1-m,S-1-m],fill=col)
    for i in range(20):
        t=62+i*46
        for (x,y) in ((t,85),(t,S-85),(85,t),(S-85,t)): d.polygon([(x-18,y),(x,y-18),(x+18,y),(x,y+18)],fill=c)
    for i in range(3):
        for j in range(3):
            x=256+i*256;y=256+j*256
            for r,col in ((105,(238,220,180)),(92,b),(66,c),(40,bg),(20,(238,220,180))): d.polygon(star(x,y,r,r*.78,8),fill=col)
    im.save(f'{T}/{name}.png')
gilam('gilam_red',(140,22,30),(30,40,80),(226,150,50)); gilam('gilam_blue',(24,50,110),(130,24,36),(230,170,70))
def suzani(name):
    im=Image.new('RGB',(S,S),(242,230,205)); d=ImageDraw.Draw(im)
    for i in range(3):
        for j in range(3):
            x=S/6+i*S/3;y=S/6+j*S/3
            for r,col in ((140,(170,26,40)),(112,(242,230,205)),(98,(200,50,50)),(60,(30,80,110)),(32,(240,180,60))): d.polygon(star(x,y,r,r*.88,12),fill=col)
    for i in range(4):
        for j in range(4):
            x=i*S/3;y=j*S/3; d.polygon(star(x,y,50,18,4),fill=(40,110,70))
    im.save(f'{T}/{name}.png')
suzani('suzani')
def stripe(name,cols):
    im=Image.new('RGB',(S,S)); d=ImageDraw.Draw(im); w=S/len(cols)/3
    for i in range(len(cols)*3): d.rectangle([i*w,0,(i+1)*w,S],fill=cols[i%len(cols)])
    im.save(f'{T}/{name}.png')
stripe('chopon_blue',[(28,74,150),(28,74,150),(240,190,70),(26,140,170),(240,236,220),(26,140,170),(120,30,60)])
stripe('chopon_red',[(150,26,34),(150,26,34),(240,180,60),(90,20,50),(240,230,210),(90,20,50),(40,40,60)])
stripe('chopon_farm',[(60,110,80),(60,110,80),(230,200,110),(130,60,50),(230,200,110),(40,80,100)])
stripe('awn_red',[(190,34,40),(245,235,215)]); stripe('awn_blue',[(24,120,160),(245,235,215)]); stripe('awn_yel',[(236,170,44),(245,235,215)])
print(os.listdir(T))
