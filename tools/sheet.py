import sys
from PIL import Image
out=sys.argv[1]; cols=int(sys.argv[2]); fs=sys.argv[3:]; ims=[Image.open(f).convert('RGBA') for f in fs]
w=max(i.width for i in ims);h=max(i.height for i in ims); r=(len(ims)+cols-1)//cols
s=Image.new('RGBA',(w*cols,h*r),(142,160,80,255))
for k,i in enumerate(ims): s.alpha_composite(i,((k%cols)*w+(w-i.width)//2,(k//cols)*h+h-i.height))
s.convert('RGB').save(out)
