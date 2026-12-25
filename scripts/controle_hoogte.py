"""Vergelijkt het dak van het model met de laserhoogte (AHN, lokaal/dsm.npy). Draaien: python3 controle_hoogte.py"""
import json,os,sys,numpy as np
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/lokaal'); import lok
Z=np.load(R+'/../renders/scene.npz'); meta=json.loads(str(Z['meta'])); g=np.full((900,900),-9.)          # hoogtekaart 0,05 m, x -22..23, y -3..42
for i,(n,k) in enumerate(meta):
    if not n.startswith(('Dak - kap','Pannen','Daken Pannen')) and 'kap' not in n: continue
    v,f=Z['v%d'%i]/1000,Z['f%d'%i]
    for m in Z['m%d'%i]:
        w=v@m[:3,:3].T+m[:3,3]/1000; t=w[f[:,:3]]
        for a,b,c in t:
            n_=max(2,int(max(np.linalg.norm(b-a),np.linalg.norm(c-a))/.04)); 
            if n_>900: n_=900
            s,q=np.meshgrid(np.linspace(0,1,n_),np.linspace(0,1,n_)); o=s+q<=1; p=a+(b-a)*s[o][:,None]+(c-a)*q[o][:,None]; j=((p[:,0]+22)/.05).astype(int); l=((p[:,1]+3)/.05).astype(int); ok=(j>=0)&(j<900)&(l>=0)&(l<900); np.maximum.at(g,(l[ok],j[ok]),p[ok,2])
def vgl(nm,x0,x1,y0,y1):
    x,y=np.meshgrid(np.arange(x0,x1,.5),np.arange(y0,y1,.5)); h=lok.H(x,y)-lok.Z0; m=g[((y+3)/.05).astype(int),((x+22)/.05).astype(int)]; d=(h-m)[(m>0)&np.isfinite(h)]; print('%-28s %4d punten  laser-model mediaan %+.2f m, 80%% tussen %+.2f en %+.2f'%(nm,len(d),np.median(d),*np.percentile(d,(10,90))))
vgl('middenbouw straatzijde',-9.5,9.5,1,7); vgl('middenbouw achterzijde',-9.5,9.5,8,13.5)
for e,n in((-1,'linkervleugel'),(1,'rechtervleugel')):
    for a,b,q in((11.3,14,'binnen'),(15,17.8,'buiten')): vgl(n+' '+q,min(e*a,e*b),max(e*a,e*b),2,14.5)
print('nokken laser: midden %.2f, vleugels %.2f en %.2f; model 16.78 en 17.79'%(*[np.nanmedian(lok.H(x,y))-lok.Z0 for x,y in((np.arange(-7,8,1.),7.35),(-14.5,np.arange(2,14,.5)),(14.5,np.arange(2,14,.5)))],))
