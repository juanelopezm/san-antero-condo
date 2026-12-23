import bpy,sys,os,json;u=sys.argv[1];os.environ['SCENE']=u
import units,kit
S=json.load(open('tours.json'))[u];ins=lambda x,y:any(a<=x<=b and c<=y<=d for a,b,c,d in kit.ROOM) and not any(a<x<b and c<y<d for a,b,c,d in kit.BLOCK)
bad=[]
for i,s in enumerate(S):
    if not ins(*s[1][:2]):bad.append(('stop',i,s[1][:2]))
for i in range(len(S)-1):
    P=[S[max(0,i-1)][1],S[i][1],S[i+1][1],S[min(len(S)-1,i+2)][1]];run=[]
    for k in range(41):
        t=k/40;q=[]
        for n in(0,1):
            m1=(P[2][n]-P[0][n])*.32;m2=(P[3][n]-P[1][n])*.32;q.append((2*t**3-3*t*t+1)*P[1][n]+(t**3-2*t*t+t)*m1+(3*t*t-2*t**3)*P[2][n]+(t**3-t*t)*m2)
        if not ins(*q):run.append([round(v,2) for v in q])
    if run:bad.append(('seg',i,i+1,run[0],run[-1],len(run)))
print(u,*bad or ['OK'],sep='\n  ')
