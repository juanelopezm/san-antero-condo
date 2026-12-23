# quick top view of a unit with its walking area
import bpy,sys,os;os.environ['SCENE']=sys.argv[1]
import units,kit
from PIL import Image,ImageDraw
F=[f for f in units.G['arch']];X=[v for f in F for v in f[0] if -.1<v.z<3];x0,x1=min(v.x for v in X)-.2,max(v.x for v in X)+.2;y0,y1=min(v.y for v in X)-.2,max(v.y for v in X)+.2;k=60
im=Image.new('RGB',(int((x1-x0)*k),int((y1-y0)*k)),'white');d=ImageDraw.Draw(im,'RGBA');T=lambda x,y:((x-x0)*k,(y1-y)*k)
for a,b,c,e in kit.ROOM:d.rectangle((*T(a,e),*T(b,c)),fill=(90,200,120,90))
for a,b,c,e in kit.BLOCK:d.rectangle((*T(a,e),*T(b,c)),fill=(230,80,60,70))
for vs,m,_ in F:
    zs=[v.z for v in vs]
    if max(zs)-min(zs)>.02 or not .02<zs[0]<2.4:
        if min(zs)<1.4 and max(zs)>.05:
            P=[T(v.x,v.y) for v in vs];d.line(P+[P[0]],fill=(0,0,0,255) if m in('paint','splitg','splitb') else (40,90,200,130))
for i in range(int(x0),int(x1)+1):d.text(T(i,y0+.25),str(i),fill='red')
for i in range(int(y0),int(y1)+1):d.text(T(x0+.02,i),str(i),fill='red')
im.save(f'plan{sys.argv[1]}.png')
