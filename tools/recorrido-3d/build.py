import sys,json,math;sys.path.insert(0,'.')
import bpy,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
import os;SC=os.environ.get('SCENE')
if SC:import units as env,kit
else:import env
G=env.G
S=bpy.context.scene
for o in list(bpy.data.objects):bpy.data.objects.remove(o)
srgb=lambda h:tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4)))+(1,)
FL=dict(areca='86984a',areca2='b0a350',palm='5f7f3c',palm2='7f9550',hedge='55763a',hedge2='7a9a4a',hedgecore='26401a',stem='8d9a45',trunk='85765f',redfl='c4362a',magenta='c02a86',almond='4f7438',almond2='71924a',tree='3c6126',tree2='55792f',treeb='4c6a2c',treeb2='6d8238')
def bl(nt,k,**p):
    n=nt.nodes.new(k)
    for a,b in p.items():
        if a in n.inputs:n.inputs[a].default_value=b
        else:setattr(n,a,b)
    return n
def mat(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();L=nt.links.new
    out=bl(nt,'ShaderNodeOutputMaterial');bs=bl(nt,'ShaderNodeBsdfDiffuse');L(bs.outputs[0],out.inputs[0])
    uv=bl(nt,'ShaderNodeUVMap',uv_map='w').outputs[0]
    def scale(x,y):
        n=bl(nt,'ShaderNodeMapping');n.inputs['Scale'].default_value=(x,y,1);L(uv,n.inputs[0]);return n.outputs[0]
    def noise(v,s,d=4):
        n=bl(nt,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=d;L(v,n.inputs['Vector']);return n.outputs[0]
    def ramp(f,*st):
        n=bl(nt,'ShaderNodeValToRGB');e=n.color_ramp.elements
        while len(e)<len(st):e.new(.5)
        for x,(p,c) in zip(e,st):x.position=p;x.color=srgb(c)
        L(f,n.inputs[0]);return n.outputs[0]
    def mix(a,b,f,t='MIX'):
        n=bl(nt,'ShaderNodeMixRGB',blend_type=t)
        for s,i in((f,0),(a,1),(b,2)):
            if isinstance(s,(int,float,tuple)):n.inputs[i].default_value=s
            else:L(s,n.inputs[i])
        return n.outputs[0]
    def brick(v,w,h,mo,c1,c2,cm,off=.5):
        n=bl(nt,'ShaderNodeTexBrick',offset=off);n.inputs['Scale'].default_value=1;n.inputs['Brick Width'].default_value=w;n.inputs['Row Height'].default_value=h;n.inputs['Mortar Size'].default_value=mo;n.inputs['Mortar Smooth'].default_value=.1
        for k,c in(('Color1',c1),('Color2',c2),('Mortar',cm)):n.inputs[k].default_value=srgb(c)
        L(v,n.inputs['Vector']);return n.outputs[0]
    def img(p,**k):
        n=bl(nt,'ShaderNodeTexImage');n.image=bpy.data.images.load(p);L(uv,n.inputs[0]);return n.outputs[0]
    u=scale(1,1);N=name
    plain=dict(grey='7b8b93',frame='f1f1ee',steel='a9adae',cap='d9d6cf',capdark='8c8880',black='26272a',blue='2352ad',bluetop='4ba3cf',greenp='2f9e50',orange='d2542c',yellow='e2ab36',plastic='efefec',rattan='302e30',counter='7d7a76',metal='a3a5a4',soil='59452f',shade='8b8b8e',marble='eeeae4',magenta='c02a86',redfl='c4362a')
    if SC:plain.update(kit.PLAIN)
    if N in FL:c=srgb(FL[N])
    elif N in plain:c=mix(srgb(plain[N]),srgb('ffffff'),0) if 0 else ramp(noise(u,6),(.3,''.join('%02x'%max(0,int(int(plain[N][i:i+2],16)*.95)) for i in(0,2,4))),(.7,plain[N]))
    elif N=='white':c=mix(ramp(noise(scale(.6,.25),2.2,6),(.25,'e6e6e3'),(.6,'f5f5f2')),brick(u,.4,.2,.004,'ffffff','fbfbfa','eeeeec'),.55,'MULTIPLY')
    elif N=='darktile':c=mix(brick(u,.62,.62,.006,'4b484b','555155','a5a3a2',0),ramp(noise(u,5),(.3,'d8d8d8'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='greyblock':c=mix(brick(u,.4,.2,.007,'7d8d95','87969d','6e7e86'),ramp(noise(u,30),(.3,'dcdcdc'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='concrete':c=mix(brick(scale(1,1),50,.93,.012,'b3aea4','b8b3a9','77746d',0),ramp(noise(u,7),(.3,'e6e6e6'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='travertine':c=mix(brick(u,.45,.11,.005,'cfc6bb','c0b7ad','b0a79e'),ramp(noise(scale(6,1),6,8),(.3,'cfcac4'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='strip':c=mix(brick(scale(1,1),.055,.34,.004,'bdb2a0','8d8375','6d645a',.37),ramp(noise(scale(20,2),2),(.3,'b9ab99'),(.7,'fff6ea')),1.,'MULTIPLY')
    elif N=='sand':c=ramp(noise(u,5,8),(.3,'cdbb99'),(.7,'e2d6bd'))
    elif N=='pooltile':c=brick(u,.06,.06,.004,'1f3f9a','2c56b8','8aa5d6',0)
    elif N=='slate':
        base=mix(brick(u,.45,.45,.005,'7b7f88','6d727b','a9abad',0),ramp(noise(scale(1,5),4,6),(.3,'c8ccd2'),(.7,'ffffff')),1.,'MULTIPLY')
        sep=bl(nt,'ShaderNodeSeparateXYZ');L(uv,sep.inputs[0])
        def band(o):
            a=bl(nt,'ShaderNodeMath',operation='WRAP');L(o,a.inputs[0]);a.inputs[1].default_value=.45;a.inputs[2].default_value=-.45
            b=bl(nt,'ShaderNodeMath',operation='ABSOLUTE');L(a.outputs[0],b.inputs[0]);d=bl(nt,'ShaderNodeMath',operation='LESS_THAN');L(b.outputs[0],d.inputs[0]);d.inputs[1].default_value=.085;return d.outputs[0]
        k=bl(nt,'ShaderNodeMath',operation='MULTIPLY');L(band(sep.outputs[0]),k.inputs[0]);L(band(sep.outputs[1]),k.inputs[1])
        c=mix(base,ramp(noise(u,28,3),(.4,'6d655d'),(.6,'d3c8ba')),k.outputs[0])
    elif N=='plank':c=mix(brick(u,1.2,.2,.003,'b99a80','a98970','86705c'),ramp(noise(scale(1.5,18),3,6),(.3,'cbbfb4'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='porch':c=mix(brick(u,.45,.45,.004,'8f7f80','857677','b0a6a4',0),ramp(noise(u,4,8),(.3,'c9c0c0'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='brick':c=mix(brick(u,.25,.075,.009,'b2553a','9c452f','c9b8a6'),ramp(noise(u,12),(.3,'d8d8d8'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N in('honey','redwood'):
        a,b=dict(honey=('c79a5e','deb981'),redwood=('80402f','9c5742'))[N];c=ramp(noise(scale(1.5,24),2,6),(.3,a),(.7,b))
    elif N=='panel':c=mix(brick(u,1.15,2.0,.012,'c7ccce','bfc5c8','eef0f0',0),ramp(noise(u,2),(.3,'e8e8e8'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='cushion':c=ramp(noise(u,16,2),(.30,'c84d6c'),(.38,'efe9da'),(.6,'efe9da'),(.68,'5e9a5a'))
    elif N.startswith('ham'):
        a,b=dict(hamteal=('0f4f5c','1f7f8a'),hamwhite=('d9d2c2','f1ecdf'),hamdark=('27303c','8a4b3b'))[N];c=ramp(noise(scale(24,.6),2,2),(.35,a),(.65,b))
    elif N.startswith('img:'):c=img('in/'+N[4:]+'.png')
    elif N in('paint','ceil','sheet','trim','cer','white2'):c=srgb(plain[N])
    elif N=='splitb':c=mix(brick(u,.6,.3,.006,'b5b1a4','aeaa9c','97937f'),ramp(noise(u,14,6),(.3,'d6d6d6'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='brickw':c=mix(brick(u,.5,.07,.004,'a4583a','93492f','7a3b26'),ramp(noise(u,10),(.3,'d0d0d0'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='lam':c=mix(brick(u,3.6,.115,.0015,'a5998b','5f5953','4a443f',.43),ramp(noise(scale(1.2,22),3,7),(.3,'b9aea4'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='plankt':c=mix(brick(u,3.,.14,.0015,'7a4522','603216','2c170b'),ramp(noise(scale(1.3,24),3,7),(.3,'a08c80'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='tilew':c=mix(brick(u,.6,.6,.004,'dcdbd8','d4d3d0','8f8d8a',.33),ramp(noise(u,3,6),(.3,'ececec'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='tileb':c=mix(brick(u,1.2,.4,.003,'c4b8a8','b7aa99','8d8274',.33),ramp(noise(scale(1,5),3,7),(.3,'d9d3cc'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='bathf':c=mix(brick(u,.45,.45,.004,'4a3a32','41322b','8b7f76',0),ramp(noise(u,5,6),(.3,'c0b8b0'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='bathw':c=mix(brick(u,.6,.3,.004,'6d4f3d','5c4131','b5a99c',0),ramp(noise(scale(1.5,12),3,6),(.3,'b8aca2'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='bathg':c=mix(brick(u,.6,.3,.004,'5d5b59','54524f','a7a29b',0),ramp(noise(u,4,6),(.3,'cfcfcf'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='splitg':c=mix(brick(u,.45,.22,.006,*(('b9bbb4','b1b3ac','96988f') if SC=='104' else ('9aa4a6','929c9f','7d8789'))),ramp(noise(u,14,6),(.3,'d0d0d0'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='strip2':c=brick(u,.25,.03,.002,'3d3c3b','9c9a96','2a2a2a',.37)
    elif N=='woodp':c=ramp(noise(scale(26,1.3),3,7),(.3,'8f8072'),(.7,'bdae9d'))
    elif N=='marm':c=ramp(noise(scale(1.3,2.2),2.2,9),(.44,'f0eeea'),(.495,'aeb0b2'),(.55,'f0eeea'))
    elif N=='mural':c=img('mural_tex.png')
    elif N=='green mural':c=img('gm_tex.png')
    elif N in('glassblue','curtain'):
        f=noise(scale(7,.35),2.2,3);c=mix(ramp(f,(.3,'0c1630'),(.52,'1c315c'),(.75,'3a5684')),ramp(noise(scale(1,1),1.2,1),(.3,'8a94a6'),(.7,'ffffff')),1.,'MULTIPLY')
        if N=='curtain':c=ramp(f,(.28,'152546'),(.5,'35507f'),(.72,'6d86a8'))
    elif N=='glassdark':c=ramp(noise(scale(1.4,.7),1.5,2),(.35,'14171c'),(.7,'333c47'))
    elif N in('dirt',):c=mix(ramp(noise(u,.35,8),(.3,'b39a75'),(.7,'d2bd98')),ramp(noise(u,14,4),(.3,'d6d0c6'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='lawn':c=mix(ramp(noise(u,.5,8),(.32,'86894f'),(.5,'66823f'),(.72,'839c52')),ramp(noise(u,30,4),(.3,'a8b29a'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='gravel':c=ramp(noise(u,38,2),(.35,'a38f78'),(.65,'ead9c2'))
    elif N=='sidewalk':c=mix(brick(u,1.0,1.0,.012,'bfbab0','c8c3b9','938f87',0),ramp(noise(u,8,6),(.3,'dedede'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='farlawn':c=ramp(noise(u,.06,6),(.35,'7d8b4a'),(.65,'a59a6c'))
    elif N=='field':c=ramp(noise(u,.05,8),(.35,'8a9150'),(.65,'b3a06a'))
    elif N=='terracotta':c=mix(brick(u,.22,.38,.03,'c0633c','ad5532','7f3d26',0),ramp(noise(u,2),(.3,'d0d0d0'),(.7,'ffffff')),1.,'MULTIPLY')
    elif N=='redroof':c=ramp(noise(u,1),(.3,'a92f35'),(.7,'c23f44'))
    else:print('no mat',N);c=srgb('ff00ff')
    if isinstance(c,tuple):bs.inputs[0].default_value=c
    else:L(c,bs.inputs[0])
    if N in FL and N not in('trunk','hedgecore'):
        tr=bl(nt,'ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=tuple(min(1,x*k) for x,k in zip(srgb(FL[N])[:3],(1.25,1.25,.6)))+(1,);mx=bl(nt,'ShaderNodeMixShader');mx.inputs[0].default_value=.38;L(bs.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);L(mx.outputs[0],out.inputs[0])
    return m
MT={}
def make(name,F):
    V=[];P=[];uv=[];mi=[];ms=[]
    for vs,m,u in F:
        b=len(V);V+=[v[:] for v in vs];P.append(list(range(b,b+len(vs))));uv+=u
        if m not in ms:ms.append(m)
        mi.append(ms.index(m))
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],P);w=me.uv_layers.new(name='w');w.data.foreach_set('uv',np.array(uv,np.float32).ravel())
    for m in ms:
        if m not in MT:MT[m]=mat(m)
        me.materials.append(MT[m])
    me.polygons.foreach_set('material_index',mi);me.update();o=bpy.data.objects.new(name,me);S.collection.objects.link(o);return o
O={k:make(k,G[k]) for k in('arch','leaf','ground','far') if G[k]}
sun=bpy.data.lights.new('sun','SUN');sun.energy=4.6;sun.angle=.012;sun.color=(1,.93,.82);so=bpy.data.objects.new('sun',sun);S.collection.objects.link(so)
SD=Vector(env.SUN[0] if SC else (.62,-.72,.95)).normalized();so.rotation_euler=SD.to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');b.inputs[0].default_value=(.50,.68,1,1);b.inputs[1].default_value=1.05
if SC:
    for i,(x,y,p,s) in enumerate(kit.LAMP):
        l=bpy.data.lights.new('l','AREA');l.energy=24*p;l.size=s;l.color=(1,.95,.87);o=bpy.data.objects.new('l',l);o.location=(x,y,kit.H-.03);S.collection.objects.link(o)
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.max_bounces=5;S.cycles.diffuse_bounces=4;S.render.threads_mode='AUTO'
def cam(c,W,H,out,spp=16):
    f,px,py,pz,ya,pi_,ro=c
    fw=Vector((math.cos(ya)*math.cos(pi_),math.sin(ya)*math.cos(pi_),math.sin(pi_)));r=Vector((math.sin(ya),-math.cos(ya),0));u=r.cross(fw);r2=math.cos(ro)*r+math.sin(ro)*u;u2=-math.sin(ro)*r+math.cos(ro)*u
    cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);S.collection.objects.link(co);m=Matrix((r2,u2,-fw)).transposed().to_4x4();m.translation=(px,py,pz);co.matrix_world=m
    cd.sensor_width=36;cd.lens=36*f*1000/W;cd.clip_end=500;S.camera=co;S.render.resolution_x=W;S.render.resolution_y=H;S.cycles.samples=spp;S.cycles.use_denoising=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=-.1
    try:S.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    S.render.filepath=out;S.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
if __name__=='__main__' and 'prev' in sys.argv:
    J=json.load(open('cal.json'))
    look=lambda p,t,f=.8:[f,*p,math.atan2(t[1]-p[1],t[0]-p[0]),math.atan2(t[2]-p[2],math.hypot(t[0]-p[0],t[1]-p[1])),0]
    V=dict(A=(J['A'],1249,900),B=(J['B'],1024,768),T1=(look((2.2,9.4,8.0),(9.5,3.2,7.0),.62),1000,700),T2=(look((8.6,7.3,7.95),(6.5,1.5,7.2),.55),1000,700),R=(look((30,30,16),(8,8,4),1.0),1000,700))
    for k in sys.argv[2].split(','):cam(*V[k],f'p_{k}.jpg')

if __name__=='__main__' and 'in' in sys.argv:
    look=lambda p,t,f=.62:[f,*p,math.atan2(t[1]-p[1],t[0]-p[0]),math.atan2(t[2]-p[2],math.hypot(t[0]-p[0],t[1]-p[1])),0]
    S.view_settings.exposure=.9
    for i,j in enumerate(sys.argv[2:]):
        v=[float(q) for q in j.split(',')];cam(look(v[:3],v[3:6],v[6] if len(v)>6 else .62),600,450,f'r{SC}_{i}.jpg',int(os.environ.get('SPP','24')));S.view_settings.exposure=.9
