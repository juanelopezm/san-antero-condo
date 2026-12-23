import numpy as np,json,sys,os
from PIL import Image
import bpy
SC=os.environ.get('SCENE');PX=SC+'_' if SC else ''
if SC:import units as house,kit
else:import house
O='/home/user/san-antero-condo/assets/3d/'
def srgb(x):return np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
def tone(x,e=1.12):
    # soft shoulder that keeps sunlit white walls bright without burning them
    x=x*e;l=(x@np.array([.2126,.7152,.0722],np.float32))[...,None];t=lambda v:np.where(v<.55,v,.55+.45*(1-np.exp(-(v-.55)/.45)));a=t(x);b=x*(t(l)/np.maximum(l,1e-5))
    return srgb(np.clip(.65*a+.35*b,0,1))
def fill(L,a):
    # spread the light a little past each island, so neighbours never bleed in at the seams
    from scipy.ndimage import distance_transform_edt
    ix=distance_transform_edt(~a,return_distances=False,return_indices=True);return L[ix[0],ix[1]]
def den(L,sz):
    if SC:
        import cv2,pyoidn
        L=fill(L,L.max(-1)>1e-4);L=np.clip(pyoidn.denoise(np.ascontiguousarray(L.astype(np.float32)),filter_type='RTLightmap'),0,12)
        L=.75*(L/.75)**.86;return np.maximum(cv2.resize(L,(sz,sz),interpolation=cv2.INTER_LINEAR),0)
    L=1.6*(np.clip(L,0,6)/1.6)**.80  # open up the shade, as a phone camera does
    import cv2
    v=np.sqrt(np.clip(L,0,6)/6);u=(v*65535).astype(np.uint16);out=[]
    for c in range(3):out.append(cv2.fastNlMeansDenoising(u[...,c],[900. if L.shape[0]>1024 else 400.],None,5,13,cv2.NORM_L1))
    v=np.stack(out,-1).astype(np.float32)/65535;return cv2.resize(v*v*6,(sz,sz),interpolation=cv2.INTER_LINEAR)
def unblack(k,l):
    # faces that got no light at all (their back was baked): give them open shade
    import cv2
    d=np.load(f'{PX}m_{k}.npz');N=l.shape[0];l=l.copy();n=0
    for s,c in zip(d['ls'],d['lt']):
        q=d['uv'][s:s+c]*N;m=q.mean(0);P=[m]+[m*.4+v*.6 for v in q];L=[l[min(N-1,int(a[1])),min(N-1,int(a[0]))].max() for a in P]
        if max(L)<.02:cv2.polylines(l,[np.round(q).astype(np.int32)],True,(.42,.45,.5),5);cv2.fillPoly(l,[np.round(q).astype(np.int32)],(.42,.45,.5));n+=1
    print('relit',k,n);return l
def tex(k,out,half=None,q=80):
    c=np.load(PX+k+'_c.npy').astype(np.float32)[...,:3];l=np.load(PX+k+'_l.npy').astype(np.float32)[...,:3];l=unblack(k,l)
    if SC and k=='arch':m=l.mean(-1);g=.66/np.percentile(m[m>.01],62);print('gain',g);l=l*g
    im=tone(c*den(l,c.shape[0]))
    # float images from Blender start at the bottom row; v is flipped the same way below
    im=Image.fromarray((np.clip(im,0,1)*255+.5).astype(np.uint8)[::-1]);im.save(O+out,quality=q,method=6)
    if half:im.resize((im.width*3//4 if SC else im.width//2,)*2,Image.LANCZOS).save(O+half,quality=q+2,method=6)
    im.save(k+'_full.png') if 0 else None
which=sys.argv[1:]
if 'arch' in which:tex('arch',*((SC+'-luz.webp',SC+'-luz-m.webp',76) if SC else ('casa-luz.webp','casa-luz-m.webp',78)))
if 'rest' in which and SC:tex('ground',SC+'-suelo.webp',q=70)
elif 'rest' in which:tex('ground','suelo.webp',q=74);tex('far','lejos.webp',q=74)
if 'tmp' in which:
    im=Image.fromarray((np.clip(tone(np.load('arch_c.npy').astype(np.float32)[...,:3]),0,1)*255).astype(np.uint8)[::-1]).resize((2048,2048));im.save(O+'casa-luz.webp',quality=60);im.save(O+'casa-luz-m.webp',quality=60)
if 'mesh' in which:
    H=[];B=bytearray()
    def put(a):
        while len(B)%4:B.append(0)
        o=len(B);B.extend(a.tobytes());return o
    def mesh(name,p,ls,lt,uv=None,c=None,flag=None):
        if (np.array(lt)==3).all():
            ix=np.concatenate([[a,a+1,a+2] for a in ls]);P=p[ix];lo=P.min(0);sz=P.max(0)-lo;q=np.zeros((len(ix),4),np.uint16);q[:,:3]=np.round((P-lo)/sz*65535)
            H.append(dict(name=name,nv=len(ix),tri=1,lo=[round(float(x),5) for x in lo],sz=[round(float(x),5) for x in sz],pos=put(q),col=put(np.c_[(np.clip(tone(c[ix][:,:3]),0,1)*255).astype(np.uint8),np.full(len(ix),255,np.uint8)])));print(name,len(ix)//3);return
        ix=[];fl=[]
        for i,(s,n) in enumerate(zip(ls,lt)):
            for k in range(1,n-1,2):
                ix+=[s,s+k,s+k+1,s+min(k+2,n-1)];fl.append(0 if flag is None else flag[i])
        ix=np.array(ix);P=p[ix];lo=P.min(0);sz=np.maximum(P.max(0)-lo,1e-4);q=np.zeros((len(ix),4),np.uint16);q[:,:3]=np.round((P-lo)/sz*65535);q[:,3]=np.repeat(np.array(fl)*65535,4)
        h=dict(name=name,nv=len(ix),lo=[round(float(x),5) for x in lo],sz=[round(float(x),5) for x in sz],pos=put(q))
        if uv is not None:u=uv[ix].copy();u[:,1]=1-u[:,1];h['uv']=put(np.round(np.clip(u,0,1)*65535).astype(np.uint16))
        if c is not None:h['col']=put(np.c_[(np.clip(tone(c[ix][:,:3]),0,1)*255).astype(np.uint8),np.full(len(ix),255,np.uint8)])
        H.append(h);print(name,len(ix)//4)
    for k in(('arch','ground') if SC else ('arch','ground','far')):
        d=np.load(f'{PX}m_{k}.npz');g=np.isin(d['ms'],['glassblue','glassdark','curtain']);mesh(k,d['p'],d['ls'],d['lt'],uv=d['uv'],flag=g[d['mi']].astype(int))
    d=np.load(PX+'m_leaf.npz');k=d['lt']==3;mesh('leaf',d['p'],d['ls'][~k],d['lt'][~k],c=d['c']);mesh('leaf3',d['p'],d['ls'][k],d['lt'][k],c=d['c'])
    for k in('water','pane'):
        F=house.G[k];p=[];ls=[];lt=[]
        for vs,_,_ in F:ls.append(len(p));lt.append(len(vs));p+=[v[:] for v in vs]
        mesh(k,np.array(p,np.float32),ls,lt) if p else None
    j=json.dumps(dict(meshes=H,**(dict(walk=dict(rooms=kit.ROOM,block=kit.BLOCK)) if SC else {})),separators=(',',':')).encode();j+=b' '*((-len(j))%4);open(O+(SC or 'casa')+'.bin','wb').write(len(j).to_bytes(4,'little')+j+bytes(B))
