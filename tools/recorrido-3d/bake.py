import sys,time;sys.argv=['x']
from build import *
T=time.time();t=lambda s:print('%5.0fs'%(time.time()-T),s,flush=True)
dg=bpy.context.evaluated_depsgraph_get()
def cull(o):
    import bmesh,random
    from mathutils import Vector
    R=random.Random(1);bv=BVHTree.FromObject(o,dg);bm=bmesh.new();bm.from_mesh(o.data);kill=[]
    for f in bm.faces:
        n=f.normal;vis=False;c=f.calc_center_median()
        if n.length<.5 or f.calc_area()<1e-7:kill.append(f);continue
        P=[c]+[c.lerp(v.co,.93) for v in f.verts]+[c.lerp((f.verts[i].co+f.verts[i-1].co)/2,.9) for i in range(len(f.verts))]
        for p in P:
            for _ in range(5):
                d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()
                if d.dot(n)<.1:d=(d+n*1.2).normalized()
                if bv.ray_cast(p+n*.004,d,.06)[0] is None:vis=True;break
            if vis:break
        if not vis:kill.append(f)
    if SC:
        PT=[]
        for x0,x1,y0,y1 in kit.ROOM:
            nx=max(1,round((x1-x0)/.8));ny=max(1,round((y1-y0)/.8));PT+=[Vector((x0+(x1-x0)*(i+.5)/nx,y0+(y1-y0)*(j+.5)/ny,1.5)) for i in range(nx) for j in range(ny)]
        dead=set(kill);hid=0
        for f in bm.faces:
            if f in dead or f.calc_area()<.05:continue
            n=f.normal;c=f.calc_center_median();ok=False
            for p in [c]+[c.lerp(v.co,q) for v in f.verts for q in(.5,.95)]:
                for e in PT:
                    d=e-p;l=d.length;s=1 if d.dot(n)>0 else -1
                    if bv.ray_cast(p+n*(.004*s),d/l,l)[0] is None:ok=True;break
                if ok:break
            if not ok:kill.append(f);hid+=1
        t(f'never seen {hid}')
    fl=0;dead=set(kill)
    for f in bm.faces:
        if f in dead or SC:continue
        n=f.normal;c=f.calc_center_median();op=[0,0]
        for s in(0,1):
            m=n*(1-2*s)
            for v in [None]+list(f.verts):
                p=c if v is None else c.lerp(v.co,.8)
                for _ in range(14):
                    d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()
                    if d.dot(m)<0:d=-d
                    if bv.ray_cast(p+m*.004,d,60)[0] is None:op[s]+=1
        if op[0]==0 and op[1]>2:f.normal_flip();fl+=1
    t(f'flipped {fl}')
    bmesh.ops.delete(bm,geom=kill,context='FACES');bm.to_mesh(o.data);bm.free();t(f'{o.name} culled {len(kill)} left {len(o.data.polygons)}')
def sel(o):
    for x in bpy.data.objects:x.select_set(False)
    o.select_set(True);bpy.context.view_layer.objects.active=o
def boost(o):
    bpy.ops.object.mode_set(mode='OBJECT');names=[m.name for m in o.data.materials];U=o.data.uv_layers['lm'].data
    for p in o.data.polygons:
        f={'mural':3.2,'slate':1.25,'strip':1.5,'x':1,'travertine':1.2}.get(names[p.material_index],1)
        if names[p.material_index].startswith('img:'):f=2.4
        if f!=1 and names[p.material_index][:3] in('mur','img'):
            for l in p.loop_indices:U[l].uv=(U[l].uv[0]*f,U[l].uv[1]*f)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.uv.select_all(action='SELECT')
def unwrap(o,margin,W=4096):
    sel(o);lm=o.data.uv_layers.new(name='lm');o.data.uv_layers.active=lm;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.remove_doubles(threshold=.0005);bpy.ops.uv.smart_project(angle_limit=.5,island_margin=0,area_weight=0,scale_to_bounds=False)
    bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();boost(o);bpy.ops.uv.pack_islands(rotate=True,margin_method='FRACTION',margin=margin);bpy.ops.object.mode_set(mode='OBJECT')
    a=np.zeros(len(o.data.loops)*2,np.float32);o.data.uv_layers['lm'].data.foreach_get('uv',a);a=a.reshape(-1,2);A=0
    for p in o.data.polygons:
        q=a[p.loop_start:p.loop_start+p.loop_total];A+=abs(np.sum(q[:,0]*np.roll(q[:,1],-1)-q[:,1]*np.roll(q[:,0],-1)))/2
    S_=sum(p.area for p in o.data.polygons);t(f'{o.name} area {S_:.0f}m2 used {A:.2f} density {math.sqrt(A/S_)*W:.0f}px/m')
def bake(o,W,spp,light,out):
    sel(o);im=bpy.data.images.new(out,W,W,float_buffer=True,alpha=True);im.generated_color=(0,0,0,0)
    for m in o.data.materials:
        n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
    o.data.uv_layers.active=o.data.uv_layers['lm'];S.cycles.samples=spp
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'} if light else {'COLOR'},margin=6 if W>2048 else 3,margin_type='EXTEND',use_clear=True)
    a=np.empty(W*W*4,np.float32);im.pixels.foreach_get(a);np.save(out+'.npy',a.reshape(W,W,4).astype(np.float16));bpy.data.images.remove(im);t(out)
PX=SC+'_' if SC else ''
for k,m in(('arch',.0009),('ground',.002),('far',.002)):
    if k not in O:continue
    o=O[k]
    if k=='arch':cull(o)
    unwrap(o,.0018 if SC else m)
K=float(__import__('os').environ.get('Q','1'))
bake(O['arch'],4096,4,False,PX+'arch_c');bake(O['ground'],1024 if SC else 2048,4,False,PX+'ground_c');bake(O['ground'],1024,int(128*K) if not SC else 48,True,PX+'ground_l')
if 'far' in O:bake(O['far'],1024,4,False,'far_c');bake(O['far'],512,int(96*K),True,'far_l')
o=O['leaf'];sel(o);ca=o.data.color_attributes.new(name='c',type='FLOAT_COLOR',domain='CORNER');o.data.color_attributes.active_color=ca;S.cycles.samples=int(64*K)
bpy.ops.object.bake(type='COMBINED',target='VERTEX_COLORS');t('leaf')
a=np.empty(len(o.data.loops)*4,np.float32);ca.data.foreach_get('color',a);a=a.reshape(-1,4)
def dump(o,name,uv=True,col=None):
    me=o.data;co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi)
    ls=np.array([p.loop_start for p in me.polygons]);lt=np.array([p.loop_total for p in me.polygons]);mi=np.array([p.material_index for p in me.polygons]);d=dict(p=co.reshape(-1,3)[vi],ls=ls,lt=lt,mi=mi,ms=np.array([m.name for m in me.materials]))
    if uv:u=np.empty(len(me.loops)*2,np.float32);me.uv_layers['lm'].data.foreach_get('uv',u);d['uv']=u.reshape(-1,2)
    if col is not None:d['c']=col
    np.savez(PX+name,**d)
dump(O['leaf'],'m_leaf',False,a)
for k in('arch','ground','far'):
    if k in O:dump(O[k],'m_'+k)
t('dumped')
bake(O['arch'],2048 if SC else 4096,int((64 if SC else 28)*K),True,PX+'arch_l');t('done')
