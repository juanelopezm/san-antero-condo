# the six apartments, laid out from the owner's videos and photos; sizes are estimated
from kit import *
import kit
import os
SUN=[{'102':(.72,.25,.8),'103':(.75,.5,.85),'201':(.72,.3,.8)}.get(os.environ.get('SCENE'),(.35,.72,.75))];Q=math.pi/2
def hall(x0,x1,y0,y1,z=0):
    face([(x0,y0,-.01),(x1,y0,-.01),(x1,y1,-.01),(x0,y1,-.01)],'darktile');face([(x0,y1,H),(x1,y1,H),(x1,y0,H),(x0,y0,H)],'ceil')
    for p,q in(((x0,y1),(x0,y0)),((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1))):
        if z!=(p[0]+q[0])/2:W(q,p,t=.06)
    lamp((x0+x1)/2,(y0+y1)/2,.7)
def u101():
    X,K,Y,S=7.0,4.05,4.4,-3.0   # K: wall with the TV, S: back wall
    slab(-.06,X+.06,S-.06,Y+.06,'lam')
    hall(-1.7,0,-.9,1.9)
    W((0,S),(0,Y),[(3.18,4.03,0,2.12),(.55,2.05,1.98,2.38)])            # painting wall, entrance, high window over the bunk
    W((X,Y),(X,Y-.64));W((X,Y-.64),(X,S),[(.24,1.14,.85,2.2),(3.11,3.61,1.75,2.15),(4.71,5.91,.95,2.1)])
    W((0,Y),(X,Y),[(.95,3.35,0,2.3)]);W((X,S),(0,S))
    W((K,S),(K,1.75),[(1.75,2.6,0,2.1),(3.35,4.1,0,2.1)])             # bedroom door, bathroom door
    W((K,1.75),(X,1.75));W((K,0),(X,0))
    # partition with blue sliding doors, transom on top
    W((0,0),(1.0,0));box(1.0,K-.06,-.05,.05,2.12,2.2,'trim');box(1.0,K-.06,-.05,.05,H-.06,H,'trim')
    for a in(1.0,2.5,K-.12):box(a,a+.06,-.05,.05,2.2,H,'trim')
    box(1.0,K-.06,-.006,.006,2.2,H-.06,'navy2')
    box(1.0,1.07,-.06,.06,0,2.12,'trim')
    with at(1.07,-.03):pdoor(.98,2.1,5)
    with at(1.2,.03):pdoor(.98,2.1,5)
    for i in range(4):
        with at(K-.13-.05*i,-.05,rz=-Q):box(0,.42,-.018,.018,.01,2.1,'trim')
    # doors
    with at(0,.18):
        with at(0,0,rz=Q):casing(.85,2.12,'wood2')
        with at(.06,.03):door(.83,2.08,'wood2',a=-.1,mirror=True)
    with at(K,-1.25,rz=Q):casing(.85,2.1)
    with at(K+.1,-1.25):pdoor(.8,2.06,4,a=-Q*.97)
    with at(K,.35,rz=Q):casing(.75,2.1)
    with at(K+.03,.38):pdoor(.7,2.06,4,a=.3)
    # sala
    with at(.95,Y):slider(2.4,2.3,2,op=1)
    with at(.35,Y-.14):rod(3.2,2.42);curtain(.62,.05,2.42)
    with at(3.32,Y-.14):curtain(.25,.05,2.42)
    with at(.08,3.0,rz=-Q):daybed(1.95,.95,('orange','orange'));picture(.95,.68,1.35,'img:cuadro101')
    fan(1.95,2.2);lamp(1.2,1.0);lamp(3.0,1.0);lamp(3.0,3.0)
    # TV wall and long wooden table that turns the corner into the kitchen
    with at(K-.06,1.18,rz=Q):tv(.95,1.6,.56)
    with at(K-.06,1.33,rz=Q):niche(.5,.2,1.28);niche(.42,.2,.98);box(-.1,.08,.04,.16,1.0,1.07,'orange')
    # L-shaped: narrow along the bathroom block, wide in front of the TV wall
    with at(4.55,2.06):table(2.5,.5,.8,'plankt','plas')
    with at(3.645,1.48):table(.69,.66,.8,'plankt','plas')
    with at(K+.5,1.81):box(0,.55,0,.26,1.1,1.8,'cabw')
    for x in(3.75,4.5,5.25):
        with at(x,2.24,rz=math.pi):chair()
    with at(3.32,1.62,rz=-Q):chair()
    # kitchen along the front wall; its end wall stands forward of the window wall
    J=Y-.58;E=X-.3
    W((E,Y),(E,J));W((E,J),(X,J))
    with at(4.98,Y-.06,rz=math.pi):fridge()
    with at(E-.06,Y-.06,rz=math.pi):kitchen(1.62,'cab',sink=.68,hob=.24);uppers(1.45,1.55,.5);hood(.6,1.42)
    with at(X-.1,Y-1.78,rz=Q):blind(.9,.88,2.2)
    with at(X,Y-1.78,rz=Q):slider(.9,1.35,2,z=.85)
    lamp(5.6,2.95)
    # bathroom
    slab_b=(K+.06,X-.06,.06,1.69);face([(slab_b[0],.06,.006),(slab_b[1],.06,.006),(slab_b[1],1.69,.006),(slab_b[0],1.69,.006)],'bathf')
    for q in(((X-.075,.06),(X-.075,1.69)),):box(X-.072,X-.06,.06,1.69,0,1.75,'bathw')
    box(5.75,X-.06,.06,.072,0,2.2,'bathw');box(5.75,X-.06,1.678,1.69,0,2.2,'bathw')
    with at(5.7,1.69,rz=-Q):shower(1.63)
    with at(5.3,1.69,rz=math.pi):toilet()
    with at(4.62,1.69,rz=math.pi):vanity(.58)
    with at(X,.15,rz=Q):slider(.5,.4,1,z=1.75)
    lamp(5.2,.9)
    # room with bunk
    with at(.06,-1.62,rz=-Q):bunk(1.98,1.25,.95)
    with at(2.35,S+.06):daybed(1.95,.95,('teal','teal'));ac(.82,2.2)
    with at(.08,-.38,rz=-Q):box(-.2,.2,0,.03,1.2,1.75,'wood');box(-.15,.15,.03,.034,1.25,1.7,'mirror')
    with at(.3,-.33):stool()
    with at(0,S+.55,rz=Q):slider(1.5,.4,3,z=1.98)
    lamp(2.2,-1.5);lamp(3.3,-.6)
    # main bedroom
    with at(5.6,-.125,rz=math.pi):bed(1.45,1.92,head='wood',pil=('sheet','sheet'))
    with at(X,-2.15,rz=Q):slider(1.2,1.15,2,z=.95)
    with at(X-.12,-2.42,rz=Q):rod(1.75,2.3);curtain(.42,.35,2.3,'curtw')
    with at(X-.12,-1.08,rz=Q):curtain(.42,.35,2.3,'curtw')
    with at(X-.6,S+.06):shelves(.54,.4,2.35,7,.28)
    with at(4.9,S+.06):box(-.3,.3,0,.12,1.2,1.75,'cab')
    fan(5.45,-1.6);lamp(5.5,-1.0);lamp(5.5,-2.4)
    # terrace in front
    face([(.2,Y,-.02),(X-1.5,Y,-.02),(X-1.5,Y+1.7,-.02),(.2,Y+1.7,-.02)],'porch')
    for x,a in((1.5,2.6),(2.9,3.6)):
        with at(x,Y+.95,rz=a+math.pi):chair()
    with at(2.2,Y+1.0):stool()
    for x0,x1,y0,y1 in((0,K,0,Y),(K,X,1.75,Y),(K,5.7,0,1.75),(0,K,S,0),(K,X,S,0)):room(x0+.28,x1-.28,y0+.28,y1-.28)
    room(2.3,3.6,-.4,.4);room(K-.4,K+.4,2.3,Y-.3);room(K-.4,K+.4,.55,.9);room(K-.4,K+.4,-1.05,-.6);room(1.3,3.0,Y-.4,Y+1.4)
    outside(0,Y=Y)

def splitdoor(x,y,rz,w=.8,a=0.,n=4):
    with at(x,y,rz=rz):
        casing(w,2.1)
        with at(.03,.09):pdoor(w-.05,2.06,n,a=a)
def bath(x0,x1,y0,y1,f='bathf',w='bathw'):
    face([(x0,y0,.006),(x1,y0,.006),(x1,y1,.006),(x0,y1,.006)],f)
def u102():
    X,Y,S,R=8.6,3.4,-3.1,-1.55
    slab(-.06,X+.06,-.06,Y+.06,'lam');slab(-.06,5.06,S-.06,-.06,'lam');slab(5.06,X+.06,R-.06,-.06,'lam')
    hall(-1.7,0,-.3,2.2)
    W((0,S),(0,Y),[(3.55,4.4,0,2.12)]);W((0,Y),(X,Y));W((X,Y),(X,R),[(.55,3.2,0,2.3)]);W((X,R),(5.0,R),[(1.35,2.5,1.5,2.05)]);W((5.0,S),(0,S),[(.5,1.1,1.75,2.15),(2.9,4.1,.95,2.1)])
    W((0,0),(5.0,0),[(.9,2.5,0,2.12),(3.3,4.05,0,2.1)]);W((3.05,0),(3.05,S));W((5.0,0),(5.0,S))
    with at(.0,.48):
        with at(rz=Q):casing(.85,2.12,'wood')
        with at(.05,.0):door(.83,2.08,'wood2',a=.35,mirror=True)
    with at(.9,.0):casing(1.6,2.12)
    with at(.12,.1):pdoor(.82,2.1,5)
    splitdoor(3.3,0,0,.75,a=-Q*1.05)
    with at(.95,Y-.06,rz=Q):pass
    with at(.06,Y-.62,rz=-Q):bed(1.05,1.9,pil=('img:azul',),towel=True)
    with at(2.35,Y-.06,rz=math.pi):box(-.25,.25,0,.4,0,.95,'wood');block(-.25,.25,0,.4)
    with at(3.75,Y-.06,rz=math.pi):daybed(1.95,.95,('green','green'))
    with at(2.75,Y-.06,rz=math.pi):niche(.5,.32,1.5,'wood',.25)
    with at(3.3,Y-.06,rz=math.pi):niche(.42,.3,1.35,'wood',.25)
    with at(1.35,Y-.06,rz=math.pi):ac()
    cyl(4.3,Y-.09,1.9,1.901,.01,'wood')
    with at(4.35,Y-.075,2.0,rx=Q):cyl(0,0,0,.03,.15,'grey2',cap='cer',n=20)
    with at(6.0,Y-.85):table(.95,.85,.74,'plas')
    for x,y,a in((5.75,Y-1.6,0),(6.35,Y-1.6,0),(5.2,Y-.85,-Q),(6.85,Y-.85,Q)):
        with at(x,y,rz=a):chair()
    # TV wall, kitchen recess
    with at(4.55,.06):tv(.85,1.6,.5);niche(.45,.2,1.1,'cabw')
    with at(5.1,R+.06):fridge('steeld')
    with at(6.1,R+.06):shelves(.5,.06,.84,3,.5,'wood2');box(-.17,.17,.12,.36,.87,.93,'green');block(-.25,.25,0,.5)
    with at(X-.62,-2.24):pass
    with at(6.38,R+.06):kitchen(1.55,'cab',sink=.25,hob=.72)
    box(7.96,X-.06,R+.06,R+.5,0,H,'paint');block(7.96,X,R,R+.5)
    with at(7.35,R+.06):uppers(.6,1.55,.42,n=1)
    with at(X-.32,-.8):
        for z in(.15,.45,.75):box(-.18,.18,-.22,.22,z,z+.05,'cer')
        legs(-.18,.18,-.22,.22,.8,.02,'cer');block(-.18,.18,-.22,.22,.1)
    with at(6.1,R):slider(1.15,.55,2,z=1.5)
    with at(X,.2,rz=Q):slider(2.65,2.3,2,op=0)
    with at(X-.14,.0,rz=Q):rod(3.2,2.42);curtain(.28,.05,2.42);
    with at(X-.14,2.55,rz=Q):curtain(.65,.05,2.42)
    fan(6.2,1.7);lamp(1.6,1.6);lamp(3.9,1.6);lamp(7.6,1.2);lamp(6.8,-.5)
    # bedroom
    with at(.06,-1.75,rz=-Q):bed(1.45,1.92,towel=True)
    with at(.9,S,rz=0):slider(1.2,1.15,2,z=.95)
    with at(.75,S+.13):rod(1.5,2.25);curtain(.62,.3,2.25,'curtw');
    with at(1.65,S+.13):curtain(.6,.3,2.25,'curtw')
    with at(2.98,-2.95,rz=Q):shelves(.35,0,1.9,6,.3)
    with at(.06,-.55,rz=-Q):niche(.5,.4,1.35,'cab',.12)
    fan(1.6,-1.6);lamp(1.6,-.8);lamp(1.6,-2.4)
    # bathroom
    bath(3.11,4.94,S+.06,-.06);box(3.11,4.94,S+.06,S+.072,0,1.7,'bathw');box(4.928,4.94,-1.3,-.9,0,2.2,'bathw')
    with at(4.94,-.75,rz=Q):vanity(.65,'cer')
    with at(4.94,-1.55,rz=Q):toilet()
    with at(3.1,-2.15):rod(1.85,1.95);curtain(.9,.2,1.95,'curtw')
    with at(3.9,S):slider(.6,.4,2,z=1.75)
    lamp(4.0,-1.2)
    face([(X,-.6,-.02),(X+1.9,-.6,-.02),(X+1.9,Y+.4,-.02),(X,Y+.4,-.02)],'porch');box(X+1.85,X+2,-.6,Y+.4,-.02,.55,'white')
    for y,a in((.9,2.0),(2.4,1.1)):
        with at(X+1.05,y,rz=a):chair()
    for r in((.3,X-.3,.3,Y-.3),(.3,2.77,S+.3,-.28),(3.35,4.7,S+1.2,-.28),(5.35,X-.35,-.55,.4),(1.2,2.2,-.4,.4),(3.55,3.8,-.4,.4),(X-.4,X+1.6,.5,1.4),(X+.3,X+1.6,0,3)):room(*r)
    with at(0,0,rz=-Q):outside(0,Y=X)
def u103():
    X,Y,A,K,L,B0,B1=7.85,6.95,3.0,4.95,5.6,2.28,4.1   # A..K kitchen block, K..L where the bathroom passes the kitchen's outer wall
    slab(-.06,K+.06,-.06,B0,'tilew');slab(-.06,X+.06,B0,Y+.06,'tilew')
    hall(-1.7,0,3.2,5.4)
    W((0,0),(0,Y),[(3.75,4.6,0,2.12)]);W((0,Y),(X,Y));W((X,Y),(X,B0),[(.35,4.15,1.65,2.35)]);W((X,B0),(K,B0),[(.7,1.95,1.2,2.2),(2.35,2.8,1.75,2.15)])
    W((K,B0),(K,0),[(.68,1.98,.95,2.3)]);W((0,0),(K,0),mb='splitb',m='paint')
    W((A,B1),(A,B0));W((L,B1),(A,B1),[(.28,1.03,0,2.1)]);W((A,B0),(K,B0));W((L,B0),(L,B1));W((3.7,B0),(3.7,B1))
    box(.06,K-.06,.06,.072,0,.09,'plas',skip='f')
    with at(0,3.75):
        with at(rz=Q):casing(.85,2.12,'wood')
        with at(.06,.02,rz=Q):door(.83,2.08,'wood',a=-.05)
    # white wardrobe beside the entrance
    box(.06,.62,2.72,3.66,0,H,'trim');block(.06,.62,2.72,3.66)
    for y0,y1 in((2.76,3.18),(3.2,3.62)):
        for z0,z1 in((.06,2.05),(2.1,H-.08)):box(.62,.635,y0,y1,z0,z1,'trim')
    for y in(3.14,3.24):box(.635,.655,y-.01,y+.01,1.0,1.14,'steel2')
    # big bed, heads on the left wall, TV opposite
    with at(2.15,Y-.06,rz=math.pi):bed(1.75,1.95,pil=('sheet','sheet'),acc=('img:rayas','img:rayas'))
    with at(1.55,Y-.06,rz=math.pi):picture(.75,.5,1.35,'img:flores','wood')
    with at(3.75,Y-.06,rz=math.pi):ac()
    for x,z in((3.3,1.75),(3.52,1.58),(3.34,1.5)):
        with at(x,Y-.08,z,rx=Q):
            for i in range(5):cyl(.055*math.cos(i*1.257),.055*math.sin(i*1.257),0,.025,.045,'red',n=8,cap='red')
    with at(3.62,B1+.06):tv(.95,1.62,.55);niche(.5,.28,1.1,'cream');niche(.45,.25,.72,'cream')
    # shelf and mirror on the end of the block, next to the fridge
    with at(A-.06,2.85,rz=Q):
        shelves(.66,0,.85,3,.32,'cream') if 0 else None
        box(-.33,.33,0,.34,.86,.9,'cream');box(-.33,-.3,0,.34,0,.86,'cream');box(.3,.33,0,.34,0,.86,'cream');block(-.33,.33,0,.34,.1)
        for z in(.04,.44):box(-.3,.3,0,.33,z,z+.03,'cream')
        box(-.33,.33,0,.05,.9,1.95,'cream');box(-.23,.23,.05,.056,1.0,1.85,'mirror')
    # daybed under the windows
    with at(X-.06,5.6,rz=Q):daybed(1.9,.9,('green','green'))
    with at(X,2.8,rz=Q):slider(3.8,.7,4,z=1.65)
    for y in(2.84,3.8):
        with at(X-.09,y,rz=Q):blind(.92,1.65,2.38,'orange')
    # bunk corner with its folding divider
    with at(X-1.06,B0+.06):bunk(1.96,1.15,.92,ladder=-1)
    with at(5.9,B0):slider(1.25,1.0,2,z=1.2)
    with at(5.88,B0+.1):blind(1.29,1.5,2.25,'gold')
    with at(L+.06,3.62,rz=-Q):box(-.2,.2,0,.02,1.62,1.68,'wood')
    box(L+.06,X-.06,B1-.03,B1+.03,H-.09,H,'plas')
    for i in range(3):
        with at(X-.12-.05*i,B1+.04):box(-.02,.02,0,.62,.02,2.0,'grey2')
    # dining by the block wall
    with at(2.45,.082):picture(.8,.62,1.45,'img:girasol','wood')
    with at(3.85,.62):table(.85,.75,.74,'plas')
    for x,y,a in((3.18,.62,-Q),(4.52,.62,Q)):
        with at(x,y,rz=a):chair()
    for x in(1.2,1.95):
        with at(x,.5):
            for s in(-.26,.26):beam((s,.28,0),(s,-.18,.62),.018,'wood');beam((s,-.18,0),(s,.28,.62),.018,'wood');beam((s,-.25,.63),(s,.3,.63),.022,'wood');beam((s,-.2,.45),(s,-.26,.95),.016,'wood')
            box(-.25,.25,-.18,.26,.43,.445,'plasw');box(-.25,.25,-.27,-.255,.68,.95,'plasw');block(-.26,.26,-.25,.3,.1)
    with at(.7,.35):stool()
    box(.75,1.1,.06,.085,1.55,1.59,'wood');box(.25,.55,.06,.22,1.6,1.63,'white')
    # kitchen along the block
    with at(3.74,B0-.06,rz=math.pi):fridge('screen')
    with at(K-.06,B0-.06,rz=math.pi):kitchen(1.13,'cabw','steel2',sink=.72,hob=.27,back='cer');uppers(1.13,1.5,.6,'cabw',n=2)
    with at(K,.3,rz=Q):slider(1.3,1.35,2,z=.95)
    with at(K-.1,.26,rz=Q):blind(1.4,1.8,2.35,'tan')
    fan(1.8,3.4);fan(5.9,5.2);lamp(1.4,1.4);lamp(4.1,1.1);lamp(3.9,5.2);lamp(1.4,4.8);lamp(6.7,3.7)
    # bathroom: basin and toilet on the right, shower and window at the end
    bath(3.76,L-.06,B0+.06,B1-.06)
    with at(4.57,B1):casing(.75,2.1)
    with at(5.3,B1-.05):pdoor(.7,2.06,4,a=math.pi+Q*.9)
    box(3.76,L-.06,B0+.06,B0+.072,0,1.7,'bathw');box(3.76,3.772,2.8,3.25,0,2.2,'bathw')
    with at(3.76,2.9):shower(1.78)
    with at(3.76,3.18,rz=-Q):toilet()
    with at(3.76,3.7,rz=-Q):vanity(.55,'cabw')
    with at(5.0,B0):slider(.45,.4,1,z=1.75)
    lamp(4.7,3.2,.8)
    for r in((.3,2.72,.3,Y-.3),(.3,K-.3,.3,B0-.3),(.3,X-.3,B1+.28,Y-.3),(L+.3,X-.3,3.65,B1+.4),(4.5,5.2,3.15,3.8),(4.85,5.1,3.55,B1+.45)):room(*r)
    with at(0,0,rz=-Q):outside(0,Y=X)
def u104():
    X,K,Y,S=7.0,2.95,4.0,-3.1
    slab(-.06,X+.06,S-.06,Y+.06,'lam')
    hall(7.0,8.7,2.3,4.0,7.0)
    W((X,Y),(X,S),[(.12,.97,0,2.12)]);W((0,S),(0,Y),[(.9,2.1,.95,2.1),(4.05,4.6,1.55,2.15),(5.35,6.55,.95,2.15)]);W((0,Y),(X,Y),[(3.5,5.9,0,2.3)]);W((X,S),(0,S),m='splitg')
    W((K,1.75),(K,0),[(.25,1.0,0,2.1)]);W((0,1.75),(K,1.75));W((K,0),(0,0))
    W((5.9,0),(X,0));box(K,5.9,-.05,.05,2.12,2.2,'trim');box(K,5.9,-.05,.05,H-.06,H,'trim');box(K,5.9,-.006,.006,2.2,H-.06,'navy2')
    for a in(K,4.4,5.84):box(a,a+.06,-.05,.05,2.2,H,'trim')
    with at(4.85,-.03):pdoor(1.0,2.1,5)
    with at(4.7,.03):pdoor(1.0,2.1,5)
    with at(K+.03,.03,rz=0):box(0,.07,-.05,.05,0,2.12,'trim')
    # entrance, daybed and TV on the right wall
    with at(X,3.03):
        with at(rz=Q):casing(.85,2.12,'wood')
        with at(-.06,.83,rz=math.pi):door(.83,2.08,'wood2',a=.1)
    with at(X-.06,1.75,rz=Q):daybed(1.95,.95,('red','red'),fr='wood2');tv(.75,1.65,.45);niche(.4,.16,1.35,'wood',.12)
    with at(3.5,Y):slider(2.4,2.3,2,op=1)
    with at(3.25,Y-.14):rod(2.9,2.42);curtain(.7,.05,2.42,'curtw')
    with at(6.0,Y-.14):curtain(.2,.05,2.42,'curtw')
    fan(5.0,2.0);lamp(4.3,1.0);lamp(5.6,3.0);lamp(1.5,2.9)
    # bathroom block side: painting, cubes, table
    with at(2.62,1.81):picture(.42,.52,1.5,'img:zen','red',.02)
    with at(1.75,1.81):niche(.52,.38,1.3,'cab',.28)
    with at(1.25,1.81):niche(.5,.34,1.55,'cab',.28)
    with at(1.0,1.81):box(-.4,.4,0,.3,1.0,1.03,'cab')
    with at(2.1,2.25):table(.8,.62,.74,'plas')
    for x,y,a in((2.75,2.3,Q),(1.45,2.3,-Q),):
        with at(x,y,rz=a):chair()
    with at(.35,2.05):stool()
    # kitchen along the front wall
    with at(3.2,Y-.06,rz=math.pi):fridge('steeld')
    with at(2.46,Y-.06,rz=math.pi):kitchen(1.75,'cab',sink=.25,hob=.68);
    with at(1.6,Y-.06,rz=math.pi):uppers(.9,1.62,.5);hood(.6,1.5)
    with at(0,2.25,rz=Q):slider(1.2,1.2,2,z=.95)
    with at(.09,2.2,rz=Q):blind(1.3,1.65,2.2,'orange')
    # bathroom
    bath(.06,K-.06,.06,1.69);box(.06,.072,.06,1.69,0,1.55,'bathg');box(.06,1.3,.06,.072,0,2.1,'bathg');box(.06,1.3,1.678,1.69,0,2.1,'bathg')
    with at(1.25,.06,rz=Q):shower(1.63)
    with at(1.65,.06):toilet()
    with at(2.35,.06):vanity(.6)
    with at(0,.95,rz=Q):slider(.55,.6,1,z=1.55)
    with at(K,.75,rz=Q):casing(.75,2.1)
    with at(K-.03,1.47):pdoor(.7,2.06,4,a=math.pi+.12)
    lamp(1.9,.9)
    # bedroom
    with at(1.25,S+.06):bed(1.75,1.95,pil=('sheet','sheet'),acc=('red','red'))
    with at(X-.06,-2.02,rz=Q):daybed(1.95,.95,('red','red'))
    with at(X-.06,-1.5,rz=Q):ac();niche(.9,.34,1.22,'plas',.1);box(-1.1,1.1,0,.22,1.75,1.8,'trim');box(-1.1,1.1,0,.12,1.05,1.1,'trim');box(-1.15,-1.05,0,.22,0,H,'paint')
    with at(3.35,S+.06):picture(.85,1.1,1.05,'img:otono','gold')
    with at(2.9,S+.5):chair()
    with at(0,-2.2,rz=Q):slider(1.2,1.15,2,z=.95)
    with at(.14,-2.45,rz=Q):rod(1.7,2.25);curtain(.45,.3,2.25)
    with at(.14,-1.2,rz=Q):curtain(.45,.3,2.25)
    fan(4.2,-1.6);lamp(2.4,-1.5);lamp(5.6,-1.0)
    face([(3.0,Y,-.02),(X,Y,-.02),(X,Y+1.7,-.02),(3.0,Y+1.7,-.02)],'porch')
    for x,a in((3.8,2.6),(5.3,3.6)):
        with at(x,Y+.95,rz=a+math.pi):chair()
    for r in((K+.3,X-.3,.3,Y-.3),(.3,K+.4,2.05,Y-.3),(.3,X-.3,S+.3,-.3),(1.55,K-.3,.4,1.35),(K+.35,4.55,-.4,.4),(K-.4,K+.4,.98,1.25),(4.95,5.6,Y-.4,Y+1.3),(3.4,6.5,Y+.3,Y+1.4)):room(*r)
    outside(0,Y=Y)
def brickbal(x0,x1,y0,y1):
    face([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],'tileb')
def u201():
    X,Y=10.6,3.05
    slab(-.06,X+.06,-2.1,Y+.06,'tileb');slab(-1.06,3.96,-5.36,-2.1,'tileb');slab(3.96,X+.06,-3.26,-2.1,'tileb');slab(3.96,7.36,-4.66,-3.26,'tileb')
    slab(-3.76,-.06,-.7,1.95,'tileb');slab(-2.36,-.06,-2.1,-.7,'tileb');slab(-.96,-.06,1.95,Y+.06,'tileb');hall(-2.6,-.9,2.02,3.05)
    W((0,-2.1),(0,1.95),[(.68,1.33,0,2.1),(1.48,2.23,0,2.1)]);W((0,1.95),(-3.7,1.95));W((-.9,1.95),(-.9,Y),[(.14,.99,0,2.12)]);W((4.85,Y),(X,Y));W((-.9,Y),(4.85,Y),m='splitg',mb='paint')
    W((X,Y),(X,-3.2),[(.2,2.85,0,2.35),(3.45,5.65,1.65,2.1)])
    W((2.35,0),(5.1,0));W((2.35,0),(2.35,-2.1));W((5.1,0),(5.1,-1.25));W((4.1,-1.25),(8.7,-1.25),[(2.3,3.1,0,2.1),(3.5,4.25,0,2.1)])
    W((8.7,-1.25),(8.7,-3.2));W((X,-3.2),(7.3,-3.2),[(.3,.85,.95,2.1)]);W((7.3,-1.25),(7.3,-4.6))
    W((7.3,-4.6),(4.1,-4.6),[(.55,1.75,.95,2.15)]);W((4.1,-4.6),(4.1,-1.25))
    # second hall: boat wall, step back to the balcony bedroom's door, bathroom and red bedroom on the right
    W((0,-1.5),(1.45,-1.5));W((1.45,-1.5),(1.45,-2.1));W((-1.0,-2.1),(3.9,-2.1),[(2.5,3.3,0,2.1)])
    W((3.9,-2.1),(3.9,-5.3));W((3.9,-5.3),(-1.0,-5.3),[(1.15,2.95,0,2.2)]);W((-1.0,-5.3),(-1.0,-2.1),[(.45,1.6,1.1,2.1)])
    W((-3.7,-.7),(0,-.7));W((-3.7,-.7),(-3.7,1.95),[(.4,1.5,.95,2.15)]);W((-2.3,-2.1),(-1.0,-2.1));W((-2.3,-2.1),(-2.3,-.7),[(.65,1.25,1.7,2.15)])
    # sala
    with at(-.9,2.09,rz=Q):casing(.85,2.12,'wood')
    with at(-.85,2.1):door(.83,2.08,'wood2',a=.04)
    with at(.06,1.0,rz=-Q):picture(.95,.27,1.55,'img:abstracto','orange')
    with at(3.35,Y-.06,rz=math.pi):daybed(1.95,.9,('teal','red','white2'),'bluebed',arms=False)
    with at(1.35,Y-.06,rz=math.pi):bed(1.0,1.9,pil=('img:rayasc',),mt='bluebed',towel=False)
    with at(1.7,Y-.06,rz=math.pi):picture(.95,.3,1.6,'img:mar1','aqua',.02)
    with at(3.1,Y-.06,rz=math.pi):picture(.75,.32,1.45,'img:mar2','aqua',.02)
    W((4.85,Y-.9),(4.85,Y-1.22),t=.32)
    for i in range(5):box(4.6,4.9,Y-.92,Y-.06,1.12+i*.32,1.15+i*.32,'wood')
    box(4.45,4.95,Y-.92,Y-.06,.7,.74,'wood');box(4.47,4.93,Y-.1,Y-.06,0,.7,'wood');block(4.4,5.0,Y-1.0,Y)
    with at(3.7,.06):tv(.95,1.5,.55)
    with at(4.4,.06):box(-.5,.5,0,.38,.7,.74,'tan');box(-.5,-.46,0,.38,0,.7,'tan');box(.46,.5,0,.38,0,.7,'tan');block(-.5,.5,0,.38,.15)
    fan(2.6,1.55);fan(7.8,1.5);lamp(1.0,.8);lamp(4.0,1.2);lamp(6.3,1.2);lamp(9.1,.4);lamp(9.5,-1.6);lamp(-.45,2.5,.6);lamp(6.6,-.6,.7)
    # dining, balcony
    with at(7.9,1.95):table(1.7,.9,.74,'plas')
    for x,y,a in((7.45,1.2,0),(8.35,1.2,0),(7.45,2.65,math.pi),(8.35,2.65,math.pi),(6.7,1.95,-Q)):
        with at(x,y,rz=a):chair()
    with at(6.1,Y-.06,rz=math.pi):picture(.8,1.05,1.0,'img:arbol','plas')
    with at(X,.2,rz=Q):slider(2.65,2.35,3,op=0,rail=1.95)
    with at(X-.14,.05,rz=Q):rod(2.9,2.5)
    for y,w in((1.05,.3),(1.75,.35),(2.5,.32)):
        with at(X-.14,y,rz=Q):curtain(w,.05,2.5)
    face([(X,-.2,0),(X+1.6,-.2,0),(X+1.6,Y,0),(X,Y,0)],'tileb');box(X,X+1.65,-.25,Y+.05,-.35,-.01,'white')
    for y in(-.15,.9,1.95,3.0):beam((X+1.55,y,0),(X+1.55,y,1.0),.022,'steel2',6)
    for z in(.35,.68,1.0):beam((X+1.55,-.15,z),(X+1.55,3.0,z),.016 if z<1 else .026,'steel2',6)
    with at(X+.85,1.6,rz=1.3):chair()
    with at(X+.8,.8):stool()
    # kitchen under the high windows
    with at(X-.06,-2.5,rz=Q):kitchen(2.3,'cabm','steel2',sink=.75,hob=.25);box(0,2.3,0,.012,.88,1.62,'bathg');box(.2,1.0,0,.2,1.45,1.47,'trim');box(1.3,2.1,0,.2,1.3,1.32,'trim')
    for i,c in enumerate(('red','green','orange','teal')):
        with at(X-.17,-1.05+i*.16,1.33):cyl(0,0,0,.2,.06,c,n=10,cap=c)
    with at(X,-2.6,rz=Q):slider(2.2,.45,3,z=1.65)
    with at(9.12,-3.14):fridge('screen')
    with at(9.75,-3.2):slider(.55,1.15,1,z=.95)
    with at(8.45,-.98):box(-.35,.35,-.2,.2,.72,.78,'redwoodp');box(-.33,.33,-.18,.18,.3,.33,'redwoodp');legs(-.35,.35,-.2,.2,.72,.05,'redwoodp');block(-.35,.35,-.2,.2);cyl(-.1,0,.78,1.0,.07,'green',n=10,cap='green')
    # second hall
    with at(2.29,-.6,rz=Q):box(-.27,.27,0,.03,.3,1.95,'grey2');box(-.22,.22,.03,.034,.35,1.9,'mirror')
    with at(.95,-1.44):picture(.5,.36,1.5,'img:barco','screen')
    lamp(1.2,-.75,.7)
    # first bathroom
    with at(0,-1.42,rz=Q):casing(.65,2.1)
    with at(-.03,-.8):pdoor(.62,2.06,4,a=-math.pi+.12)
    bath(-2.24,-.06,-2.04,-.76);box(-2.24,-2.228,-2.04,-.76,0,1.65,'bathw')
    with at(-1.5,-2.04,rz=Q):shower(1.28)
    with at(-1.05,-2.04):toilet()
    with at(-.42,-2.04):vanity(.5,'tan')
    with at(-2.3,-1.45,rz=Q):slider(.6,.45,2,z=1.7)
    lamp(-.9,-1.3,.6)
    # bedroom with the red cushions
    with at(0,-.62,rz=Q):casing(.75,2.1)
    with at(-.08,.1):pdoor(.7,2.06,4,a=math.pi-.5)
    with at(-2.3,1.89,rz=math.pi):bed(1.65,1.88,pil=('sheet','sheet'),acc=('red','red'));ac()
    with at(-.06,.85,rz=Q):shelves(.85,.3,2.2,6,.35,'wood')
    with at(-3.7,-.3,rz=Q):slider(1.1,1.2,2,z=.95)
    with at(-3.56,-.5,rz=Q):rod(1.6,2.3);curtain(.25,.1,2.3)
    with at(-3.56,.75,rz=Q):curtain(.35,.1,2.3)
    fan(-2.0,.5);lamp(-1.0,-.2);lamp(-3.1,.9)
    # bedroom with its own balcony
    with at(1.5,-2.1):casing(.8,2.1)
    with at(2.27,-2.2):pdoor(.74,2.06,4,a=-Q*.97)
    with at(3.84,-3.78,rz=Q):bed(1.45,1.92,pil=('sheet','sheet'),towel=False)
    with at(-.94,-4.3,rz=-Q):bed(1.45,1.92)
    with at(-1.0,-4.85,rz=Q):slider(1.15,1.0,2,z=1.1);
    with at(-.92,-4.9,rz=Q):blind(1.25,1.95,2.2,'cabm')
    with at(-.55,-5.24):shelves(.6,.5,2.0,5,.2)
    with at(-.2,-2.16,rz=math.pi):shelves(.4,.25,1.35,5,.25);box(-.2,.45,0,.03,1.6,1.66,'wood')
    with at(.95,-5.3):slider(1.8,2.2,2,op=0)
    with at(.75,-5.16):rod(2.2,2.35)
    with at(2.3,-5.16):curtain(.6,.05,2.35,'curtw')
    with at(.72,-5.16):curtain(.22,.05,2.35,'curtw')
    fan(1.4,-3.7);lamp(.2,-3.0);lamp(2.7,-4.6)
    face([(.5,-6.9,0),(3.2,-6.9,0),(3.2,-5.3,0),(.5,-5.3,0)],'tileb')
    for p,q in(((3.2,-5.3),(3.2,-6.9)),((3.2,-6.9),(.5,-6.9)),((.5,-6.9),(.5,-5.3))):W(p,q,t=.14,h=.95,m='brickw');beam((*p,.98),(*q,.98),.09,'grey2')
    for x in(.5,3.2):box(x-.09,x+.09,-6.99,-6.81,.88,1.07,'grey2')
    # bedroom C and second bathroom
    with at(6.4,-1.25):casing(.8,2.1)
    with at(6.43,-1.35):pdoor(.75,2.06,4,a=-Q*.97)
    with at(4.16,-2.5,rz=-Q):bed(1.2,1.92,towel=False);picture(.3,.36,1.55,'gold','wood')
    with at(4.16,-3.98,rz=-Q):bed(1.1,1.92,pil=('sheet',))
    with at(7.0,-4.54):shelves(.45,.4,2.1,6,.28)
    with at(5.55,-4.6):slider(1.2,1.15,2,z=.95)
    with at(5.4,-4.46):rod(1.5,2.25);curtain(.3,.3,2.25)
    with at(6.45,-4.46):curtain(.35,.3,2.25)
    fan(5.6,-2.7);lamp(6.3,-2.2)
    with at(7.6,-1.25):casing(.75,2.1)
    with at(7.63,-1.35):pdoor(.7,2.06,4,a=-Q*.95)
    bath(7.36,8.64,-3.14,-1.31,'bathg');box(7.36,8.64,-3.14,-3.128,0,2.0,'bathw')
    with at(8.64,-2.05,rz=Q):toilet()
    with at(7.37,-2.45):rod(1.26,1.95);curtain(.75,.15,1.95,'aqua')
    lamp(8.0,-2.0,.6)
    for r in((.3,X-.3,.3,Y-.3),(-.7,.6,2.25,2.7),(5.4,X-.35,-.95,.4),(9.0,X-.35,-2.9,.3),(4.4,7.0,-4.3,-1.55),(6.7,6.95,-1.8,-.9),(7.6,8.4,-2.3,-1.5),(7.85,8.1,-1.7,-.9),(X-.4,X+1.25,.42,.85),(X+.3,X+1.25,.1,2.8),(.3,2.05,-1.2,.5),(1.75,2.0,-2.6,-1.1),(-.7,3.6,-5.0,-2.4),(1.2,1.6,-5.7,-4.9),(.8,2.9,-6.55,-5.6),(-.5,.45,-.4,-.12),(-3.4,-.35,-.42,1.6),(-.4,.45,-1.2,-1.0),(-1.25,-.3,-1.25,-1.0)):room(*r)
    with at(0,0,rz=-Q):outside(-3.2,Y=X,field=True)
    with at(0,0,-3.2):
        for i in range(16):leafblob(-19-R.random()*14,-22+i*3,1.2,2.4,2.4,2+R.random()*1.4,420,.19,'treeb')
        leafblob(3.4,-8.4,4.0,1.5,1.3,1.3,700,.11,'almond')
        for i in range(16):leafblob(-24+i*3,-21-R.random()*12,1.2,2.4,2.4,2+R.random()*1.4,420,.19,'treeb')
def u202():
    # in through the south: hall with sofa and TV, fridge, bathroom at the end; two-part bedroom on the left;
    # dining and kitchen up to the balcony, and the other bedroom opposite the kitchen
    Y,D,K,E,P=3.1,3.4,6.7,7.9,5.4
    slab(-2.06,E+.06,-4.06,-.06,'tileb');slab(-.06,E+.06,-.06,Y+.06,'tileb')
    hall(P,E,-5.7,-4)
    W((E,-4),(P,-4),[(.75,1.6,0,2.12)]);W((E,Y),(E,-4));W((P,-4),(P,0),m='paint',mb='paint');box(P+.06,P+.075,-3.94,-.3,0,H,'woodp');box(P-.06,P+.36,-.3,.06,0,H,'woodp')
    W((7.56,-4),(7.56,-3.42));W((7.56,-3.42),(E,-3.42))
    W((P,0),(D,0),[(.65,1.7,0,2.15)]);W((D,0),(0,0),m='splitg',mb='paint');W((0,0),(-2,0))
    W((0,0),(0,Y),[(1.3,2.3,.95,2.15)]);W((0,Y),(E,Y),[(.9,1.9,1.0,2.1),(D+.2,D+2.9,0,2.35)]);W((D,Y),(D,0),[(.4,2.35,0,2.15)])
    W((K,Y),(K,.35));W((K,.35),(E,.35),[(.4,1.1,0,2.1)])
    W((P,-4),(-2,-4),m='splitg');W((-2,-4),(-2,0),[(1.0,2.2,.95,2.15)]);W((1.45,0),(1.45,-2.9),[(.35,1.05,0,2.1),(1.75,2.55,0,2.1)]);W((-2,-1.45),(1.45,-1.45));W((-.4,0),(-.4,-1.45))
    with at(7.5,-3.72,rz=Q):picture(.5,.8,1.15,'img:rojo','orange')
    for y in(-2.9,-2.45,-2.0):box(P+.07,P+.085,y-.08,y+.08,2.3,2.46,'screen');box(P-.085,P-.055,y-.08,y+.08,2.3,2.46,'screen')
    # hall: sofa, TV in front, fridge
    with at(6.3,-4):casing(.85,2.12,'wood')
    with at(6.32,-3.93):door(.83,2.08,'wood2',a=math.pi-.05)
    with at(E-.06,-2.3,rz=Q):daybed(1.9,.85,('white2',),'bluebed')
    with at(P+.075,-2.1,rz=-Q):box(-.6,.6,0,.4,.7,.74,'tan');box(-.6,-.56,0,.4,0,.7,'tan');box(.56,.6,0,.4,0,.7,'tan');tv(.9,1.35,.52);block(-.6,.6,0,.4,.15)
    with at(E-.06,-.8,rz=Q):fridge('screen')
    # dining and glass front
    with at(4.65,1.8):table(1.2,.8,.74,'plas')
    for x,y,a in((4.35,1.15,0),(4.95,1.15,0),(4.35,2.5,math.pi),(4.95,2.5,math.pi)):
        with at(x,y,rz=a):chair()
    with at(D+.2,Y):slider(2.7,2.35,3,op=2,rail=1.95)
    with at(D+.05,Y-.14):rod(2.95,2.5)
    for x,w in((D+.08,.3),(D+.95,.35),(D+1.75,.3)):
        with at(x,Y-.14):curtain(w,.05,2.5,'tealc' if 0 else 'curt')
    fan(4.7,1.6);fan(6.6,-2.6);lamp(6.6,-1.2);lamp(6.6,-3.4);lamp(5.8,.6);lamp(3.9,2.5)
    # kitchen with its breakfast top
    with at(K-.06,1.08,rz=Q):kitchen(1.95,'cabm','marm',sink=.35,hob=.75,back='marm');uppers(1.0,1.55,.7,'cabm',n=2)
    with at(K-.06,.36,rz=Q):box(0,.72,0,.55,.84,.88,'marm');box(0,.72,0,.5,0,.84,'white2');block(0,.72,0,.55,.1)
    with at(K+.33,.29,rz=math.pi):box(0,.85,0,.3,.84,.88,'marm');box(0,.6,0,.24,.58,.61,'cab');box(.25,.85,0,.24,.3,.33,'cab');block(0,.85,0,.3,.08)
    with at(6.98,.288,1.72,rx=Q):cyl(0,0,0,.025,.13,'screen',n=22,cap='screen');ring(0,0,.027,.115,.13,'steel2',22)
    with at(6.84,.288,1.5,rx=Q):cyl(0,0,0,.025,.05,'gold',n=14,cap='gold')
    with at(K+.4,.35):casing(.7,2.1)
    with at(K+1.07,.45):pdoor(.65,2.06,4,a=Q*.98)
    # wood bathroom at the end
    bath(K+.06,E-.06,.41,Y-.06,'tileb');box(K+.06,E-.06,Y-.072,Y-.06,0,2.3,'bathw');box(K+.06,K+.072,.9,Y-.06,0,2.3,'bathw')
    with at(K+.075,1.35,rz=-Q):vanity(.6,'cabw')
    with at(K+.075,1.75,rz=-Q):toilet()
    with at(K+.07,2.2):shower(1.06)
    lamp(7.4,1.2,.7)
    # bedroom opposite the kitchen: double bed along the block wall, daybed
    with at(D,.75,rz=Q):casing(1.95,2.15)
    with at(D+.1,.76,rz=Q):pdoor(.98,2.1,5)
    with at(D-.07,.79,rz=Q):bed(1.4,1.92,towel=False)
    with at(2.2,.06):picture(.95,.3,1.5,'img:mar3','aqua',.02)
    with at(.06,.62,rz=-Q):ac(0,2.2)
    with at(0,1.3,rz=Q):slider(1.0,1.2,2,z=.95)
    with at(.13,1.0,rz=Q):rod(1.6,2.35)
    for y in(1.05,2.25):
        with at(.13,y,rz=Q):curtain(.3,.3,2.35)
    with at(1.75,Y-.06,rz=math.pi):daybed(1.9,.8,('green','green'))
    with at(.9,Y):slider(1.0,1.1,2,z=1.0)
    with at(.85,Y-.1):blind(1.1,1.7,2.2,'tan')
    lamp(1.7,1.6)
    with at(5.02,.06):picture(.6,.44,1.45,'img:barco','screen')
    # two-part bedroom: two double beds, grey block wall
    with at(3.7,0):casing(1.05,2.15)
    with at(2.75,-.1):pdoor(1.0,2.1,5)
    with at(P-.06,-1.65,rz=Q):bed(1.4,1.92,towel=False)
    with at(P-.06,-3.2,rz=Q):bed(1.4,1.92,towel=False);ac()
    with at(3.9,-3.93):picture(.62,.27,1.65,'img:mar3','aqua',.02)
    with at(3.1,-3.93):picture(.62,.27,1.4,'img:mar4','aqua',.02)
    with at(1.95,-3.93):shelves(.45,0,1.8,6,.3)
    with at(1.52,-3.35,rz=-Q):box(-.2,.2,0,.02,1.0,1.7,'mirror')
    fan(3.4,-2.0);lamp(3.9,-3.4);lamp(3.0,-1.0)
    # separate bedroom and second bathroom
    with at(1.45,-2.55,rz=Q):casing(.8,2.1)
    with at(1.36,-1.78):pdoor(.75,2.06,4,a=math.pi-.06)
    with at(-1.93,-3.19,rz=-Q):bed(1.45,1.92)
    with at(-2,-3.0,rz=Q):slider(1.2,1.2,2,z=.95)
    with at(-1.87,-3.2,rz=Q):rod(1.6,2.3);curtain(.35,.3,2.3,'grey2')
    with at(-1.87,-1.95,rz=Q):curtain(.35,.3,2.3,'grey2')
    fan(-.4,-2.7);lamp(.4,-2.2)
    with at(1.45,-1.05,rz=Q):casing(.7,2.1)
    with at(1.55,-1.07):pdoor(.65,2.06,4,a=-Q*.98)
    bath(-.34,1.39,-1.39,-.06,'bathg');box(-.34,-.328,-1.39,-.06,0,2.2,'bathg');box(-.3,1.0,-.072,-.06,0,2.3,'strip2')
    with at(.35,-1.39,rz=Q):shower(1.33)
    with at(.72,-.072,rz=math.pi):toilet()
    lamp(.8,-.8,.6)
    face([(D-.2,Y,0),(K+.2,Y,0),(K+.2,Y+1.6,0),(D-.2,Y+1.6,0)],'tileb');box(D-.25,K+.25,Y,Y+1.65,-.35,-.01,'white')
    for x in(D-.15,D+.9,D+2.0,K+.15):beam((x,Y+1.55,0),(x,Y+1.55,1.0),.022,'steel2',6)
    for z in(.35,.68,1.0):beam((D-.15,Y+1.55,z),(K+.15,Y+1.55,z),.016 if z<1 else .026,'steel2',6)
    with at(4.2,Y+.8,rz=0):chair()
    for r in((P+.3,E-.3,-3.7,.05),(D+.22,K-.4,.3,Y-.3),(P+.3,6.25,-.3,.6),(.3,D-.3,.3,Y-.3),(D-.4,D+.4,1.85,2.4),(7.38,7.55,-.1,2.0),(1.75,P-.3,-3.7,-.3),(3.95,4.5,-.4,.5),(-1.7,1.15,-3.75,-1.75),(1.1,1.8,-2.3,-2.0),(.5,1.1,-1.15,-.4),(1.0,1.8,-.9,-.6),(5.5,6.0,Y-.4,Y+1.2),(D+.2,K-.1,Y+.35,Y+1.2)):room(*r)
    outside(-3.2,Y=Y)
import os
U=os.environ.get('SCENE','101');globals()['u'+U]()
