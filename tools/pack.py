"""Render natijalarini WebP atlaslarga yig'ish. python pack.py [b] [u] [g] [m]"""
import json,glob,os,re,sys
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageChops
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); O=H+'/out'; A=os.path.join(H,'..','public','assets'); os.makedirs(A,exist_ok=True)
def crop(im,ax,ay,thr=7):
    a=np.array(im); al=a[...,3]; al[al<thr]=0; a[al==0]=0; ys,xs=np.nonzero(al)
    if len(ys)==0: return None
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; return Image.fromarray(a[y0:y1,x0:x1]),float(ax-x0),float(ay-y0)
def pack(items,size,pref,q=90):
    """javonli joylash; items: nom->(rasm,ax,ay)"""
    fr={}; pages=[]; names=sorted(items,key=lambda n:-items[n][0].height); cur=None
    for n in names:
        im,ax,ay=items[n]; w,h=im.width+2,im.height+2; ok=False
        for pi,pg in enumerate(pages):
            for sh in pg['sh']:
                if h<=sh[1] and sh[2]+w<=size: x,y=sh[2],sh[0]; sh[2]+=w; ok=True; break
            if not ok and pg['y']+h<=size: x,y=0,pg['y']; pg['sh'].append([y,h,w]); pg['y']+=h; ok=True
            if ok: break
        if not ok: pages.append(dict(im=Image.new('RGBA',(size,size)),sh=[[0,h,w]],y=h)); pi=len(pages)-1; x=y=0
        pages[pi]['im'].paste(im,(x+1,y+1)); fr[n]=[pi,x+1,y+1,im.width,im.height,round(ax,1),round(ay,1)]
    for i,p in enumerate(pages): p['im'].crop((0,0,size,min(size,p['y']))).save(f'{A}/{pref}{i}.webp',quality=q,method=4,alpha_quality=95)
    return dict(pages=len(pages),frames=fr)
def job_b():
    meta={}; [meta.update(json.load(open(f))) for f in glob.glob(O+'/b/meta_*.json')]
    it={n:c for n,m in meta.items() if os.path.exists(f'{O}/b/{n}.png') and (c:=crop(Image.open(f'{O}/b/{n}.png').convert('RGBA'),m['ax'],m['ay'],16))}
    j=pack(it,2048,'b'); json.dump(j,open(A+'/b.json','w'),separators=(',',':')); return 'b',j['pages'],len(it)
def grade(im,g=1.10,sat=1.12):
    """askarlar maysa ustida yorqinroq ko'rinsin"""
    a=np.asarray(im).astype(np.float32); c=a[...,:3]; l=c.mean(-1,keepdims=True); c=np.clip((l+(c-l)*sat)*g,0,255); return Image.fromarray(np.concatenate([c,a[...,3:]],-1).astype('uint8'),'RGBA')
def job_u():   # dushman aravasi faqat 2-5 daraja (raidWave): qizil 1 va 4 ko'rinish yig'ilmaydi
    out={}
    def one(f):
        n=os.path.basename(f)[:-4]; m=json.load(open(f[:-4]+'.json')); im=grade(Image.open(f).convert('RGBA')); c=m['cell']; it={}
        for d in range(8):
            for k in range(m['cols']):
                r=crop(im.crop((k*c,d*c,k*c+c,d*c+c)),c/2,c*.74)
                if r: it[f'{d}_{k}']=r
        size=1024 if m['cols']*8*np.mean([v[0].width*v[0].height for v in it.values()])<900000 else 2048
        return n,pack(it,size,'u_'+n+'_',78 if 'arava' in n else 88)
    with ThreadPoolExecutor(6) as ex:
        for n,j in ex.map(one,sorted(f for f in glob.glob(O+'/u/*.png') if not re.search('arava_red_[14]',f))): out[n]=j
    json.dump(out,open(A+'/u.json','w'),separators=(',',':')); return 'u',{k:v['pages'] for k,v in out.items()}
def job_i():
    n=0
    for f in glob.glob(O+'/i/*.png'):
        im=Image.open(f).convert('RGBA'); r=crop(im,0,0)[0]; k=int(max(r.width,r.height)*1.06); q=Image.new('RGBA',(k,k)); q.paste(r,((k-r.width)//2,(k-r.height)//2)); q=q.resize((256,256),Image.LANCZOS); al=q.getchannel('A'); e=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.1)); o=Image.new('RGBA',q.size,(36,20,10,255)); o.putalpha(e); q=Image.alpha_composite(o,grade(q,1.08,1.12)); q.save(f'{A}/i_{os.path.basename(f)[:-4]}.webp',quality=90); n+=1
    return n
def job_g():
    r=[]
    for n in ('vodiy','sahro','tog'):
        f=f'{O}/g/{n}.png'
        if not os.path.exists(f): continue
        im=Image.open(f).convert('RGB'); im=ImageEnhance.Color(im).enhance(1.05)
        for i in range(3):
            for j in range(2): im.crop((i*2048,j*1728,i*2048+2048,j*1728+1728)).save(f'{A}/g_{n}_{i}{j}.webp',quality=84,method=4)
        r.append(n)
    return r
def job_p():
    """portretlar: figura kadrni to'ldiradi, pastga tekislangan kvadrat"""
    fs=sorted(f for f in glob.glob(O+'/p/*.png') if 'arava_red' not in f)
    for f in fs:
        im=grade(Image.open(f).convert('RGBA'),1.06,1.10); r=crop(im,0,0)[0]; k=int(max(r.width,r.height)*1.04); q=Image.new('RGBA',(k,k)); q.paste(r,((k-r.width)//2,k-r.height)); q.resize((320,320),Image.LANCZOS).save(f'{A}/p_{os.path.basename(f)[:-4]}.webp',quality=90)
    return len(fs)
def job_m():
    """xarita_gen.py + blender/xarita.py -> yurish xaritasi"""
    im=Image.open(O+'/x/xarita.png').convert('RGB'); im=ImageEnhance.Color(im).enhance(1.04).filter(ImageFilter.UnsharpMask(1.2,45,2)); im.save(A+'/map.webp',quality=82,method=6); return im.size
J=dict(b=job_b,u=job_u,g=job_g,i=job_i,p=job_p,m=job_m)
if __name__=='__main__':
    for k in (sys.argv[1:] or J): print(k,J[k]())
