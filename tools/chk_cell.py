"""varaq kadrlari katak chetiga tegmasligini tekshirish: python chk_cell.py nom..."""
import json,sys,glob,os,numpy as np; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
for f in sorted(sum([glob.glob(f'{H}/out/u/{n}*.png') for n in sys.argv[1:]],[])):
    m=json.load(open(f[:-4]+'.json')); c=m['cell']; a=np.array(Image.open(f).convert('RGBA'))[...,3]; mn=dict(tepa=999,chap=999,past=999,ong=999); bad=[]
    for d in range(8):
        for k in range(m['cols']):
            ys,xs=np.nonzero(a[d*c:d*c+c,k*c:k*c+c]>7); v=dict(tepa=ys.min(),chap=xs.min(),past=c-1-ys.max(),ong=c-1-xs.max()); mn={q:int(min(mn[q],v[q])) for q in mn}
            if min(v.values())<1: bad.append(f'{d}_{k}')
    print(os.path.basename(f),c,mn,'KESILGAN' if bad else 'OK',len(bad),bad[:6])
