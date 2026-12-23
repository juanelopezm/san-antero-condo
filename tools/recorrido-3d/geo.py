# geometry kit: everything accumulates in G[group] = list of (verts[3-4], mat, uvs[m], glass)
import math,random
from mathutils import Matrix,Vector
R=random.Random(7)
G={'arch':[],'leaf':[],'ground':[],'far':[],'pane':[],'water':[]}
M=[Matrix.Identity(4)];cur=['arch']
class at:
    def __init__(s,x=0,y=0,z=0,rz=0,rx=0,ry=0,s_=1):
        s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(ry,4,'Y')@Matrix.Scale(s_,4)
    def __enter__(s):M.append(M[-1]@s.m)
    def __exit__(s,*a):M.pop()
class grp:
    def __init__(s,g):s.g=g
    def __enter__(s):s.o=cur[0];cur[0]=s.g
    def __exit__(s,*a):cur[0]=s.o
def face(vs,mat,uv=None):
    vs=[Vector(v) for v in vs]
    if uv is None:
        n=(vs[1]-vs[0]).cross(vs[2]-vs[0]);a=[abs(c) for c in n]
        if a[2]>=max(a[:2]):uv=[(v.x,v.y) for v in vs]
        elif a[1]>=a[0]:uv=[(v.x,v.z) for v in vs]
        else:uv=[(v.y,v.z) for v in vs]
    G[cur[0]].append(([M[-1]@v for v in vs],mat,uv))
def box(x0,x1,y0,y1,z0,z1,m,skip='',top=None):
    a=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    F={'f':(0,1,5,4),'r':(1,2,6,5),'b':(2,3,7,6),'l':(3,0,4,7),'t':(4,5,6,7),'d':(3,2,1,0)}
    for k,i in F.items():
        if k not in skip:face([a[j] for j in i],top if k=='t' and top else m)
def cbox(cx,cy,z0,w,d,h,m,**k):box(cx-w/2,cx+w/2,cy-d/2,cy+d/2,z0,z0+h,m,**k)
def beam(p,q,r,m,n=4):
    p,q=Vector(p),Vector(q);d=(q-p).normalized();u=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))).normalized();w=d.cross(u)
    ring=lambda c:[c+r*(math.cos(2*math.pi*(i+.5)/n)*u+math.sin(2*math.pi*(i+.5)/n)*w) for i in range(n)]
    A,B=ring(p),ring(q);L=(q-p).length
    for i in range(n):
        j=(i+1)%n;face([A[i],B[i],B[j],A[j]][::-1],m,[(0,i*r),(L,i*r),(L,i*r+r),(0,i*r+r)][::-1])
def cyl(x,y,z0,z1,r,m,r2=None,n=16,cap=None,inner=False,a0=0,a1=2*math.pi):
    r2=r if r2 is None else r2;P=[(math.cos(a0+(a1-a0)*i/n),math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    for i in range(n):
        c,s=P[i];C,S=P[i+1];u=(a1-a0)*r*i/n;U=(a1-a0)*r*(i+1)/n
        f=[(x+r*c,y+r*s,z0),(x+r*C,y+r*S,z0),(x+r2*C,y+r2*S,z1),(x+r2*c,y+r2*s,z1)];uv=[(u,z0),(U,z0),(U,z1),(u,z1)]
        face(f[::-1] if inner else f,m,uv[::-1] if inner else uv)
        if cap:face([(x,y,z1),(x+r2*c,y+r2*s,z1),(x+r2*C,y+r2*S,z1)],cap)
def ring(x,y,z,ri,ro,m,n=28,a0=0,a1=2*math.pi):
    for i in range(n):
        a=a0+(a1-a0)*i/n;b=a0+(a1-a0)*(i+1)/n
        face([(x+ri*math.cos(a),y+ri*math.sin(a),z),(x+ro*math.cos(a),y+ro*math.sin(a),z),(x+ro*math.cos(b),y+ro*math.sin(b),z),(x+ri*math.cos(b),y+ri*math.sin(b),z)],m)
def window(w,h,kind='glassdark',n=2,fr='frame',t=.05,rows=1):
    "in local plane: x right, z up, y=0 is the pane, frame sticks out to -y"
    face([(0,0,0),(w,0,0),(w,0,h),(0,0,h)],kind,[(0,0),(w,0),(w,h),(0,h)])
    f=lambda a,b,c,d:box(a,b,-.05,0,c,d,fr,skip='b')
    f(0,w,0,t);f(0,w,h-t,h);f(0,t,t,h-t);f(w-t,w,t,h-t)
    for i in range(1,n):f(w*i/n-t/2,w*i/n+t/2,t,h-t)
    for i in range(1,rows):f(t,w-t,h*i/rows-t/2,h*i/rows+t/2)
def wall(p,q,z0,z1,m,holes=(),mm=None):
    "vertical wall seen from its right-hand outside when walking p->q ... outside is to the right; holes:(u0,u1,z0,z1,depth,kwargs|None)"
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy)
    with at(p[0],p[1],0,math.atan2(dy,dx)):
        U=sorted({0,L,*[h[0] for h in holes],*[h[1] for h in holes]});Z=sorted({z0,z1,*[h[2] for h in holes],*[h[3] for h in holes]})
        for i in range(len(U)-1):
            run=None
            for j in range(len(Z)-1):
                uc,zc=(U[i]+U[i+1])/2,(Z[j]+Z[j+1])/2;hole=any(h[0]<uc<h[1] and h[2]<zc<h[3] for h in holes)
                if not hole:
                    if run is None:run=Z[j]
                    if j==len(Z)-2:face([(U[i],0,run),(U[i+1],0,run),(U[i+1],0,z1),(U[i],0,z1)],m)
                elif run is not None:
                    face([(U[i],0,run),(U[i+1],0,run),(U[i+1],0,Z[j]),(U[i],0,Z[j])],m);run=None
        for a,b,c,e,d,k in holes:
            r=mm or m
            face([(a,0,c),(b,0,c),(b,d,c),(a,d,c)],r);face([(a,d,e),(b,d,e),(b,0,e),(a,0,e)],r)
            face([(a,0,c),(a,d,c),(a,d,e),(a,0,e)],r);face([(b,d,c),(b,0,c),(b,0,e),(b,d,e)],r)
            if k is not None:
                with at(a,d,c):window(b-a,e-c,**k)
def frame(x0,x1,z0,z1,y,t,m,d=.07):
    box(x0,x1,y-d,y,z0,z0+t,m,skip='b');box(x0,x1,y-d,y,z1-t,z1,m,skip='b');box(x0,x0+t,y-d,y,z0+t,z1-t,m,skip='b');box(x1-t,x1,y-d,y,z0+t,z1-t,m,skip='b')
# ---------- plants (group leaf, vertex colours)
def frond(L,droop,w,n,m,up=.9,gap=0):
    "from origin along +x, arching"
    pts=[];a=up;x=z=0;st=L/n
    for i in range(n+1):
        pts.append((x,z,a));x+=st*math.cos(a);z+=st*math.sin(a);a-=droop/n*(1+i/n)
    for i in range(1,n):
        x,z,a=pts[i];t=i/n;l=w*math.sin(math.pi*min(1,.18+.86*t))**.7
        for s in(-1,1):
            q=.55+.15*R.random();b=st*.42
            tip=(x+l*q*math.cos(a),s*l*.8,z+l*q*math.sin(a)-l*(.32+.25*R.random()))
            face([(x,0,z),(x+b*math.cos(a),0,z+b*math.sin(a)),tip],m if R.random()<.7 else m+'2')
    for i in range(n-1):
        x,z,_=pts[i];X,Z,_=pts[i+1];h=.022*(1-i/n)+.004;face([(x,-h,z),(X,-h,Z),(X,h,Z),(x,h,z)],'stem')
def palm(x,y,z,h,L=2.4,k=15,m='palm',lean=.08,w=.62,n=26,trunk='trunk'):
    with grp('leaf'):
        a=R.random()*6.28;px,py,pz=x,y,z
        for i in range(6):
            t=(i+1)/6;X=x+math.cos(a)*lean*h*t*t;Y=y+math.sin(a)*lean*h*t*t;Z=z+h*t;beam((px,py,pz),(X,Y,Z),.13-.05*t if h>1.5 else .06,trunk,6);px,py,pz=X,Y,Z
        for i in range(k):
            t=i/k
            with at(px,py,pz,rz=i*2.399+R.random()*.2):frond(L*(.85+.25*R.random()),1.5+.5*(1-t),w*L/2.4,n,m,up=1.25-1.25*(1-t)+.15*R.random())
def areca(x,y,z,s=1,k=13,m='areca'):
    with grp('leaf'):
        for i in range(k):
            with at(x+.08*R.uniform(-1,1),y+.08*R.uniform(-1,1),z,rz=i*2.4):frond(s*R.uniform(.8,1.15),1.35,.26*s,16,m,up=R.uniform(1.2,1.5))
def leafblob(x,y,z,rx,ry,rz,n,sz,m,flowers=None,ff=.06):
    with grp('leaf'):
        for i in range(n):
            while 1:
                v=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1)))
                if .35<v.length<=1:break
            v=v.normalized()*(R.uniform(.72,1.02));c=Vector((x+v.x*rx,y+v.y*ry,z+v.z*rz));nn=(v+Vector((R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(-.1,.9)))).normalized()
            u=nn.orthogonal().normalized();u=(Matrix.Rotation(R.random()*6.28,3,nn)@u);w=nn.cross(u);s=sz*R.uniform(.7,1.25)
            mt=flowers if flowers and R.random()<ff else (m if R.random()<.65 else m+'2')
            face([c-u*s,c-w*s*.55,c+u*s,c+w*s*.55],mt)
def hedge(x0,x1,y0,y1,z1,n,sz=.09,m='hedge',flowers=None,ff=.03,z0=0):
    with grp('leaf'):
        box(x0+.1,x1-.1,y0+.1,y1-.1,z0,z1-.1,'hedgecore',skip='d')
        for i in range(n):
            f=R.random();X,Y,Z=R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(z0,z1);N=[0,0,0]
            A=[(x1-x0)*(y1-y0),(x1-x0)*(z1-z0),(y1-y0)*(z1-z0)];t=R.random()*(A[0]+2*A[1]+2*A[2])
            if t<A[0]:Z=z1;N=[0,0,1]
            elif t<A[0]+2*A[1]:s=R.choice((0,1));Y=(y0,y1)[s];N=[0,2*s-1,0]
            else:s=R.choice((0,1));X=(x0,x1)[s];N=[2*s-1,0,0]
            c=Vector((X,Y,Z))+Vector(N)*R.uniform(-.08,.06);nn=(Vector(N)+Vector((R.uniform(-.8,.8),R.uniform(-.8,.8),R.uniform(-.2,.9)))).normalized()
            u=Matrix.Rotation(R.random()*6.28,3,nn)@nn.orthogonal().normalized();w=nn.cross(u);s=sz*R.uniform(.7,1.3)
            face([c-u*s,c-w*s*.6,c+u*s,c+w*s*.6],flowers if flowers and R.random()<ff else (m if R.random()<.6 else m+'2'))
