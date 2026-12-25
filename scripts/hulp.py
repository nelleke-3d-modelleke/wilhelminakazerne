"""Metselverband, golfpannen, dakvereniging en vorsten; overgenomen uit ~/Programming/gouvernement/scripts/bouw_gouvernement.py. Wordt met exec ingelezen na bekleding.py."""
TINT['bak']=['kerk0','kerk1','kerk2']; TINT['bk2']=TINT['kop']=TINT['bak']; TINT['bor']=TINT['bo2']=['borst0','borst1','borst2']
# kruisverband van fijne steen: lagenmaat 60 mm, koppen- en strekkenlagen om en om, strekken verspringen een halve steen
STEEN.update(bak=(208,208,9,9),bk2=(208,208,9,9),kop=(99.5,99.5,9,9),bor=(208,208,9,9),bo2=(99.5,99.5,9,9)); FASE.update(bak=0,bk2=108.5,kop=54.25,bor=0,bo2=54.25)
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
def tekst(t,x,z,h):
    P=Polygon()
    for p in TextPath((0,0),t,size=100,prop=FontProperties(family='DejaVu Sans',weight='bold')).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; k=h/(a[3]-a[1]); P=shapely.affinity.scale(P,k,k,origin=(0,0)); a=P.bounds; return shapely.affinity.translate(P,x-(a[0]+a[2])/2,z-(a[1]+a[3])/2)
RB=lambda kl:[(-1200+i*60.,-1200+(i+1)*60.,(('kop','bak','kop','bk2') if kl=='bak' else ('bo2','bor'))[i%(4 if kl=='bak' else 2)]) for i in range(340)]
def sn(a,b,c): return tuple(np.linalg.solve(np.array([[p[0],p[1],-1] for p in(a,b,c)]),[-p[2] for p in(a,b,c)]))
zv=lambda p,q:p[0]*q[0]+p[1]*q[1]+p[2]
def omloop(pr_,pts):
    """profiel [(uitsprong m, z m)] langs een open lijn, in verstek om de hoeken; buitenkant = rechts van de looprichting"""
    p=[np.array(q,float) for q in pts]; t=[(b-a)/np.linalg.norm(b-a) for a,b in zip(p,p[1:])]; n=[np.array([-q[1],q[0]])*-1 for q in t]; r=[]
    for d,z in pr_:
        l=[]
        for i,q in enumerate(p):
            m=n[0] if i==0 else n[-1] if i==len(p)-1 else (n[i-1]+n[i])/(1+n[i-1]@n[i]); l.append((*((q+m*d)*1000),z*1000))
        r.append(l)
    k=len(pr_); S=[]
    for i in range(len(p)-1): S.append(veelvlak([[r[j][i] for j in range(k)],[r[j][i+1] for j in range(k)][::-1]]+[[r[j][i],r[j][i+1],r[(j+1)%k][i+1],r[(j+1)%k][i]] for j in range(k)]))
    return comp(S)
def golf(as_,P,groep):
    """golfpannen 220 x 300 zichtmaat op een vlak; 6 stroken per pan"""
    O_,U,V_,N=[np.array(tuple(a),float) for a in as_]; B_,R_,K=220.,300.,6; pf=np.array([10,34,46,34,10,0,10.]); x0,y0,x1,y1=P.bounds; shapely.prepare(P); nx,ny=int((x1-x0)/B_)+2,int((y1-y0)/R_)+2
    c,r=np.meshgrid(np.arange(nx),np.arange(ny)); t=rng.integers(0,3,c.shape)
    for k in range(K):
        a=x0-60+c*B_+k*B_/K; b=a+B_/K; v0=y0+r*R_; bx=shapely.box(a,v0,b,v0+R_); vol=shapely.covers(P,bx); half=shapely.intersects(P,bx)&~vol
        W=lambda u,v,h:O_+np.multiply.outer(u,U)+np.multiply.outer(v,V_)+np.multiply.outer(h,N)
        A_,B1,Y=a[vol],b[vol],v0[vol]; o=np.ones_like(A_); q=[W(A_,Y,o*(pf[k]+34)),W(B1,Y,o*(pf[k+1]+34)),W(B1,Y+R_,o*(pf[k+1]+4)),W(A_,Y+R_,o*(pf[k]+4))]; z=[W(A_,Y,o*0),W(B1,Y,o*0)]
        T=np.stack([np.stack(x,1) for x in((q[0],q[1],q[2]),(q[0],q[2],q[3]),(z[0],z[1],q[1]),(z[0],q[1],q[0]))],1)
        for s in range(3): naar_buf((groep,TINT['pan'][s]),T[t[vol]==s].reshape(-1,3,3))
        g,ix=shapely.intersection(bx[half],P),np.flatnonzero(half.ravel()); av,vv,tv=a.ravel(),v0.ravel(),t.ravel()
        for gg,i in zip(g,ix):
            for h in getattr(gg,'geoms',[gg]):
                if h.geom_type!='Polygon' or h.area<60: continue
                for d in shapely.constrained_delaunay_triangles(h).geoms:
                    co=np.array(shapely.geometry.polygon.orient(d).exterior.coords)[:3]; hh=pf[k]+(pf[k+1]-pf[k])*(co[:,0]-av[i])/(B_/K)+30*(1-(co[:,1]-vv[i])/R_)+4; naar_buf((groep,TINT['pan'][tv[i]]),(O_+np.outer(co[:,0],U)+np.outer(co[:,1],V_)+np.outer(hh,N))[None])
def hv(p,q,W=1e3):
    a,b,c=p[0]-q[0],p[1]-q[1],p[2]-q[2]; L=math.hypot(a,b)
    if L<1e-9: return sbox(-W,-W,W,W) if c<=1e-9 else Polygon()
    nx,ny=a/L,b/L; ox,oy=-c/L*nx,-c/L*ny; tx,ty=-ny,nx; return Polygon([(ox+tx*W,oy+ty*W),(ox-tx*W,oy-ty*W),(ox-tx*W-nx*W,oy-ty*W-ny*W),(ox+tx*W-nx*W,oy+ty*W-ny*W)])
def laag(p,q,top,zl):                             # punt op de snijlijn van twee vlakken op hoogte zl
    d=np.cross([p[0],p[1],-1],[q[0],q[1],-1]); d=d/d[2]; return tuple(np.array(top)+d*(zl-top[2]))
def vorst(a,b):
    a,b=V(*mm(a)),V(*mm(b)); L=(b-a).Length; n=max(1,round(L/330)); d=(b-a)*(1/n); s=[]
    for i in range(n): p=a+d*i+V(0,0,-18); s.append(Part.makeCone(112,96,d.Length*1.04,p,d))
    return s
def lijn(l,st):                                   # punten op afstand st langs een lijn, met richting
    L_=shapely.LineString(l); n=max(1,round(L_.length/st)); r=[]
    for i in range(n+1): a,b=L_.interpolate(i/n,normalized=True),L_.interpolate(min(1,i/n+1e-3),normalized=True); a0=a if i<n else L_.interpolate(1-1e-3,normalized=True); r.append((a.x,a.y,math.atan2(b.y-a0.y,b.x-a0.x)))
    return r
