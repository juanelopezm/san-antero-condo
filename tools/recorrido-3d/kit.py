# indoor kit: walls, doors, furniture. Units in metres, floor z=0. Each piece has its back at y=0 and comes out to +y unless noted
import math
from geo import *
H=2.75;ROOM=[];BLOCK=[];LAMP=[];SIGN=[1]
PLAIN=dict(paint='f1efea',ceil='f4f3f0',trim='f4f4f1',wood='2f211b',wood2='5b3a26',sheet='f4f3ef',steel2='a9acae',steeld='4b4e51',screen='0d0e10',navy='1d2c4a',navy2='22365c',plas='26272a',plasw='e9e7e1',cream='d9cdb4',curt='cdbb98',curtw='e6e0d2',teal='1c8f95',red='c8202c',green='8fae2c',orange='d9632a',bluebed='1f3557',lamp='ffffff',gold='a48a45',mirror='c9d3d8',cer='f5f5f3',stone='2b2c2f',cab='2c2321',cabw='6b5a4b',cabm='4a1c14',tan='c8a783',glassy='b9c6c9',frost='c3ccd0',redwoodp='a53c1f',grey2='8d9598',pink='d0506a',white2='ffffff',lemon='b9cf4f',aqua='58b9b6')
def room(x0,x1,y0,y1):ROOM.append([round(v,2) for v in(x0,x1,y0,y1)])
def block(x0,x1,y0,y1,m=.22):
    P=[M[-1]@Vector((x,y,0)) for x in(x0,x1) for y in(y0,y1)];X=[p.x for p in P];Y=[p.y for p in P];BLOCK.append([round(v,2) for v in(min(X)-m,max(X)+m,min(Y)-m,max(Y)+m)])
def W(p,q,holes=(),t=.12,h=None,m='paint',mb=None,z0=0):
    "wall p->q; front (m) is on the right hand, back (mb) on the left; holes (u0,u1,z0,z1)"
    h=h or H;mb=mb or m;dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy)
    with at(p[0],p[1],0,math.atan2(dy,dx)):
        U=sorted({0,L,*[v for a in holes for v in a[:2]]});Z=sorted({z0,h,*[v for a in holes for v in a[2:4]]})
        no=lambda a,b:any(k[0]<a<k[1] and k[2]<b<k[3] for k in holes)
        for a,b in zip(U,U[1:]):
            for c,d in zip(Z,Z[1:]):
                if no((a+b)/2,(c+d)/2):continue
                face([(a,-t/2,c),(b,-t/2,c),(b,-t/2,d),(a,-t/2,d)],m);face([(b,t/2,c),(a,t/2,c),(a,t/2,d),(b,t/2,d)],mb)
        for a,b,c,d in [k[:4] for k in holes]:
            if c>.01:face([(a,-t/2,c),(b,-t/2,c),(b,t/2,c),(a,t/2,c)],m)
            face([(a,t/2,d),(b,t/2,d),(b,-t/2,d),(a,-t/2,d)],m);face([(a,-t/2,c),(a,t/2,c),(a,t/2,d),(a,-t/2,d)],m);face([(b,t/2,c),(b,-t/2,c),(b,-t/2,d),(b,t/2,d)],m)
        face([(0,t/2,z0),(0,-t/2,z0),(0,-t/2,h),(0,t/2,h)],m);face([(L,-t/2,z0),(L,t/2,z0),(L,t/2,h),(L,-t/2,h)],m)
        # skirting
        for a,b in zip(U,U[1:]):
            if z0==0 and not no((a+b)/2,.05):
                for s in(-1,1):box(a,b,*(sorted((s*t/2,s*(t/2+.012)))),0,.08,'trim',skip='d'+('b' if s<0 else 'f'))
def slab(x0,x1,y0,y1,m='lam',rot=False,ceil=True):
    uv=[(y0,x0),(y0,x1),(y1,x1),(y1,x0)] if rot else [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    face([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],m,uv)
    if ceil:face([(x0,y1,H),(x1,y1,H),(x1,y0,H),(x0,y0,H)],'ceil');face([(x0,y0,H+.2),(x1,y0,H+.2),(x1,y1,H+.2),(x0,y1,H+.2)],'ceil')
def lamp(x,y,p=1.,s=.5):
    LAMP.append((x,y,p,s));cyl(x,y,H-.012,H-.004,.06,'lamp',n=12);face([(x+.06*math.cos(-a*math.pi/6),y+.06*math.sin(-a*math.pi/6),H-.013) for a in(0,3,6,9)],'lamp')
def soft(x0,x1,y0,y1,z0,z1,m,r=.05):
    "box with rounded top edge"
    a=[(0,z0),(0,z1-r),(r*.3,z1-r*.3),(r,z1)]
    for (d,z),(e,y) in zip(a,a[1:]):
        P=[(x0+d,y0+d,z),(x1-d,y0+d,z),(x1-d,y1-d,z),(x0+d,y1-d,z)];Q=[(x0+e,y0+e,y),(x1-e,y0+e,y),(x1-e,y1-e,y),(x0+e,y1-e,y)]
        for i in range(4):j=(i+1)%4;face([P[i],P[j],Q[j],Q[i]],m)
    face(Q,m)
def pillow(cx,cy,z,w,d,h,m,rx=0,rz=0,uv1=False,ry=0):
    n=8;uv1=uv1 or m.startswith('img')
    with at(cx,cy,z,rz=rz,rx=rx,ry=ry):
        f=lambda u,v,s:((w/2)*(u*(1-.10*v*v)),(d/2)*(v*(1-.10*u*u)),s*h/2*max(0,(1-u**4)*(1-v**4))**.5)
        for s in(1,-1):
            for i in range(n):
                for j in range(n):
                    q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)];q=q if s>0 else q[::-1];c=[(math.sin((a/n*2-1)*math.pi/2),math.sin((b/n*2-1)*math.pi/2)) for a,b in q]
                    face([f(u,v,s) for u,v in c],m,[((u+1)/2,(v+1)/2) if uv1 else (u*w/2,v*d/2) for u,v in c])
def legs(x0,x1,y0,y1,h,t,m):
    for x in(x0,x1-t):
        for y in(y0,y1-t):box(x,x+t,y,y+t,0,h,m,skip='td')
def bed(w=1.4,l=1.9,head=None,pil=('sheet','sheet'),acc=(),trundle=True,fr='wood',z=.3,mt='sheet',towel=True):
    "head at y=0, feet at y=l"
    block(-w/2,w/2,0,l);legs(-w/2,w/2,0,l,z,.08,fr);box(-w/2,w/2,0,l,z-.06,z+.06,fr)
    if trundle:box(-w/2+.09,w/2-.09,.1,l-.02,.06,.13,fr);soft(-w/2+.1,w/2-.1,.1,l-.03,.13,.24,'sheet',.03)
    soft(-w/2+.02,w/2-.02,.02,l-.02,z+.06,z+.27,mt,.06)
    if head:box(-w/2,w/2,-.06,0,.2,z+.75,head)
    t=z+.27;k=len(pil)
    for i,p in enumerate(pil):pillow(-w/2+w*(i+.5)/k,.27,t+.075,min(.62,w/k-.05),.42,.19,p,rx=.16)
    for i,p in enumerate(acc):pillow(-w/2+w*(i+.5)/len(acc),.52,t+.17,.42,.40,.15,p,rx=.95)
    if towel:soft(-.2,.2,l-.62,l-.36,t,t+.05,'white2',.02)
def daybed(l=1.95,w=.95,pil=('teal','teal'),mt='sheet',fr='wood',arms=True,trundle=True,uv1=False):
    "long side along x, back at y=0"
    block(-l/2,l/2,0,w);legs(-l/2,l/2,0,w,.3,.08,fr);box(-l/2,l/2,0,w,.24,.36,fr);box(-l/2,l/2,0,.035,.62,.78,fr)
    for x in(-l/2,l/2-.07):box(x,x+.07,0,.07,.3,.8,fr,skip='d')
    if arms:
        for x in(-l/2,l/2-.05):
            box(x,x+.05,w-.07,w,.3,.6,fr,skip='d');beam((x+.025,.03,.76),(x+.025,w-.03,.6),.035,fr)
    if trundle:box(-l/2+.08,l/2-.08,.06,w+.02,.05,.13,fr);soft(-l/2+.1,l/2-.1,.08,w,.13,.23,'sheet',.03)
    soft(-l/2+.05,l/2-.05,.04,w-.03,.36,.56,mt,.06)
    for i,p in enumerate(pil):pillow((-l/2+.36) if i==0 else (l/2-.36 if i==1 else (i-2)*.45-.2),.2,.75,.46,.42,.16,p,rx=1.15,rz=.12*(1 if i%2 else -1),uv1=uv1)
def bunk(l=1.98,w=1.2,wt=.95,fr='wood',ladder=1):
    "long side along x, back at y=0; upper bed narrower"
    block(-l/2,l/2,0,w)
    for x in(-l/2,l/2-.08):
        for y,h in((0,1.95),(wt-.08,1.95)):box(x,x+.08,y,y+.08,0,h,fr,skip='d')
        box(x,x+.08,w-.08,w,0,.42,fr,skip='d');beam((x+.04,.04,1.85),(x+.04,wt-.04,1.85),.035,fr)
    box(-l/2,l/2,0,w,.28,.4,fr);soft(-l/2+.05,l/2-.05,.04,w-.03,.4,.6,'sheet',.06);box(-l/2,l/2,0,wt,1.36,1.5,fr);soft(-l/2+.05,l/2-.05,.04,wt-.04,1.5,1.66,'sheet',.05)
    s=-ladder;pillow(s*(l/2-.33),w*.42,.69,.42,.62,.18,'sheet',ry=.12*s);pillow(s*(l/2-.33),wt/2,1.74,.42,.6,.17,'sheet')
    x=(l/2-.1)*ladder
    for i in range(4):beam((x-.38*ladder,wt-.03,.62+i*.24),(x,wt-.03,.62+i*.24),.022,fr)
    beam((x-.4*ladder,wt-.03,.4),(x-.4*ladder,wt-.03,1.4),.03,fr)
def table(w,d,h,m='wood2',leg='plas',t=.05,r=0):
    if r:
        cyl(0,0,h-.04,h,r,m,n=22,cap=m)
        for a in(.6,2.2,3.7,5.3):beam((r*.7*math.cos(a),r*.7*math.sin(a),0),(-r*.5*math.cos(a),-r*.5*math.sin(a),h-.04),.022,leg)
        block(-r,r,-r,r,.12);return
    box(-w/2,w/2,-d/2,d/2,h-t,h,m);block(-w/2,w/2,-d/2,d/2,.18)
    for x in(-w/2+.05,w/2-.1):
        for y in(-d/2+.05,d/2-.1):box(x,x+.055,y,y+.055,0,h-t,leg,skip='td')
def chair(m='plas',fold=False,bl=True):
    "seat at origin, faces +y (back at -y)"
    if fold:
        for x in(-.2,.2):beam((x,-.24,.86),(x,.24,0),.014,m);beam((x*.9,.2,.45),(x*.9,-.24,0),.014,m)
        box(-.2,.2,-.18,.2,.43,.455,m);box(-.2,.2,-.235,-.21,.62,.86,m)
    else:
        for x in(-.21,.21):
            for y in(-.2,.2):beam((x*1.08,y*1.12,0),(x,y,.43),.022,m)
        box(-.23,.23,-.22,.24,.42,.45,m)
        for i in range(5):x=-.18+i*.09;beam((x,-.22,.45),(x*1.05,-.3,.84),.024,m)
        beam((-.23,-.3,.84),(.23,-.3,.84),.03,m)
        for x in(-.25,.25):beam((x,-.27,.66),(x,.2,.64),.024,m);beam((x,.2,.64),(x*.92,.2,.43),.02,m)
    if bl:block(-.2,.2,-.2,.2,.1)
def stool(m='plas'):box(-.17,.17,-.17,.17,.41,.45,m);legs(-.17,.17,-.17,.17,.41,.04,m);block(-.15,.15,-.15,.15,.08)
def fridge(m='steel2',h=1.72,w=.68,d=.68):
    block(0,w,0,d);box(0,w,0,d-.05,.03,h,'steeld');box(.005,w-.005,d-.045,d,.05,h*.66,m);box(.005,w-.005,d-.045,d,h*.67,h-.005,m)
    for a,b in((h*.38,h*.62),(h*.70,h*.86)):beam((.06,d+.03,a),(.06,d+.03,b),.012,'steel2')
def kitchen(w,m='cab',top='stone',d=.58,sink=.3,hob=.75,h=.88,back=None):
    block(0,w,0,d);box(0,w,0,d-.03,.08,h-.04,m);box(0,w,0,d-.08,0,.08,'plas');box(0,w,0,d,h-.04,h,top);n=max(2,round(w/.48))
    for i in range(n):
        a,b=w*i/n+.008,w*(i+1)/n-.008;box(a,b,d-.03,d-.012,.1,h-.24,m,skip='f');box(a,b,d-.03,d-.012,h-.22,h-.055,m,skip='f')
        for z in(h-.30,h-.13):beam((a+.1,d+.005,z),(b-.1,d+.005,z),.006,'steel2')
    if back:box(0,w,0,.012,h,h+.5,back)
    if sink is not None:
        x=w*sink;box(x-.24,x+.24,.12,.48,h,h+.006,'steel2');box(x-.2,x+.2,.16,.44,h+.004,h+.008,'steeld');beam((x,.1,h),(x,.1,h+.24),.012,'steel2');beam((x,.1,h+.24),(x,.27,h+.2),.011,'steel2')
    if hob is not None:
        x=w*hob;box(x-.28,x+.28,.08,.5,h,h+.012,'screen')
        for a in(-.14,.14):
            for b in(.19,.38):ring(x+a,b,h+.03,.045,.075,'plas',12);cyl(x+a,b,h+.01,h+.025,.035,'steeld',n=10,cap='steeld')
def uppers(w,z=1.5,h=.55,m='cab',d=.32,n=None):
    n=n or max(1,round(w/.5));box(0,w,0,d-.02,z,z+h,m)
    for i in range(n):box(w*i/n+.006,w*(i+1)/n-.006,d-.02,d,z+.006,z+h-.006,m,skip='f')
def hood(w=.6,z=1.5):box(0,w,0,.45,z,z+.05,'steel2');box(.05,w-.05,0,.25,z+.05,z+.14,'steel2')
def tv(w=.95,z=1.55,h=.56):box(-w/2,w/2,.05,.11,z,z+h,'plas');face([(w/2-.02,.112,z+.03),(-w/2+.02,.112,z+.03),(-w/2+.02,.112,z+h-.02),(w/2-.02,.112,z+h-.02)],'screen');box(-.1,.1,0,.05,z+.15,z+.4,'plas')
def ac(w=.82,z=2.2):box(-w/2,w/2,0,.2,z,z+.27,'cer');box(-w/2+.03,w/2-.03,.2,.203,z+.02,z+.06,'grey2',skip='f')
def fan(x,y,m='gold',r=.6,a0=.3):
    cyl(x,y,H-.3,H,.016,m,n=8);cyl(x,y,H-.4,H-.28,.09,m,n=14,cap=m);cyl(x,y,H-.42,H-.4,.05,m,r2=.09,n=14)
    for i in range(3):
        with at(x,y,H-.36,rz=a0+i*2.094):box(.09,.2,-.015,.015,-.005,.005,m);box(.18,r,-.065,.065,-.006,.006,'cabw',skip='')
def curtain(w,z0,z1,m='curt',n=None,am=.035):
    "hangs along x from 0 to w, y=0"
    n=n or max(8,int(w*34));P=[(w*i/n,am*math.sin(i*1.55)+.01*math.sin(i*.7)) for i in range(n+1)]
    for (a,b),(c,d) in zip(P,P[1:]):
        for e in(-.004,.004):
            q=[(a,b+e,z0),(c,d+e,z0),(c,d*.7+e,z1),(a,b*.7+e,z1)];face(q if e<0 else q[::-1],m)
def rod(w,z,m='plas'):beam((-.08,0,z),(w+.08,0,z),.013,m,6)
def slider(w,h,n=2,fr='trim',t=.045,op=None,z=0,rail=None):
    "glass wall in local plane x 0..w, z z..z+h, thickness around y=0; panes go in the transparent group; op=index left open"
    for a,b,c,d in((0,w,z,z+t),(0,w,z+h-t,z+h),(0,t,z+t,z+h-t),(w-t,w,z+t,z+h-t)):box(a,b,-.04,.04,c,d,fr)
    if rail:box(0,w,-.03,.03,z+rail,z+rail+t,fr);
    top=h if not rail else rail
    for i in range(n):
        a,b=w*i/n,w*(i+1)/n;y=.018*(-1)**i
        if op==i:k=i+1 if i+1<n else i-1;a,b=w*k/n+.05,w*(k+1)/n+.05*(1 if k>i else 0);y=.018*(-1)**i
        for q in((a,a+t,z,z+top),(b-t,b,z,z+top)):box(q[0],min(q[1],w),y-.014,y+.014,q[2],q[3],fr)
        with grp('pane'):face([(a,y,z+t),(b,y,z+t),(b,y,z+top),(a,y,z+top)],'pane')
def pdoor(w=.8,h=2.1,n=4,g='navy',a=0,fr='trim',y=0):
    "white framed door with blue panes, hinge at origin, opens by angle a"
    with at(0,y,0,rz=a):
        t=.09;box(0,t,-.02,.02,.01,h,fr);box(w-t,w,-.02,.02,.01,h,fr)
        for i in range(n+1):z=.01+(h-.01-t)*i/n;box(t,w-t,-.018,.018,z,z+t,fr)
        for s in(-1,1):
            q=[(t,s*.006,t),(w-t,s*.006,t),(w-t,s*.006,h-t),(t,s*.006,h-t)];face(q if s<0 else q[::-1],g)
        for s in(-1,1):cyl_y(w-.05,s*.03,1.,.028,'steel2')
def cyl_y(x,y,z,r,m):
    with at(x,y,z):
        for i in range(8):
            a,b=i*math.pi/4,(i+1)*math.pi/4;face([(0,(.03 if y>0 else -.03),0),(r*math.cos(a),0,r*math.sin(a)),(r*math.cos(b),0,r*math.sin(b))],m)
def door(w=.85,h=2.1,m='wood2',a=0,mirror=False):
    with at(rz=a):
        box(0,w,-.02,.02,.01,h,m);cyl_y(w-.07,.035,1.,.03,'steel2');cyl_y(w-.07,-.035,1.,.03,'steel2')
        for z in(.55,1.1,1.62):box(.02,w-.02,-.022,-.02,z,z+.008,'wood',skip='b')
        if mirror:box(w*.35,w*.65,.02,.03,.5,1.75,'mirror')
def casing(w,h,m='trim',t=.07,d=.15):
    "frame around a doorway, x 0..w centred on wall"
    box(-.0,t*.5,-d/2,d/2,0,h,m,skip='d');box(w-t*.5,w,-d/2,d/2,0,h,m,skip='d');box(t*.5,w-t*.5,-d/2,d/2,h-t*.5,h-.001,m)
    for s in(-1,1):
        y=s*(d/2+.005);a,b=sorted((y,y-s*.02));box(-t,0,a,b,0,h+t,m);box(w,w+t,a,b,0,h+t,m);box(0,w,a,b,h,h+t,m)
def picture(w,h,z,img,fr='plas',t=.03,edge=0):
    "on wall y=0, centred at x=0"
    box(-w/2-edge,w/2+edge,0,t,z-edge,z+h+edge,fr,skip='f')
    face([(w/2,t+.002,z),(-w/2,t+.002,z),(-w/2,t+.002,z+h),(w/2,t+.002,z+h)],img,[(0,0),(1,0),(1,1),(0,1)])
def niche(w,h,z,m='tan',d=.22,t=.025):
    for a in((-w/2,w/2,z,z+t),(-w/2,w/2,z+h-t,z+h),(-w/2,-w/2+t,z+t,z+h-t),(w/2-t,w/2,z+t,z+h-t)):box(a[0],a[1],0,d,a[2],a[3],m)
def shelves(w,z0,z1,n,d=.3,m='trim',t=.03,sides=True):
    for i in range(n):z=z0+(z1-z0)*i/(n-1);box(t*sides,w-t*sides,0,d-.003,z,z+t,m)
    if sides:box(0,t,0,d,z0,z1+t,m);box(w-t,w,0,d,z0,z1+t,m)
def toilet():
    block(-.2,.2,0,.68,.1);soft(-.2,.2,0,.2,.38,.78,'cer',.03);cyl(0,.36,0,.38,.13,'cer',r2=.19,n=18)
    with at(0,.42,0):
        P=[(.19*math.cos(a*math.pi/10),.25*math.sin(a*math.pi/10)) for a in range(20)]
        for i in range(20):(x,y),(X,Y)=P[i],P[(i+1)%20];face([(x,y,.36),(X,Y,.36),(X,Y,.42),(x,y,.42)],'cer');face([(0,0,.425),(x,y,.42),(X,Y,.42)],'cer')
def vanity(w=.6,m='tan',top='cer',d=.45,mir=True):
    block(-w/2,w/2,0,d,.12);box(-w/2,w/2,0,d-.02,.12,.78,m);soft(-w/2,w/2,0,d,.78,.88,top,.02);ring(0,d*.52,.882,0,.15,'grey2',18);beam((0,.07,.88),(0,.07,1.05),.014,'steel2');beam((0,.07,1.05),(0,.2,1.02),.012,'steel2')
    if mir:box(-w/2+.05,w/2-.05,0,.02,1.15,1.95,'mirror');
def shower(w,h=1.95,glass='frost'):
    "screen along x"
    for a,b in((0,.04),(w-.04,w),(w/2-.02,w/2+.02)):box(a,b,-.015,.015,0,h,'steel2')
    box(0,w,-.02,.02,h-.04,h,'steel2');box(0,w,-.03,.03,0,.05,'steel2')
    with grp('pane'):
        for _ in(0,1):face([(0,.004*_,.05),(w,.004*_,.05),(w,.004*_,h),(0,.004*_,h)],'pane')
def blind(w,z0,z1,m='tan'):
    n=int((z1-z0)/.05)
    for i in range(n):
        z=z0+(z1-z0)*i/n;face([(0,-.012,z),(w,-.012,z),(w,.018,z+.043),(0,.018,z+.043)],m)
    box(0,w,-.02,.03,z1-.02,z1+.04,m)
def outside(z=0,front=1,Y=4,X0=-14,X1=22,sea=False,field=False):
    "street, hedges, palms and neighbours seen from the windows; the front is towards +y"
    R.seed(int(Y*10)+int(-z*3))
    with grp('ground'):
        with at(0,0,z):
            for i in range(9):
                for j in range(9):
                    x,y=-26+i*7,-26+j*7;st=y+3>Y+3.5 and y+3<Y+12
                    if (x+7>-1 and x<9.) and (y+7>-6 and y<Y-1) and 0:continue
                    face([(x,y,-.05),(x+7,y,-.05),(x+7,y+7,-.05),(x,y+7,-.05)],'dirt' if st else 'lawn')
            for x,y,w,d,h in((-9,Y+15,9,8,6.2),(3,Y+17,10,8,6.4),(15,Y+15,9,8,5.8),(17,-4,8,9,3.4))[:3 if field else 4]:
                box(x,x+w,y,y+d,0,h,'white',skip='d');
                a,b,c,e,f=x-.4,x+w+.4,y-.4,y+d+.4,h+1.5;P,Q_=(x+w*.35,y+d/2,f),(x+w*.65,y+d/2,f);face([(a,c,h),(b,c,h),Q_,P],'terracotta');face([(b,e,h),(a,e,h),P,Q_],'terracotta');face([(a,e,h),(a,c,h),P],'terracotta');face([(b,c,h),(b,e,h),Q_],'terracotta')
                for k in range(3):
                    for q in(1.,4.):
                        if q<h-1:box(x+1+k*2.7,x+2.6+k*2.7,y-.04,y,q,q+1.4,'glassdark',skip='b');box(x-.04,x,y+1+k*2.2,y+2.3+k*2.2,q,q+1.4,'glassdark',skip='r')
    with at(0,0,z):
        for x,y,h in((-4,Y+7,4.2),(1.2,Y+12.6,5),(5.6,Y+13,4.5),(9.5,Y+7,4),(22 if field else 12.5,9 if field else 1,4.4),(-9,Y+12.5,4.6)):palm(x,y,0,h,L=2.1,k=12,n=16)
        for a,b in((-9,-1.5),(-.5,7),(8.5,16)):hedge(a,b,Y+13.4,Y+14.1,.9,500,.13)
        for x,y in((11,4.6),(12.5,-2.5),(10.4,-5)):leafblob(x,y,2.6,1.6,1.6,1.5,420,.17,'almond');beam((x,y,0),(x,y,2),.1,'hedgecore',6)
