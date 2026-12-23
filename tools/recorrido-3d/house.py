from geo import *
pi=math.pi
GL=dict(kind='glassdark');GB=dict(kind='glassblue')
Zf,Zp,Zt=6.4,7.35,6.77   # terrace floor, parapet top, tile band bottom
W,W2,W1,L=15.26,15.1,14.3,12.3
# ===== FRONT
yl=.44
wall((2.82,yl),(5.21,yl),0,Zt,'white',[(3.42-2.82,5.17-2.82,4.99,5.39,.12,dict(kind='glassdark',n=4)),],'grey')
frame(3.32,5.27,4.89,5.49,yl,.1,'grey');frame(4.1,4.99,1.28,2.22,yl,.12,'grey');frame(4.1,4.99,3.32,4.25,yl,.12,'grey')
box(3.32,4.0,yl-.05,yl,3.95,4.25,'grey',skip='b')
def bay(x0,x1,up,lo,side):
    # upper recess
    wall((x0,.95),(x1,.95),3.42,5.96,'white',[(up[0]-x0,up[1]-x0,3.44,5.55,.05,None)])
    a,b=up;w=b-a
    with at(a,1.0,3.44):
        face([(0,0,0),(w,0,0),(w,0,2.11),(0,0,2.11)],'glassblue')
        for u in(0,w*.62,w*.76,w-.05):box(u,u+.05,-.05,0,0,2.11,'frame',skip='b')
        for z in(0,1.72,2.06):box(0,w,-.042,0,z,z+.05,'frame',skip='b')
    for x,s in((x0,1),(x1,-1)):
        p,q=((x,0),(x,.95)) if s<0 else ((x,.95),(x,0))
        wall(q if s<0 else p,p if s<0 else q,0,5.96,'white') if 0 else face([(x,0,.42),(x,.95,.42),(x,.95,5.96),(x,0,5.96)][::(1 if s<0 else -1)][::-1],'white')
    box(x0,x1,0,.95,5.9,5.96,'white',skip='tfblr')
    # lower recess
    c,d=lo
    wall((x0,.95),(x1,.95),.42,2.94,'white',[(c-x0,d-x0,.46,2.5,.04,dict(kind='curtain',n=2))])
bay(5.27,7.6,(5.55,7.5),(5.4,7.42),0);bay(9.6,12.05,(10.0,11.75),(9.85,11.62),0)
# centre: door below, white wall above with slit window
wall((7.6,0),(9.6,0),2.94,Zt,'white',[(1.52,1.68,3.55,5.42,.08,dict(kind='glassdark',n=1,rows=5,t=.03))])
box(7.6,9.6,0,.95,2.9,2.94,'white',skip='tfblr')
wall((7.6,.95),(9.6,.95),.42,2.94,'white',[(.35,1.68,.44,2.62,.05,None)])
with at(7.95,1.0,.44):
    w,h=1.33,2.18;face([(0,0,0),(w,0,0),(w,0,h),(0,0,h)],'glassdark')
    for a,b in((0,.06),(.5,.62),(.86,.94),(1.27,1.33)):box(a,b,-.05,0,0,h,'frame',skip='b')
    for z in(0,.5,1.02,1.54,2.08):box(0,w,-.042,0,z,z+.1,'frame',skip='b')
for x in(7.5,9.3):   # pillars, both floors
    box(x,x+.36,-.02,.36,.0,2.94,'concrete',skip='d');box(x,x+.36,-.02,.36,3.42,5.96,'concrete',skip='td')
# right part
wall((12.05,0),(W2,0),2.85,Zt,'white',[(.59,1.31,3.48,5.42,.1,dict(kind='glassblue',n=1,rows=4,t=.06))])
box(12.05,W2,0,.15,2.84,2.85,'white',skip='tfblr')
wall((12.05,.15),(W1,.15),0,2.85,'white')
face([(12.05,.95,0),(12.05,.15,0),(12.05,.15,2.85),(12.05,.95,2.85)][::-1],'white')
box(14.5,14.86,-.12,0,2.44,7.42,'concrete',skip='b')
face([(W1,0,2.85),(W2,0,2.85),(W2,L,2.85),(W1,L,2.85)][::-1],'white')
face([(5.21,0,0),(5.27,0,0),(5.27,0,5.96),(5.21,0,5.96)],'white');wall((5.21,0),(7.6,0),5.96,Zt,'white');wall((9.6,0),(12.05,0),5.96,Zt,'white')
face([(5.21,yl,0),(5.21,0,0),(5.21,0,Zt),(5.21,yl,Zt)][::-1],'white')
# awnings + balcony slabs
for a,b in((5.29,8.37),(9.43,12.2)):box(a,b,-.42,0,5.94,6.72,'greyblock',skip='b',top='cap')
for a,b in((5.26,7.72),(9.37,12.17)):
    box(a,b,-.36,.95,2.94,3.42,'greyblock',skip='b',top='sidewalk')
    n=4
    for i in range(n):
        x=a+.08+(b-a-.16)*i/(n-1);beam((x,-.3,3.42),(x,-.3,4.3),.024,'steel',6)
    beam((a+.03,-.3,4.32),(b-.03,-.3,4.32),.03,'steel',6)
    for x in(a+.05,b-.05):beam((x,-.3,4.32),(x,.4,4.32),.03,'steel',6)
    for z in(3.65,3.87,4.09):beam((a+.08,-.3,z),(b-.08,-.3,z),.009,'steel',4)
    with grp('pane'):face([(a+.1,-.28,3.5),(b-.1,-.28,3.5),(b-.1,-.28,4.22),(a+.1,-.28,4.22)],'pane')
# parapet: tile band + cap (path along front and curve)
cx,cy,rr=2.95,4.3,1.62   # jacuzzi centre
arc=[(cx+rr*math.cos(t),cy+rr*math.sin(t)) for t in [math.radians(d) for d in range(262,175,-8)]]
path=[(W,0),(5.21,0),(5.21,yl),(2.82,yl),(2.82,2.62)]+arc[1:]+[(1.05,5.6),(.86,6.6),(.6,L)]
def ribbon(P,z0,z1,m,rev=False):
    u=0
    for p,q in zip(P,P[1:]):
        l=math.dist(p,q);f=[(q[0],q[1],z0),(p[0],p[1],z0),(p[0],p[1],z1),(q[0],q[1],z1)];uv=[(u+l,z0),(u,z0),(u,z1),(u+l,z1)]
        face(f[::-1] if rev else f,m,uv[::-1] if rev else uv);u+=l
def offset(P,d):
    o=[]
    for i,p in enumerate(P):
        a=Vector(P[max(0,i-1)]);b=Vector(P[i]);c=Vector(P[min(len(P)-1,i+1)])
        n=[]
        for s,t in((a,b),(b,c)):
            if (t-s).length>1e-6:v=(t-s).normalized();n.append(Vector((v.y,-v.x)))
        m=n[0] if len(n)==1 else (n[0]+n[1]);m=m if len(n)==1 else m/(1+n[0].dot(n[1]));o.append((b.x-d*m.x,b.y-d*m.y))
    return o
inner=offset(path,-.14) if 0 else offset(path,.14)
if (Vector(inner[1])-Vector((9,6))).length>(Vector(path[1])-Vector((9,6))).length:inner=offset(path,-.14)
out=offset(path,-.03) if inner==offset(path,.14) else offset(path,.03)
inc=offset(path,.17) if inner==offset(path,.14) else offset(path,-.17)
ribbon(path[:-2],Zt,Zp-.05,'darktile');ribbon(path[-3:],Zt,Zp-.05,'white');ribbon(inner,Zf,Zp-.05,'white',True)
for i in range(len(path)-1):
    a,b,c,d=out[i],out[i+1],inc[i+1],inc[i];face([(*b,Zp),(*a,Zp),(*d,Zp),(*c,Zp)][::-1][::-1],'cap')
ribbon(out,Zp-.06,Zp,'cap');ribbon(inc,Zp-.06,Zp,'cap',True)
for x in(7.5,9.32):box(x,x+.4,-.06,.16,6.5,7.56,'concrete')
# left & curved body below the band
body=[(2.82,yl),(2.82,2.62)]+arc[1:]+[(1.05,5.6),(.86,6.6),(.6,L)]
wall(body[1],body[0],0,Zt,'white',[(.3,.62,3.9,5.3,.1,dict(kind='glassdark',n=1))])
ribbon(body[1:-3],0,Zt,'white')
for p,q in zip(arc[1:4],arc[2:5]):
    v=Vector((q[0]-p[0],q[1]-p[1]));ang=math.atan2(-v.y,-v.x)
    with at(q[0],q[1],4.75,ang):
        with at(0,-.012,0):window(v.length,.42,n=1,t=.04)
wall(body[-3],body[-4],0,Zt,'white');wall(body[-2],body[-3],0,Zt,'white',[(.2,.8,3.6,5.3,.1,dict(kind='glassdark',n=1))],None)
wall(body[-1],body[-2],0,Zt,'white',[(.8,2.4,3.45,5.4,.1,dict(kind='glassblue',n=2)),(3.4,4.3,4.2,5.3,.1,GL),(1.2,2.1,1.0,2.1,.1,GL),(3.6,4.5,1.0,2.1,.1,GL)])
# ===== RIGHT SIDE
y0=0
hs=[(1.2,2.07,4.18,5.29,.1,GL),(4.06,4.76,4.96,5.31,.1,dict(kind='glassblue',n=2,t=.035)),(4.9,6.06,4.19,5.31,.1,GL),(7.43,8.1,5.0,5.32,.1,dict(kind='glassdark',n=2,t=.035)),(10.47,11.32,4.17,5.32,.1,GL)]
wall((W2,0),(W2,L),2.85,5.96,'white',hs)
for a,b in((5.29,5.96),(2.85,4.18)):face([(W2+.006,1.2,a),(W2+.006,2.11,a),(W2+.006,2.11,b),(W2+.006,1.2,b)],'greyblock')
wall((W1,.15),(W1,L),0,2.85,'white',[(1.05,1.95,.95,2.05,.1,GL),(3.4,4.3,.95,2.05,.1,GL),(7.5,8.35,.95,2.05,.1,GL),(9.25,9.9,1.72,2.08,.1,dict(kind='glassdark',n=2,t=.035)),(10.15,11.5,.98,2.08,.1,GL)])
box(W1,W2,L-.6,L,0,2.85,'white',skip='tdl')
wall((W,0),(W,L),5.96,Zp-.05,'white');box(W2,W,0,L,5.95,5.96,'white',skip='tfblr')
face([(W2,0,5.96),(W,0,5.96),(W,0,Zt),(W2,0,Zt)],'white')
box(W-.17,W+.03,-.03,7.16,Zp-.05,Zp,'cap')
face([(W-.14,7.16,Zf),(W-.14,.1,Zf),(W-.14,.1,Zp-.05),(W-.14,7.16,Zp-.05)],'green mural',[(7.2,0),(0,0),(0,.9),(7.2,.9)])
# ===== BACK
wall((W2,L),(.6,L),2.85,5.96,'white',[(1.2,3.0,4.35,5.25,.1,dict(kind='glassdark',n=3)),(3.7,4.3,4.6,5.2,.1,GL),(8.6,9.7,4.2,5.3,.1,GL),(10.5,11.0,4.8,5.2,.1,GL),(11.7,12.5,4.2,5.3,.1,GL)])
wall((W1,L),(.6,L),0,2.85,'white',[(.8,3.2,.6,2.2,.1,dict(kind='glassdark',n=3)),(8,9.2,1,2.1,.1,GL),(10.8,12,1,2.1,.1,GL)])
wall((W,L),(.6,L),5.96,Zp,'white')
box(7.0,8.7,L,L+.35,0,9.85,'white',skip='f')
for j in range(7):
    for i in range(6):
        z=3.6+j*.2 if j<4 else 5.4+(j-4)*.2
        box(8.55-i*.24-.19,8.55-i*.24,L+.35,L+.352,z,z+.11,'glassdark',skip='f')
box(.6,W-.1,L-.14,L+.02,Zp-.0,Zp+.05,'cap')
face([(.7,L-.14,Zf),(W,L-.14,Zf),(W,L-.14,Zp),(.7,L-.14,Zp)],'white')
# ===== TERRACE FLOOR
poly=[(p[0],p[1],Zf) for p in inner[::-1]]
fl=[(5.3,.1,Zf),(W-.14,.1,Zf),(W-.14,L-.14,Zf),(5.3,L-.14,Zf)];face(fl,'slate')
face([(2.95,.55,Zf),(5.3,.55,Zf),(5.3,L-.14,Zf),(2.95,L-.14,Zf)],'slate')
face([(1.42,4.4,Zf),(2.95,4.4,Zf),(2.95,L-.14,Zf),(.72,L-.14,Zf),(.98,6.6,Zf)],'slate')
px0,px1,py0,py1=5.57,13.4,2.13,6.26
face([(px0-.1,py0-.1,Zf+.02),(px1+.1,py0-.1,Zf+.02),(px1+.1,py1+.1,Zf+.02),(px0-.1,py1+.1,Zf+.02)],'plank')
# ===== PERGOLA
zc,zb,zg=9.02,8.66,9.27
for x in(px0,9.26,px1-.44):
    for y in(py0,py1-.44):box(x,x+.44,y,y+.44,Zf,zc,'travertine',skip='td')
B='white'
box(px0+.02,px1-.02,py0+.02,py0+.26,zb,zg,B);box(px0+.02,px1-.02,py1-.26,py1-.02,zb,zg,B)
box(px0+.02,px0+.26,py0+.26,py1-.26,zb,zg,B,skip='fb');box(px1-.26,px1-.02,py0+.26,py1-.26,zb,zg,B,skip='fb')
for q in((px0-.04,px1+.04,py0-.04,py0+.1),(px0-.04,px1+.04,py1-.1,py1+.04)):box(*q,zg,zg+.035,'capdark')
for q in((px0-.04,px0+.1,py0+.1,py1-.1),(px1-.1,px1+.04,py0+.1,py1-.1)):box(*q,zg,zg+.035,'capdark',skip='fb')
box(px0+.2,px1-.2,py0+.2,py1-.2,9.08,9.12,'panel',skip='fblr')
for i in range(1,7):x=px0+(px1-px0)*i/7;box(x-.035,x+.035,py0+.26,py1-.26,8.98,9.08,'metal',skip='tfb')
for i in range(1,3):y=py0+(py1-py0)*i/3;box(px0+.26,px1-.26,y-.05,y+.05,8.93,9.05,'metal',skip='tlr')
# ===== PENTHOUSE
zr=9.85;xl=5.3;yc=8.0
wall((xl,L),(xl,yc),Zf,zr,'white',[(1.2,2.0,Zf+.04,8.45,.06,dict(kind='glassblue',n=1,rows=4,t=.07))])
wall((xl,yc),(12.4,yc),Zf,zr,'white',[(1.15,1.75,Zf+.04,8.42,.06,dict(kind='glassblue',n=1,rows=4,t=.07)),(2.55,3.3,Zf+.02,8.55,1.2,dict(kind='shade',n=1)),(6.0,6.7,Zf+.04,8.5,.06,dict(kind='glassblue',n=1,rows=5,t=.07))])
wall((12.4,yc),(12.4,7.16),Zf,zr,'white')
wall((12.4,7.16),(W,7.16),Zf,zr+.08,'white',[(.95,2.33,7.0,8.55,.1,dict(kind='glassblue',n=2))])
wall((W,7.16),(W,10.1),Zp-.05,zr+.08,'white')
wall((W,L),(W,10.1),0,.01,'white')
wall((W,10.1),(xl,10.1),Zf,zr,'white')
face([(xl,yc,zr),(12.4,yc,zr),(12.4,10.1,zr),(xl,10.1,zr)],'cap');face([(12.4,7.16,zr+.08),(W,7.16,zr+.08),(W,10.1,zr+.08),(12.4,10.1,zr+.08)],'cap')
box(xl-.03,12.42,yc-.03,yc+.1,zr,zr+.04,'capdark');box(12.37,W+.03,7.13,7.26,zr+.08,zr+.12,'capdark');box(W-.1,W+.03,7.26,10.13,zr+.08,zr+.12,'capdark');box(xl-.03,xl+.1,yc+.1,10.1,zr,zr+.04,'capdark')
# canopy over the doors, yellow L, louvre, mural
box(10.9,12.4,7.0,yc,8.85,9.0,'white',skip='b')
box(7.28,7.55,yc-.1,yc,Zf,9.72,'yellow',skip='b');box(7.55,9.68,yc-.1,yc,9.4,9.72,'yellow',skip='bl')
with at(8.62,yc-.05,Zf+.05):
    box(0,.7,-.02,.02,0,2.25,'frame')
    for i in range(22):
        with at(0,-.03,.06+i*.1,rx=.6):box(.05,.65,-.03,.03,-.006,.006,'frame')
face([(9.36,yc-.012,Zf+.02),(10.85,yc-.012,Zf+.02),(10.85,yc-.012,8.75),(9.36,yc-.012,8.75)],'mural',[(0,0),(1,0),(1,1),(0,1)])
# lattice room at the back
box(W-.14,W,L-.2,L,Zp-.05,8.84,'white');box(W-.14,W,10.1,L-.2,8.58,8.84,'white',skip='fb');box(12.6,W-.14,L-.14,L,8.58,8.84,'white')
box(12.5,12.7,L-.2,L,Zp-.05,8.84,'white')
for s in(1,-1):
    for i in range(-3,6):
        y0=10.1+i*.35;a=(y0,7.35);b=(y0+1.23,8.58)
        lo=max(0,(10.1-a[0])/1.23);hi=min(1,(L-.2-a[0])/1.23)
        if hi>lo:
            p=lambda t:(W-.07,a[0]+1.23*t,a[1]+1.23*t if s>0 else 8.58-1.23*t);beam(p(lo),p(hi),.018,'frame',4)
# tanks
for x,y,r in((7.6,9.2,.62),(8.95,9.5,.55)):
    cyl(x,y,zr,zr+.75,r*1.02,'black',r,n=20);cyl(x,y,zr+.75,zr+.95,r,'black',r*.35,n=20,cap='black')
# ===== JACUZZI
box
cyl(cx,cy,Zf,Zf+.32,2.0,'strip',n=36,a0=-1.45,a1=2.1);ring(cx,cy,Zf+.32,1.5,2.03,'sand',36,-1.45,2.1)
cyl(cx,cy,Zf+.3,Zf+.72,1.52,'strip',n=36);ring(cx,cy,Zf+.72,1.16,1.55,'sand',36)
cyl(cx,cy,Zf+.05,Zf+.72,1.16,'pooltile',n=36,inner=True);ring(cx,cy,Zf+.05,0,1.16,'pooltile',36)
with grp('water'):ring(cx,cy,Zf+.62,0,1.16,'water',36)
a0,a1=math.radians(150),math.radians(262)
cyl(cx,cy,Zf+.7,8.0,1.36,'strip',n=20,inner=True,a0=a0,a1=a1);cyl(cx,cy,Zp-.6,8.0,rr+.01,'darktile',n=20,a0=a0,a1=a1);ring(cx,cy,8.0,1.31,rr+.05,'cap',20,a0,a1)
for a in(a0,a1):
    c,s=math.cos(a),math.sin(a);f=[(cx+1.36*c,cy+1.36*s,Zf+.7),(cx+rr*c,cy+rr*s,Zf+.7),(cx+rr*c,cy+rr*s,8.0),(cx+1.36*c,cy+1.36*s,8.0)];face(f if a==a1 else f[::-1],'darktile')
for d in(195,215):
    t=math.radians(d)
    with at(cx+1.27*math.cos(t),cy+1.27*math.sin(t),7.86,rz=t):box(-.14,.1,-.13,.13,0,.05,'cap')
# ===== TERRACE FURNITURE
def table(x,y,rz,l=2.0,w=.8,h=.76,m='honey'):
    with at(x,y,Zf+.02,rz):
        box(-l/2,l/2,-w/2,w/2,h-.07,h,m)
        for a in(-1,1):
            for b in(-1,1):cbox(a*(l/2-.07),b*(w/2-.07),0,.1,.1,h-.07,m,skip='td')
        for b in(-1,1):
            box(-l/2+.1,l/2-.1,b*(w/2+.28)-.15,b*(w/2+.28)+.15,.39,.45,m)
            for a in(-1,1):cbox(a*(l/2-.25),b*(w/2+.28),0,.08,.26,.39,m,skip='td')
table(7.75,4.75,0,2.3);table(10.6,4.75,0,2.3)
def sofa(x,y,rz,l=.95):
    with at(x,y,Zf+.02,rz):
        box(-l/2,l/2,-.4,.4,0,.3,'rattan');box(-l/2,l/2,.25,.4,.3,.75,'rattan');box(-l/2,-l/2+.13,-.4,.25,.3,.55,'rattan');box(l/2-.13,l/2,-.4,.25,.3,.55,'rattan')
        box(-l/2+.14,l/2-.14,-.38,.24,.3,.42,'cushion')
        with at(0,.2,.42,rx=-.2):box(-l/2+.16,l/2-.16,-.1,.03,0,.36,'cushion')
sofa(6.3,3.15,pi/2);sofa(7.6,2.7,pi,1.0);cbox(7.55,3.55,Zf+.02,.62,.38,.32,'rattan',top='bluetop')
def foldtable(x,y,rz,m='blue',s=.7):
    with at(x,y,Zf+.02,rz):
        for i in range(6):box(-s/2+i*s/6+.006,-s/2+(i+1)*s/6-.006,-s/2,s/2,.7,.73,m)
        for b in(-1,1):beam((-s/2+.05,b*.28,0),(s/2-.05,b*.28,.7),.018,m);beam((s/2-.05,b*.28,0),(-s/2+.05,b*.28,.7),.018,m)
def foldchair(x,y,rz,m):
    with at(x,y,Zf+.02,rz):
        for i in range(5):box(-.21,.21,-.2+i*.08,-.13+i*.08,.42,.44,m)
        for i in range(5):
            with at(0,.2,.5+i*.075,rx=-.25):box(-.21,.21,-.01+i*.01,.01+i*.01,0,.055,m)
        for b in(-.2,.2):beam((b,-.2,0),(b,.3,.88),.014,m);beam((b,.25,0),(b,-.18,.44),.014,m)
foldtable(14.3,1.5,.2);foldchair(14.3,.75,pi,'greenp');foldchair(13.75,1.95,pi/2+.3,'orange')
foldtable(12.0,1.2,0);foldchair(11.35,1.2,pi/2,'orange');foldchair(12.65,1.2,-pi/2,'greenp')
foldtable(11.6,7.3,0,s=.6)
def lounger(x,y,rz,m='redwood',back=.7):
    with at(x,y,Zf,rz):
        for b in(-.3,.3):box(b-.03,b+.03,-.95,.95,.27,.34,m)
        for i in range(13):box(-.3,.3,-.93+i*.095,-.93+i*.095+.075,.34,.36,m)
        with at(0,.31,.35,rx=back):
            for i in range(7):box(-.3,.3,i*.095,i*.095+.075,0,.02,m)
        for a in(-.85,.85):
            for b in(-.3,.3):cbox(b,a,0,.06,.06,.27,m,skip='td')
lounger(2.6,7.75,-pi/2+.1);lounger(2.55,8.65,-pi/2);lounger(14.2,4.1,0,'blue',.45);lounger(14.2,6.1-.2,pi,'blue',.45) if 0 else None
def bluebench(x,y,rz):
    with at(x,y,Zf,rz):
        box(-.75,.75,-.22,.22,.4,.46,'blue')
        for a in(-.6,.6):
            with at(a,0,0,ry=.18*(-1 if a>0 else 1)):cbox(0,0,0,.05,.4,.4,'plastic',skip='td')
bluebench(4.75,2.6,pi/2);bluebench(6.4,7.55,0);bluebench(13.85,3.0,pi/2)
def hammock(p,q,sag,m,w=.55):
    p,q=Vector(p),Vector(q);n=14;d=(q-p);s=Vector((-d.y,d.x,0)).normalized();k=7;g=[]
    for i in range(n+1):
        t=i/n;c=p+d*t;c.z-=sag*4*t*(1-t);ww=w*max(.03,math.sin(pi*min(1,max(0,(t-.12)/.76))))**.6 if .12<t<.88 else .015
        g.append([c+s*ww*(2*j/k-1)+Vector((0,0,.32*ww*(2*j/k-1)**2)) for j in range(k+1)])
    for i in range(n):
        for j in range(k):
            f=[g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]];uv=[(j/k,i/n),(j/k,(i+1)/n),((j+1)/k,(i+1)/n),((j+1)/k,i/n)];face(f,m,uv);face(f[::-1],m,uv[::-1])
hammock((px1-.4,py1-.5,7.95),(9.75,py1-.35,7.95),1.05,'hamteal');hammock((px1-.2,py0+.45,7.95),(px1-.2,py1-.45,7.95),1.0,'hamwhite');hammock((9.7,py0+.2,7.95),(px1-.45,py0+.2,7.95),1.0,'hamdark')
def pot(x,y,h=.42,r=.2,plant=.95,z=None,m='plastic',a=True):
    z=Zf if z is None else z;cyl(x,y,z,z+h,r*.72,m,r,n=12);ring(x,y,z+h-.04,0,r,'soil',12)
    if a:areca(x,y,z+h-.05,plant*.72,11)
for x in(3.5,4.4,6.1,7.0,8.3,8.95,10.4,11.3):pot(x,1.12 if x<5.2 else .72)
for y in(.8,2.4,6.5):pot(14.55,y,plant=1.0)
pot(12.95,6.85,plant=1.0);
# cabinet beside jacuzzi with the potted palm
box(1.05,1.75,6.15,7.0,Zf,Zf+.85,'white',top='sand')
cyl(1.4,6.6,Zf+.85,Zf+1.25,.2,'plastic',.28,n=14);palm(1.4,6.6,Zf+1.2,.8,1.1,13,w=.75,n=16)
# bbq corner
with at(0,0,Zf):
    box(.95,5.25,11.55,12.12,0,.85,'brick',top='counter');box(.75,1.35,9.6,11.55,0,.85,'brick',top='counter',skip='b')
    box(1.5,2.6,11.6,12.05,.86,.9,'steel');cbox(3.4,10.6,.8,1.5,.75,.05,'marble')
    for a in(2.75,4.05):
        for b in(10.3,10.9):cbox(a,b,0,.05,.05,.8,'steel',skip='td')
    for a in(1.9,2.45):
        for b in(9.6,10.3):cbox(a,b,0,.04,.04,.8,'black',skip='td')
    box(1.85,2.5,9.55,10.35,.72,.76,'black')
    for i in range(16):box(1.86+i*.041,1.88+i*.041,9.56,10.34,.8,.815,'steel')
    for i in range(12):box(1.55+i*.085,1.58+i*.085,11.62,12.03,.9,.92,'black')
    box(3.9,4.7,11.62,12.05,.852,.87,'steel');box(4.0,4.6,11.7,11.98,.87,.873,'black',skip='d');beam((4.3,12.02,.85),(4.3,12.02,1.12),.012,'steel',6);beam((4.3,12.02,1.12),(4.3,11.86,1.1),.012,'steel',6)
    box(.8,1.3,10.0,10.6,.85,1.15,'brick',top='counter');cyl(1.05,11.0,.85,1.05,.14,'steel',n=14,cap='black')
    for x,y in((.78,9.3),(.68,12.12),(5.2,12.12),(3.0,12.12)):beam((x,y,.0),(x,y,2.45),.05,'frame')
    box(.55,5.3,9.1,12.35,2.45,2.52,'panel')
    for i in range(11):
        with at(0,12.2,1.1+i*.12,rx=.6):box(.7,5.2,-.04,.04,-.006,.006,'frame')
        with at(.7,0,1.1+i*.12,ry=.6):box(-.04,.04,9.3,12.1,-.006,.006,'frame')
# ===== PORCH & GROUND LEVEL
box(5.05,7.7,-.75,.95,0,.42,'porch',skip='bd');box(9.25,12.05,-.75,.95,0,.42,'porch',skip='bd');box(7.7,9.25,-.05,.95,0,.42,'porch',skip='bdlr')
box(7.7,9.25,-.4,-.05,0,.28,'porch',skip='bdlr');box(7.7,9.25,-.75,-.4,0,.14,'porch',skip='bdlr')
def chair(x,y,rz,z=.42,m='black'):
    with at(x,y,z,rz):
        box(-.23,.23,-.22,.22,.4,.43,m)
        with at(0,.21,.43,rx=-.18):box(-.22,.22,-.015,.015,0,.42,m)
        for a in(-.21,.21):
            box(a-.025,a+.025,-.22,.24,.62,.65,m)
            for b in(-.2,.2):beam((a*1.1,b*1.1,0),(a,b,.62 if b<0 else .8),.018,m)
chair(6.0,-.2,.2);chair(6.8,-.25,-.2);chair(10.3,-.2,.15);chair(11.2,-.2,-.25)
box(3.0,5.0,-.35,.44,0,.3,'white',top='soil',skip='bd');box(12.1,14.9,-.75,.1,0,.32,'white',top='soil',skip='bd')
hedge(3.05,4.95,-.3,.35,.85,700,.07,flowers='redfl',ff=.08,z0=.3);hedge(12.2,14.8,-.7,.05,1.0,1000,.07,flowers='redfl',ff=.09,z0=.3)
