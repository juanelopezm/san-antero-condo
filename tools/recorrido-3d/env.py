from geo import *
from house import *
g=lambda x0,x1,y0,y1,z,m:face([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],m)
with grp('ground'):
    g(-14,34,-20,-7.2,.0,'dirt');g(-14,34,-7.2,-2.6,0,'dirt');g(-14,34,-2.6,22,-.01,'lawn')
    g(2.0,12.2,-1.75,-.1,.02,'gravel');g(7.5,9.5,-2.6,-.75,.035,'sidewalk')
    g(-14,1.0,-2.6,14,.0,'dirt')
with grp('ground'):box(2,34,-2.75,-2.6,0,.08,'sidewalk',skip='bd')
with grp('far'):
    g(-140,160,-95,-20,-.03,'farlawn');g(-140,-14,-20,40,-.03,'farlawn');g(34,160,-20,40,-.03,'farlawn');g(-140,160,22,170,-.04,'field');
    box(-3,17,17,17.2,0,2.2,'cap')
    def casa(x0,x1,y0,y1,h,roof=None,wins=1):
        box(x0,x1,y0,y1,0,h,'white',skip='d',top='cap')
        for f in range(int(h//2.9)):
            z=f*2.9+1
            for i in range(int((x1-x0)//2.4)):
                x=x0+.8+i*2.4;box(x,x+1.2,y1,y1+.03,z,z+1.2,'glassdark',skip='fd');box(x,x+1.2,y0-.03,y0,z,z+1.2,'glassdark',skip='bd')
            for i in range(int((y1-y0)//2.6)):
                y=y0+.8+i*2.6;box(x0-.03,x0,y,y+1.2,z,z+1.2,'glassdark',skip='rd');box(x1,x1+.03,y,y+1.2,z,z+1.2,'glassdark',skip='ld')
        if roof:
            o=.7;a=[(x0-o,y0-o,h),(x1+o,y0-o,h),(x1+o,y1+o,h),(x0-o,y1+o,h)];xm=(x0+x1)/2;ym=(y0+y1)/2;d=min(x1-x0,y1-y0)/2;hh=h+1.5
            r=[(x0+d,ym,hh),(x1-d,ym,hh)] if x1-x0>y1-y0 else [(xm,y0+d,hh),(xm,y1-d,hh)]
            if x1-x0>y1-y0:F=[(a[0],a[1],r[1],r[0]),(a[2],a[3],r[0],r[1]),(a[1],a[2],r[1]),(a[3],a[0],r[0])]
            else:F=[(a[1],a[2],r[1],r[0]),(a[3],a[0],r[0],r[1]),(a[0],a[1],r[0]),(a[2],a[3],r[1])]
            for q in F:face(list(q),roof)
    casa(24,34,5,14,5.6,'terracotta');casa(27,36,-19,-10,5.4,'terracotta');casa(5,17,-28,-17.5,8.8,'redroof');casa(-12,-2,-26,-14,6,'cap');casa(39,50,8,18,5.4,'terracotta');casa(20,25,-34,-26,8.6,'cap');casa(-30,-20,-20,-8,5.4,'terracotta');casa(40,50,-36,-26,5.4,'terracotta')
    for x,y in((18.5,-9.2),(25,-9.4),(-5,-9),(2,-9.2)):pass
# hedge & plants right
hedge(16.1,17.0,5.2,13.5,1.7,1700,.125);leafblob(18.3,13.6,.7,1.6,.9,.8,900,.09,'hedge','magenta',.6)
for x,y,h in((16.1,1.1,1.9),(16.8,2.6,1.5),(16.0,3.9,2.0),(17.1,4.6,1.4),(16.2,-.6,1.2)):palm(x,y,0,h,1.9,16,w=.6,n=34)
areca(15.4,-.9,0,1.3);areca(15.0,-1.5,0,1.1);hedge(12.3,15.4,-1.6,-1.0,.7,500,.08,flowers='redfl',ff=.1)
for x,y,h in((21,-3.5,6.0),(20,16,6.5),(31,1.5,6),(-3,13,6),(37,-6,7),(19.5,-13,6.5),(22,-20,9),(-9,-9.5,7)):palm(x,y,0,h,3.0,17,'palm',w=.75,n=20)
hedge(18,33,-2.4,-1.7,.6,700,.14)
# sea almond at the left corner
with grp('leaf'):
    beam((0,-.6,0),(.1,-.4,2.4),.16,'trunk',7);beam((.1,-.4,2.2),(1.3,-.9,4),.08,'trunk',5);beam((.1,-.4,2.2),(-1.3,.3,4.2),.08,'trunk',5)
for a in((.9,-1.0,3.6,1.5,1.3,1.0),(-1.0,.2,4.2,1.5,1.5,1.1),(.0,-.4,5.2,1.3,1.2,.8),(-.4,-1.7,3.2,1.3,1.1,.8)):leafblob(*a,1100,.14,'almond')
# tree line
for i in range(150):
    a=R.random()*2*pi;d=R.uniform(48,105);x=8+d*math.cos(a);y=6+d*math.sin(a)
    if y<-70 or abs(x-8)<22 and abs(y)<30:continue
    s=R.uniform(1.8,3.6);leafblob(x,y,s*.9,s*1.4,s*1.4,s,64,.85,R.choice(['tree','treeb']))
for i in range(26):
    a=R.uniform(-pi,0);d=R.uniform(34,62);palm(8+d*math.cos(a),6+d*math.sin(a),0,R.uniform(6,9.5),3.2,11,'palm',w=1.1,n=9)
