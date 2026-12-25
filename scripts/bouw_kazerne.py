"""Wilhelminakazerne (1899, J. Scheffer), sinds 1982 muziek- en balletschool, nu Centrum voor de Kunsten (CKB), Burgemeester Stulemeijerlaan 3, Bergen op Zoom - FreeCAD-model van de buitenkant.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = langs de straatgevel naar rechts (noordwest), y = het gebouw in (zuidwest), z = 0 = maaiveld = NAP + 11,4 m. Oorsprong = midden van de straatgevel.
[L] laserhoogte AHN + BAG-omtrek, [F] teruggerekend uit twee gevelfoto's, [K] ansichtkaart ca. 1910, [O] luchtfoto, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Wilhelminakazerne'
for f_ in('gereedschap','bekleding','hulp'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
G1='1 Straatgevel'; G2='2 Zijgevels'; G3='3 Achterzijde'; G4='4 Muren'; G5='5 Daken'; G6='6 Voorterrein'
KN='Kazerne'
# ================================================================ omtrek [L]
XA,XB,XW=18.42,10.6,14.51; YV,YA,YM=-.74,16.88,15.0        # buitenkant vleugel, binnenkant vleugel, nok vleugel; voor- en achterkant vleugel, achterkant middenbouw
vV,vR=(0,.525,13.0),(0,-.53,20.755); sl=.965; vLo,vLi=(sl,0,14+sl*XA),(-sl,0,14+sl*XA-2*sl*XW); vRo,vRi=(-sl,0,vLo[2]),(sl,0,vLi[2]); vDl,vDr=(.95,0,15.8),(-.95,0,15.8); zv=lambda p,q:p[0]*q[0]+p[1]*q[1]+p[2]
massa(KN,[(-XB-.1,0),(XB+.1,0),(XB+.1,YM),(-XB-.1,YM)],12.7,G4,-.4)
for e in(-1,1): massa(KN,[(e*XA,YV),(e*XB,YV),(e*XB,YA),(e*XA,YA)][::e],13.7,G4,-.4)
STEEN.update(rds=(208,208,9,9),rdk=(99.5,99.5,9,9)); TINT['rds']=TINT['rdk']=['rood0','rood1','rood2']; FASE.update(rds=0,rdk=54.25); RR=[(i*60.,(i+1)*60.,('rdk','rds')[i%2]) for i in range(-20,340)]
# ================================================================ vensters: 1x getekend; oorsprong midden onder, y=0 = gevelvlak
def rek(P,y0,y1): return pp(P,y0,y1)
def bp2(w,h,hs): return Polygon([(-w/2,0),(w/2,0)]+[(w/2*math.cos(t),hs+(h-hs)*math.sin(t)) for t in np.linspace(0,math.pi,29)])
def raam(P,lichten,roe,y=95,kd=70,binnen=None):
    """P = kozijnomtrek; lichten = [(x0,x1,z0,z1)]; roe = per licht (kolommen, rijen, wisseldorpel als deel van de hoogte van onder of None)"""
    Q=[sbox(*[l[i] for i in(0,2,1,3)]).intersection(P.buffer(-kd,join_style=2)) for l in lichten]; k=P.difference(shapely.union_all(Q)); r=[('kozijn',comp([rek(k,y,y+110)]+[rek(P.difference(P.buffer(-28,join_style=2)),y-14,y+20)]),'creme')]; s=[]
    for q,l,(m,n,w) in zip(Q,lichten,roe):
        x0,z0,x1,z1=q.bounds; st=[q.difference(q.buffer(-42,join_style=2))]
        if w: zw=z0+(z1-z0)*w; st.append(sbox(x0,zw-26,x1,zw+26).intersection(q))
        dl=[(z0,z1)] if not w else [(z0,zw),(zw,z1)]; nn=[n] if not w else n
        for (a,b),c in zip(dl,nn): st+=[sbox(x0,a+(b-a)*i/c-9,x1,a+(b-a)*i/c+9).intersection(q) for i in range(1,c)]
        st+=[sbox(x0+(x1-x0)*i/m-9,z0,x0+(x1-x0)*i/m+9,z1).intersection(q) for i in range(1,m)]; s.append(rek(shapely.union_all(st),y+48,y+88))
    r+=[('ramen',comp(s),'raamgroen'),('glas',rek(shapely.union_all(Q),y+72,y+75),'glas'),('dagkant',rek(P.buffer(1).difference(P.buffer(-2)),2,y+5),'kerk1'),('kamer',rek(P.buffer(-10),350,356),'nacht')]
    if binnen: r.append(('vitrage',rek(shapely.union_all(Q).intersection(sbox(-9e3,binnen[0],9e3,binnen[1])),y+150,y+153),'gordijn'))
    return r
def soort(ty,w,h):
    a=w/2
    if ty=='D': return raam(sbox(-a,0,a,h),[(-a+75,-58,60,h-75),(58,a-75,60,h-75)],[(2,(3,2),.60)]*2)            # dubbel schuifraam
    if ty=='S': return raam(sbox(-a,0,a,h),[(-a+75,a-75,60,h-75)],[(2,(3,2),.60)])
    if ty=='B': k=(w-150-2*95)/3; x=[-a+75+i*(k+95) for i in range(3)]; zk=h-a-130; return raam(bp2(w,h,h-a),[(q,q+k,60,zk-45) for q in x]+[(q,q+k,zk+45,h) for q in x],[(1,5,None)]*3+[(1,1,None)]*3)     # rondboogvenster met kruiskozijn
    if ty=='b': zk=h-a-70; return raam(bp2(w,h,h-a),[(-a+75,a-75,60,zk-45),(-a+75,a-75,zk+45,h)],[(2,5,None),(2,1,None)])
    if ty=='G': return raam(sbox(-a,0,a,h),[(-a+75,-58,60,h-75),(58,a-75,60,h-75)],[(1,(2,1),.60)]*2,binnen=(60,h*.47))
    if ty=='g': return raam(sbox(-a,0,a,h),[(-a+75,a-75,60,h-75)],[(1,(2,1),.60)],binnen=(60,h*.47))
    if ty=='K': return raam(sbox(-a,0,a,h),[(-a+60,-35,50,h-60),(35,a-60,50,h-60)],[(1,(1,1),.55)]*2)
    if ty=='s': return raam(sbox(-a,0,a,h),[(-a+45,a-45,45,h-45)],[(1,(2,1),.60)],kd=40)
    if ty=='P':                                  # dubbele deur met bovenlicht
        zk=2700; r=raam(sbox(-a,0,a,h),[(-a+80,-50,zk+90,h-75),(50,a-80,zk+90,h-75),(-a+80,a-80,-9,zk)],[(1,1,None),(1,1,None),(1,1,None)]); d=box(-a+85,a-85,150,200,20,zk-8); b=a-85; gt=[sbox(min(e*150,e*(b-130)),850,max(e*150,e*(b-130)),zk-140) for e in(-1,1)]
        return [r[0],('ramen',r[1][1].common(box(-a,a,0,900,zk+40,h)),'raamgroen'),('glas',comp([rek(q,170,174) for q in gt]+[r[2][1].common(box(-a,a,0,900,zk+40,h))]),'glas'),r[3],r[4],('deuren',d.cut([rek(q,100,300) for q in gt]+[box(-4,4,140,158,0,zk)]).fuse([rek(q.difference(q.buffer(-35,join_style=2)),140,205) for q in gt]+[box(q.bounds[0],q.bounds[2],155,195,1880,1920) for q in gt]),'deurgroen'),('vitrage',comp([rek(q.intersection(sbox(-9e3,0,9e3,1880)),176,179) for q in gt]),'gordijn'),('kruk',comp([buis((60,150,1050),(60,95,1050),11),buis((60,98,1050),(180,98,1050),11)]),'staal'),('stoep',box(-a-90,a+90,-420,90,-160,-10),'hardsteen')]
RM={}; STN={}; WND=[]
def gatpoly(ty,u,z,w,h): return shapely.affinity.translate(bp2(w,h,h-w/2) if ty in'Bb' else sbox(-w/2,0,w/2,h),u,z)
def segring(w,z0,pijl,d,n):                       # ontlastingsboog van koppen boven een latei
    r=((w/2)**2+pijl**2)/(2*pijl); a=math.asin(w/2/r); c=z0+pijl-r; q=[]
    for i in range(n): t0,t1=[-a+2*a*k/n for k in(i,i+1)]; e=4/r; q.append(Polygon([(R_*math.sin(t),c+R_*math.cos(t)) for R_,t in((r,t0+e),(r,t1-e),(r+d,t1-e),(r+d,t0+e))]))
    return q
def boogring(w,zs,d,n): return [Polygon([(R_*math.cos(t),zs+R_*math.sin(t)) for R_,t in((w/2+3,t0+.012),(w/2+d,t0+.009),(w/2+d,t1-.009),(w/2+3,t1-.012))]) for t0,t1 in[(math.pi*i/n,math.pi*(i+1)/n) for i in range(n)]]
def wand(A,B,z0,z1,ops,groep,P=None,vrij=(),banden=(),fries=(),lat=True,massa_=True,m=None):
    """gevelvlak met vensters ops=[(u,z,b,h,type)] in m (u vanaf A). vrij: vlakken zonder baksteen; banden: rode lagen (u0,z0,u1,z1); fries: rood siermetselwerk met donkere vierkantjes"""
    M,L,_=vlak(A,B); P=P if P is not None else sbox(0,z0*1000,L,z1*1000); g=[]
    for u,z,w,h,ty in ops:
        u,z,w,h=[round(q*1000) for q in(u,z,w,h)]; q=gatpoly(ty,u,z,w,h); g.append(q); GAT.setdefault(m or KN,[]).append(_tr(pp(q,-300,345),M)); RM.setdefault((groep,ty,w,h),[]).append(M*schuif(u,0,z))
        if not lat: continue
        if ty in'Bb': n=round(math.pi*(w/2+100)/72); rg=boogring(w,h-w/2,245,n); STN.setdefault((groep,ty,w,h),[]).append(M*schuif(u,0,z)); g.append(shapely.affinity.translate(shapely.union_all([Polygon([((w/2+250)*math.cos(t),h-w/2+(w/2+250)*math.sin(t)) for t in np.linspace(0,math.pi,40)])]),u,z))
        elif ty!='P' or lat: STN.setdefault((groep,'L',w,h),[]).append(M*schuif(u,0,z)); g.append(sbox(u-w/2-(120 if w>500 else 70),z+h,u+w/2+(120 if w>500 else 70),z+h+200))
        if ty in'DS' or (ty in'Gg' and h>1500): STN.setdefault((groep,'O',w,h),[]).append(M*schuif(u,0,z)); g.append(shapely.affinity.translate(shapely.union_all(segring(w+120,h+215,70 if w<1000 else 130,205,3)).convex_hull,u,z))
    fr=[]
    for a,b,c in fries:                           # (u0, z, u1): band van vier lagen met om de 270 mm een donker vierkantje
        a,b,c=a*1000,b*1000,c*1000; f=sbox(a,b,c,b+240); n=max(1,int((c-a-90)/270)); x0=(a+c)/2-(n-1)*135; vk=[sbox(x0+i*270-55,b+62,x0+i*270+55,b+178) for i in range(n)]; fr.append(f); bekleed(assen(M),f.difference(shapely.union_all(vk).buffer(5,join_style=2)),RR,groep); WND.append((groep,M,vk))
    for a,b,c,d in banden: f=sbox(a*1000,b*1000,c*1000,d*1000).difference(shapely.union_all(g) if g else Polygon()); bekleed(assen(M),f,RR,groep); fr.append(f)
    P=P.difference(shapely.union_all(g+fr+list(vrij)) if g or fr or vrij else Polygon()); bekleed(assen(M),P,RB('bak'),groep); return M,L
TINT['bak']=['kerk0','kerk1','kerk2']; TINT['bk2']=TINT['kop']=TINT['bak']
# ================================================================ 1. straatgevel [F]
Z2,H2,Z1,ZG,HG=9.35,2.18,5.37,1.02,2.68; zk=XB
def as3(c,ty2,ty1): return []
o=[]; c=XB                                         # u = x + XB
for x,w in((-1.96,1.48),(0,1.58),(1.96,1.48)): o+=[(c+x,Z2,w,H2,'D'),(c+x,Z1,w,2.36+w/2,'B'),(c+x,.12,w,3.72,'P')]
for e in(-1,1):
    for x,w,t2,t1,t0 in((5.44,.82,'S','b','g'),(7.05,1.46,'D','B','G'),(8.66,.82,'S','b','g')): o+=[(c+e*x,Z2,w,H2,t2),(c+e*x,Z1,w,2.36+(w/2 if w>1 else .33),t1),(c+e*x,ZG,w,HG,t0)]
fr=[(3.22,4.86),(9.25,10.45)]; F=[(c+min(e*a,e*b),z,c+max(e*a,e*b)) for e in(-1,1) for a,b in fr for z in(3.58,7.55,11.42)]
F=[(a+(.0),z,b) for a,z,b in F]; DKG=(c-1.33,12.05,c+1.33,14.1)
WL=[(0,9.15,2*c,9.29),(0,5.12,2*c,5.31),(0,.84,2*c,1.0)]; vw=[sbox(*[1000*v for v in w]) for w in WL]
bd=[(0,9.29,2*c,9.35),(0,5.31,2*c,5.37)]; MV,LV=wand((-XB,0),(XB,0),0,12.95,o,G1,fries=F,banden=bd+[(0,12.36,c-1.42,12.66),(c+1.42,12.36,2*c,12.66)],vrij=vw+[sbox(0,12170,(c-1.42)*1000,12360),sbox((c+1.42)*1000,12170,2*c*1000,12360)],P=sbox(0,-50,LV_ if False else 2*c*1000,12950).difference(sbox((c-1.33)*1000,12600,(c+1.33)*1000,13000)))
kz=[]                                             # hardstenen aanzet- en tussenblokken van de middenpartij
for x0,x1 in((-2.98,-2.74),(-1.18,-.83),(.83,1.18),(2.74,2.98)): kz+=[box(x0*1000,x1*1000,-22,60,11220,11530),box(x0*1000,x1*1000,-22,60,9350,9500),box(x0*1000,x1*1000,-22,60,3560,3840),box(x0*1000,x1*1000,-22,60,7520,7940),box(x0*1000,x1*1000,-22,60,5370,5480)]
kz+=[box(-3100,3100,-26,60,11528,11738),box(-3100,3100,-26,60,3838,4035)]
for e in(-1,1):
    for x0,x1 in((4.75,5.02),(5.87,6.31),(7.80,8.24),(9.08,9.36)): kz+=[box(min(e*x0,e*x1)*1000,max(e*x0,e*x1)*1000,-22,60,7760,7930)]
zet('Middenbouw - hardstenen blokken en lateien',comp(kz),G1,'hardsteen')
prf=lambda z0,z1,d:[(d,z0+.02),(d+.0,z1-.05),(d-.03,z1-.01),(-.02,z1),(-.02,z0-.03),(d-.02,z0)]
OMT=[(-XA,YA),(-XA,YV),(-XB,YV),(-XB,0),(XB,0),(XB,YV),(XA,YV),(XA,YA)]
for z0,z1,d in((9.15,9.29,.085),(5.12,5.31,.085),(.84,1.0,.06)): zet('Waterlijst op %.1f m'%z0,omloop(prf(z0,z1,d),OMT) if z0>1 else omloop(prf(z0,z1,d),OMT).cut(comp([box((x-w/2)*1000,(x+w/2)*1000,-1000,300,500,1500) for x,w in((-1.96,1.48),(0,1.58),(1.96,1.48),(-XA+(XA-XB)/2+2.2,1.28))])),G1,'hardsteen')
ONB=[]
for a,b in((OMT[i],OMT[i+1]) for i in range(7)): pass
from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
_lt=shapely.union_all([]); 
for q in TextPath((0,0),'Centrum voor de Kunsten',size=100,prop=FontProperties(fname=ROOT+'/scripts/lettertype/DejaVuSerifCondensed-Bold.ttf')).to_polygons(): _lt=_lt.symmetric_difference(Polygon(q).buffer(0))
_b=_lt.bounds; _lt=shapely.affinity.translate(shapely.affinity.scale(_lt,5640/(_b[2]-_b[0]),385/(_b[3]-_b[1]),origin=(_b[0],_b[1])),30-2820-_b[0],4490-_b[1]); zet('Letters Centrum voor de Kunsten',pp(_lt,-62,-22),G1,'wit'); zet('Letters - afstandhouders',comp([buis((x,-24,4650),(x,10,4650),8) for x in range(-2700,2800,300)]),G1,'staal')
MM=lambda *u:[schuif(q*1000,0,0) for q in u]
la=comp([box(-70,70,-12,5,3900,4040),buis((0,-10,3980),(0,-160,3980),12),Part.makeCone(30,120,70,V(0,-160,3930)),Part.makeCylinder(120,14,V(0,-160,3916)),Part.makeCone(85,110,-0 or 1,V(0,-160,3700)),Part.makeCylinder(60,12,V(0,-160,3650))]+[buis((85*math.cos(t),-160+85*math.sin(t),3655),(112*math.cos(t),-160+112*math.sin(t),3918),6) for t in np.arange(0,6.2,math.pi/3)]); reeks('Lantaarn bij de deuren',la,MM(-1.0,1.0),G1,'zwart'); reeks('Lantaarn - glas',Part.makeCone(82,108,255,V(0,-160,3660)),MM(-1.0,1.0),G1,'lamp')
log('middengevel')
# vleugels voor en achter: drie assen, tuitgevel met drie vensters [F]
HB=(XA-XB)/2; ZK=14.55; RS_=.985; HS,HN=1.02,.60; zr=lambda h:ZK+(HB-h)*RS_; SIL=[(HB,ZK),(HS,zr(HS)),(HS,17.86),(HN,17.86),(HN,18.96)]
def tuit(nm,M,uc,groep,sil,d=.36,kn=.24,dik=.09,tand=True,stap=True):
    """hardstenen afdekking, tanden, schouderstukken en topstuk van een tuitgevel; sil = rechterhelft (m), van kniestuk tot top"""
    q=[];(h0,z0),(h1,z1)=sil[:2]; hn=sil[-1][0]; zt=sil[-1][1]; zs=sil[2][1]; t=math.atan2(z1-z0,h0-h1); n_=(math.sin(t),math.cos(t)); D=d*1000
    for e in(-1,1):
        f=lambda a,z:(uc*1000+e*a*1000,z*1000); a=(h0+.10,z0-.10); b=(h1,z1); q.append(pp(Polygon([f(*a),f(*b),f(b[0]+n_[0]*dik,b[1]+n_[1]*dik),f(a[0]+n_[0]*dik,a[1]+n_[1]*dik)]),-70,D+50))
        q.append(pp(Polygon([f(h0-.42,z0+.32),f(h0+.02,z0-.10),f(h0+.22,z0-.10),f(h0+.27,z0-.05),f(h0+.27,z0+.02),f(h0+.10,z0+.06)]),-85,D+60))
        for i,(w,h) in enumerate(((.20,.22),(.13,.22),(.07,.24),(.02,.26))): q.append(box(*sorted((uc*1000+e*(h0-.34)*1000,uc*1000+e*(h0+w)*1000)),-30-w*150,D,(z0-.10-sum((.22,.22,.24,.26)[:i+1]))*1000,(z0-.10-sum((.22,.22,.24,.26)[:i]))*1000-6))
        if tand:
            m=int((z1-z0-.35)/.40)
            for i in range(m): zz=z0+.34+i*.40; hh=h0-(zz-z0)/math.tan(t); q.append(pp(Polygon([f(hh+.0,zz),f(hh-.36,zz),f(hh-.36,zz+.16),f(hh-.16/math.tan(t),zz+.16)]),-16,30))
        if stap: q.append(box(*sorted((uc*1000+e*(hn-.02)*1000,uc*1000+e*(h1+.08)*1000)),-75,D+55,zs*1000-30,zs*1000+70)); q.append(box(*sorted((uc*1000+e*(h1-.20)*1000,uc*1000+e*(h1+.02)*1000)),-22,D,(z1-.32)*1000,zs*1000-30)); q.append(box(*sorted((uc*1000+e*(hn-.17)*1000,uc*1000+e*(hn+.012)*1000)),-20,D+10,zs*1000+70,zt*1000-300))
    q+=[box((uc-hn-.03)*1000,(uc+hn+.03)*1000,-32,D+20,zt*1000-300,zt*1000),box((uc-hn-.10)*1000,(uc+hn+.10)*1000,-85,D+75,zt*1000,zt*1000+75),box((uc-hn-.05)*1000,(uc+hn+.05)*1000,-50,D+45,zt*1000+75,zt*1000+120)]; zet(nm,_tr(comp(q),M),groep,'hardsteen')
def tuitpoly(uc,sil,zb): return Polygon([((uc+h)*1000,z*1000) for h,z in [(sil[0][0],zb)]+sil]+[((uc-h)*1000,z*1000) for h,z in [(sil[0][0],zb)]+sil][::-1])
def vleugel(nm,A,B,groep,deur=None,achter=False,weg=()):
    o=[]
    for i,u in enumerate((-2.2,0,2.2)):
        if i in weg: continue
        o+=[(HB+u,Z2,1.28,H2-.02,'D'),(HB+u,Z1,1.28,3.17,'B'),(HB+u,.12 if deur==i else ZG,1.28,3.66 if deur==i else HG,'P' if deur==i else 'G')]
    o+=[(HB,13.28,1.28,2.12,'D'),(HB-1.92,13.28,.37,1.38,'s'),(HB+1.92,13.28,.37,1.38,'s')]; z=[(0,9.15,9,9.29),(0,5.12,9,5.31),(0,.84,9,1.0),(0,13.06,9,13.26)]; P=tuitpoly(HB,SIL,-.05)
    fz=[(0.06,12.74,2*HB-.06)]+[(a,7.55,b) for a,b in((.08,.62),(2*HB-.62,2*HB-.08))]
    M,L=wand(A,B,0,0,o,groep,P=P,vrij=[sbox(-10,1000*a,9e3,1000*b) for _,a,_,b in z],banden=[(0,9.29,2*HB,9.35),(0,5.31,2*HB,5.37),(0,13.0,2*HB,13.06)],fries=fz)
    s=pp(tuitpoly(HB,[(h-.0,z_) for h,z_ in SIL],13.5),2,355); s.transformShape(M); MAS[KN][1].append(s); tuit(nm+' - tuitgevel, hardsteen',M,HB,groep,SIL)
    k=[box(0,L,-40,40,13060,13260)]
    for u in(-2.2,0,2.2):
        if (-2.2,0,2.2).index(u) in weg: continue
        for e in(-1,1): x=(HB+u+e*.79)*1000; k.append(box(x-130,x+130,-22,40,7760,7930))
    zet(nm+' - hardstenen banden',_tr(comp(k),M),groep,'hardsteen'); a_=assen(M); Pb=tuitpoly(HB,SIL,14.2); o_,u_,v_,n_=a_; bekleed((o_-n_*360,u_*-1,v_,n_*-1),shapely.affinity.scale(Pb,-1,1,origin=(0,0)).difference(Polygon([(-(HB+h)*1000,z*1000) for h,z in((HB,14.0),(0,17.78),(-HB,14.0),(-HB,10),(HB,10))])),RB('bak'),groep)
    for h,s_ in((HN,1),(-HN,-1)): bekleed((o_+u_*((HB+h)*1000)-(n_*360 if s_<0 else n_*0),n_*(-s_),v_,u_*s_),sbox(0,17900,360,18960),RB('bak'),groep)
    return M,L
MW1,LW=vleugel('Linkervleugel voor',(-XA,YV),(-XB,YV),G1,deur=2); MW2,_=vleugel('Rechtervleugel voor',(XB,YV),(XA,YV),G1)
for A,B in(((-XB,YV),(-XB,0)),((XB,0),(XB,YV))): wand(A,B,-.05,13.95,[],G1,vrij=[sbox(-10,1000*a,9e3,1000*b) for a,b in((9.15,9.29),(5.12,5.31),(.84,1.0))],fries=[(.05,11.42,.69),(.05,7.55,.69),(.05,3.58,.69)],banden=[(0,9.29,.74,9.35),(0,5.31,.74,5.37)])
for e in(-1,1):                                   # stuk zijmuur van de vleugels boven het dak van de middenbouw
    A,B=((-XB,0),(-XB,1.9)) if e<0 else ((XB,1.9),(XB,0)); P=Polygon([(0,12950),(0,13950),(1900,13950)]) if e<0 else Polygon([(0,13950),(1900,13950),(1900,12950)]); wand(A,B,0,0,[],G1,P=P)
massa(KN,[(-XA+.3,YV+.3),(-XB,YV+.3),(-XB,2.2),(-XA+.3,2.2)],13.95,G4,13.0); massa(KN,[(XB,YV+.3),(XA-.3,YV+.3),(XA-.3,2.2),(XB,2.2)],13.95,G4,13.0); log('vleugels voor')
# dakkapel met tuitgevel in het midden [F]
DS_=[(1.33,14.62),(.46,15.70),(.46,15.72),(.44,15.72),(.44,16.45)]; Pd=tuitpoly(XB,DS_,12.55); ns=shapely.affinity.translate(bp2(1250,1950,1330),XB*1000,12600); GD='Dakkapel'
Pd=Pd.difference(sbox((XB-1.33)*1000,12000,(XB+1.33)*1000,12600)); g=ns.union(shapely.affinity.translate(Polygon([(870*math.cos(t),1330+870*math.sin(t)) for t in np.linspace(0,math.pi,40)]),XB*1000,12600).intersection(Pd)); bekleed(assen(MV),Pd.difference(g),RB('bak'),G1)
s=pp(tuitpoly(XB,DS_,12.6),2,330); s.transformShape(MV); MAS[GD]=[G1,[s,prisma([mm(p) for p in[(-1.33,.02),(1.33,.02),(1.33,2.4),(-1.33,2.4)]],12600,14150)]]; GAT[GD]=[_tr(pp(ns,-300,140),MV),_tr(box(XB*1000-490,XB*1000+490,-300,420,12600,13660),MV)]
reeks('Dakkapel - boogstenen',comp([pp(q,-10,60) for q in boogring(1250,1330,245,30)]),[MV*schuif(XB*1000,0,12600)],G1,'kerk1'); bekleed(assen(MV*schuif(0,140,0)),ns.difference(sbox((XB-.62)*1000,12600,(XB+.62)*1000,13840)).union(sbox((XB-.62)*1000,12600,(XB-.49)*1000,13660)).union(sbox((XB+.49)*1000,12600,(XB+.62)*1000,13660)),RB('bak'),G1); RM.setdefault((G1,'K',980,1060),[]).append(MV*schuif(XB*1000,135,12600)); zet('Dakkapel - latei en dorpel',comp([box(-600,600,100,200,13660,13840),box(-660,660,-55,200,12520,12600)]),G1,'hardsteen')
tuit('Dakkapel - tuitgevel, hardsteen',MV,XB,G1,DS_,d=.33,tand=True,dik=.08,stap=False)
for e in(-1,1): A,B=((1.33,0),(1.33,2.15)) if e>0 else ((-1.33,2.15),(-1.33,0)); P=Polygon([(0,13000),(0,14120),(2150,14120)]) if e>0 else Polygon([(0,14120),(2150,14120),(2150,13000)]); wand(A,B,0,0,[],G1,P=P,m=GD)
bl=[]                                             # borstwering met hardstenen stijltjes naast de dakkapel
for e in(-1,1): X=lambda a,b:sorted((e*a*1000,e*b*1000)); bl+=[box(*X(.66,1.42),-270,40,12830,12960),box(*X(.68,1.40),-230,40,12170,12250)]+[box(*X(a,a+.13),-235,-110,12250,12830) for a in(.70,1.25)]+[Part.makeSphere(75,V(e*(a+.065)*1000,-170,12540)) for a in(.70,1.25)]
zet('Borstwering naast de dakkapel',comp(bl),G1,'hardsteen'); bekleed((V(-1420,-60,0),V(1,0,0),V(0,0,1),V(0,-1,0)),sbox(20,12250,760,12830),RR,G1); bekleed((V(660,-60,0),V(1,0,0),V(0,0,1),V(0,-1,0)),sbox(0,12250,740,12830),RR,G1); zet('Borstwering - kern',comp([box(e*1040-370,e*1040+370,-60,30,12250,12830) for e in(-1,1)]),G1,'bakvoeg'); log('dakkapel')
# ================================================================ kroonlijst: tandlijst, rode band, consoles, goot [F]
KL='Kroonlijst en goten'
tnd=comp([box(-29,29,-55,10,0,95)]); ck=comp([profiel([(-150,-60),(-210,20),(-210,130),(10,130),(10,-560),(-40,-560),(-60,-500),(-60,-230),(-130,-190)],-78,78)]); cc=comp([profiel([(-130,0),(-170,40),(-170,160),(10,160),(10,-60),(-60,-60)],-55,55)])
def kroon(nm,M,us,dz,groep,groot,L):
    """us = [(u0,u1)] in m; dz = hoogte t.o.v. de straatgevel; groot = plaatsen van de grote consoles"""
    d=[]; dt=[]; kl=[]; lt=[]
    for a,b in us:
        n=round((b-a)/.115); dt+=[M*schuif((a+(b-a)*(i+.5)/n)*1000,0,(12.185+dz)*1000) for i in range(n)]; d+=[profiel([(-75,12280),(-82,12300),(-82,12345),(-20,12362),(10,12362),(10,12280)],a*1000,b*1000),profiel([(-45,12660),(-52,12675),(-52,12700),(10,12720),(10,12660)],a*1000,b*1000)]; lt.append(box(a*1000,b*1000,-6,30,12170,12290))
    g=sorted(groot);
    for a,b in zip(g,g[1:]):
        if b-a<2.6: kl+=[M*schuif((a+(b-a)*i/4)*1000,0,(12.77+dz)*1000) for i in(1,2,3)]
    zet(nm+' - lijstwerk',_tr(comp(d),M*schuif(0,0,dz*1000)),groep+'/'+KL,'zwt1'); zet(nm+' - vulling',_tr(comp(lt),M*schuif(0,0,dz*1000)),groep+'/'+KL,'bakvoeg'); reeks(nm+' - tandlijst',tnd,dt,groep+'/'+KL,'zwt1'); reeks(nm+' - console groot',ck,[M*schuif(u*1000,0,(12.80+dz)*1000) for u in g],groep+'/'+KL,'hardsteen'); reeks(nm+' - console klein',cc,kl,groep+'/'+KL,'hardsteen')
gt=lambda x0,x1,z:comp([profiel([(-400,z+20),(-400,z+170),(-385,z+170),(-385,z+35),(-205,z+35),(-205,z+95),(20,z+95),(20,z)],x0,x1),box(x0,x1,-395,20,z-22,z+4)])
gr=[3.0,4.83,6.66,8.49,10.3]; kroon('Straatgevel',MV,[(0,XB-1.42),(XB+1.42,2*XB)],0,G1,[XB+e*g for e in(-1,1) for g in gr],LV); zet('Goot straatgevel',_tr(comp([gt(0,(XB-1.36)*1000,12930),gt((XB+1.36)*1000,2*XB*1000,12930)]),MV),G1+'/'+KL,'gootgroen')
# ================================================================ 2. zijgevels: zes assen [K]; rechterzijde gelijk aangenomen
UZ=[2.2,5.38,7.65,9.95,12.22,15.42]; LZ=YA-YV
def zijde(nm,A,B,om_):
    us=[LZ-u for u in UZ] if om_ else UZ; o=[]
    for i,u in enumerate(us): j=i if not om_ else i; o+=[(u,Z2,1.36,H2-.02,'D'),(u,Z1,1.28,3.17,'B')]
    for u0,u in zip(UZ,us): o.append((u,2.55,1.28,1.15,'K') if u0 in(7.65,9.95,12.22) else (u,ZG,1.28,HG,'G'))
    M,L=wand(A,B,-.05,13.95,o,G2,vrij=[sbox(-10,1000*a,9e4,1000*b) for a,b in((9.15,9.29),(5.12,5.31),(.84,1.0),(13.17,13.36))],banden=[(0,9.29,LZ,9.35),(0,5.31,LZ,5.37),(0,13.36,LZ,13.66)],fries=[(a,11.42,b) for a,b in((.15,1.35),(3.05,4.5),(LZ-4.5,LZ-3.05),(LZ-1.35,LZ-.15))]+[(a,7.55,b) for a,b in((.15,1.2),(3.3,4.4),(LZ-4.4,LZ-3.3),(LZ-1.2,LZ-.15))])
    zet(nm+' - hardstenen aanzetblokken',_tr(comp([box((u+e*.79)*1000-130,(u+e*.79)*1000+130,-22,40,7760,7930) for u in us for e in(-1,1)]),M),G2,'hardsteen'); n=9; kroon(nm,M,[(0,LZ)],1.0,G2,[.35+(LZ-.7)*i/n for i in range(n+1)],L); zet('Goot '+nm.lower(),_tr(gt(0,L,13930),M),G2+'/'+KL,'gootgroen'); return M,L
ME1,_=zijde('Linkerzijgevel',(-XA,YA),(-XA,YV),True); ME2,_=zijde('Rechterzijgevel',(XA,YV),(XA,YA),False); log('zijgevels')
# ================================================================ 3. achterzijde [O]: vleugels als voor, middenbouw met stalen galerij, trap en liftblok
MA1,_=vleugel('Rechtervleugel achter',(XA,YA),(XB,YA),G3); MA2,_=vleugel('Linkervleugel achter',(-XB,YA),(-XA,YA),G3,weg=(0,));
for e in(-1,1): A,B=((XB,YA),(XB,YM)) if e>0 else ((-XB,YM),(-XB,YA)); wand(A,B,-.05,13.95,[],G3)
us=[1.6+(2*XB-3.2)*i/7 for i in range(8)]; o=[]
for u in us: o+=[(u,Z2,1.36,H2-.02,'D'),(u,Z1,1.28,3.17,'B'),(u,ZG,1.28,HG,'G')]
MH,LH=wand((XB,YM),(-XB,YM),-.05,12.75,o,G3); zet('Waterlijsten achterzijde',_tr(comp([box(0,LH,-70,20,z*1000,z*1000+140) for z in(9.15,5.14,.84)]),MH),G3,'hardsteen')
SG='/Stalen galerij en trap'; X0,X1,Y1=-6.15,XB-.05,16.72; st=[]; kol=[X0+(X1-X0)*i/6 for i in range(7)]
for x in kol: st.append(box(x*1000-50,x*1000+50,Y1*1000-100,Y1*1000,0,12750))
for z in(5.12,9.15): st+=[box(X0*1000,X1*1000,Y1*1000-90,Y1*1000,z*1000-230,z*1000-30),box(X0*1000,X1*1000,YM*1000,Y1*1000,z*1000-60,z*1000)]+[box(x*1000-40,x*1000+40,YM*1000,Y1*1000,z*1000-200,z*1000-60) for x in kol]
zet('Galerij - staalwerk en vloeren',comp(st),G3+SG,'staallicht'); bal=[]; gl=[]
for z in(5.12,9.15): bal+=[buis((X0*1000,Y1*1000-20,(z+1.05)*1000),(X1*1000,Y1*1000-20,(z+1.05)*1000),24)]+[buis((x*1000,Y1*1000-20,z*1000),(x*1000,Y1*1000-20,(z+1.05)*1000),16) for x in np.arange(X0+.6,X1,1.35)]; gl.append(box(X0*1000,X1*1000,Y1*1000-26,Y1*1000-16,z*1000+80,z*1000+980))
zet('Galerij - balustrades',comp(bal),G3+SG,'staallicht'); zet('Galerij - glas balustrades',comp(gl),G3+SG,'glaslicht')
gk=lambda x:[(YM*1000+40,12880),(YM*1000+40,12895),((Y1+.25)*1000,12605),((Y1+.25)*1000,12590)]; zet('Galerij - glasdak',profiel(gk(0),-XB*1000+20,X1*1000),G3+SG,'glaslicht'); zet('Galerij - glasroeden',comp([staaf((x*1000,YM*1000+40,12910),(x*1000,(Y1+.25)*1000,12620),45,60) for x in np.arange(-XB+.1,X1,1.0)]+[box(-XB*1000+20,X1*1000,(Y1+.2)*1000,(Y1+.3)*1000,12520,12640)]),G3+SG,'staallicht')
tr=[]; tl=[]; Ya,Yb=16.95,18.05                     # steektrappen tussen de galerijvloeren, in een open stalen frame [O], indeling aangenomen
for k,(z0,z1) in enumerate(((0,5.12),(5.12,9.15))):
    n=round((z1-z0)/.18); xa,xb=(-2.7,3.5) if k==0 else (3.5,-1.6); y0_=(Ya if k==0 else Ya)
    for i in range(n): x=xa+(xb-xa)*(i+.5)/n; tr.append(box(x*1000-150,x*1000+150,y0_*1000,Yb*1000,(z0+(z1-z0)*(i+1)/n)*1000-40,(z0+(z1-z0)*(i+1)/n)*1000))
    for y in(y0_,Yb): tl+=[staaf((xa*1000,y*1000,z0*1000+20),(xb*1000,y*1000,z1*1000-60),45,230),staaf((xa*1000,y*1000,z0*1000+1050),(xb*1000,y*1000,z1*1000+950),40,40)]+[buis(((xa+(xb-xa)*t)*1000,y*1000,(z0+(z1-z0)*t)*1000),((xa+(xb-xa)*t)*1000,y*1000,(z0+(z1-z0)*t)*1000+1000),13) for t in np.linspace(0,1,15)]
for x in(-3.15,.4,3.95): tl+=[box(x*1000-55,x*1000+55,y*1000-55,y*1000+55,0,10600) for y in(Yb+.1,)]
tl+=[box(-3200,4000,Yb*1000+50,Yb*1000+150,z*1000-150,z*1000) for z in(5.12,9.15,10.6)]+[box(x*1000-50,x*1000+50,Y1*1000,Yb*1000+100,z*1000-150,z*1000) for x in(-3.15,3.95) for z in(5.12,9.15,10.6)]
dk=[box(3450,3950,Y1*1000,Yb*1000+50,5060,5120),box(-3150,-1600,Y1*1000,Yb*1000+50,9090,9150)]; zet('Buitentrap - treden en bordessen',comp(tr+dk),G3+SG,'staaldonker'); zet('Buitentrap - staalwerk',comp(tl),G3+SG,'staallicht')
hk=[box(x*1000-22,x*1000+22,18150,18194,0,2300) for x in np.arange(3.95,10.9,1.15)]+[box(3950,10700,18160,18185,z,z+35) for z in(80,1150,2265)]+[box(x*1000-6,x*1000+6,18166,18178,80,2290) for x in np.arange(4.05,10.7,.13)]+[box(10680,10704,16900,18190,z,z+35) for z in(80,2265)]; zet('Fietsenhek',comp(hk),G3+SG,'staallicht')
LB=[(-13.51,16.7),(-7.8,16.7),(-7.8,21.2),(-11.02,21.2),(-11.02,19.72),(-13.51,19.72)]; bl_=prisma([mm(p) for p in LB[::-1]],-300,12150); zet('Liftblok (jonger)',bl_,G3+'/Liftblok','paneel'); zet('Liftblok - dakrand',prisma([mm(p) for p in list(Polygon(LB).buffer(.06,join_style=2).exterior.coords)[:-1]],12150,12330),G3+'/Liftblok','zinkdonker')
nd=[]
for a,b in zip(LB,LB[1:]+LB[:1]):
    if a[1]<16.8 and b[1]<16.8: continue
    M_,L_,_=vlak(b,a) if False else vlak(a,b); n=max(1,round(L_/1000)); nd+=[_tr(comp([box(L_*i/n-5,L_*i/n+5,-3,4,0,12150) for i in range(n+1)]+[box(0,L_,-3,4,z,z+10) for z in range(1350,12100,1350)]),M_)]
zet('Liftblok - naden van de gevelpanelen',comp(nd),G3+'/Liftblok','staaldonker'); MLb,LLb,_=vlak((-7.8,16.7),(-7.8,21.2)); zet('Liftblok - ramen',_tr(comp([box(300,1100,-12,20,z,z+2300) for z in(300,5400,9400)]),MLb),G3+'/Liftblok','glaslicht'); zet('Liftblok - deur',_tr(box(1500,2600,-15,20,0,2300),MLb),G3+'/Liftblok','staaldonker'); log('achterzijde')
# ================================================================ vensters plaatsen
NMT=dict(D='Dubbel schuifraam',S='Schuifraam',B='Rondboogvenster',b='Rondboogvenster smal',G='Venster begane grond',g='Venster begane grond smal',K='Klein venster',s='Smal zoldervenster',P='Deur met bovenlicht')
for (g,ty,w,h),mt in RM.items():
    for dn,s,kl in soort(ty,w,h): reeks('%s %dx%d %s - %s'%(NMT[ty],w/10,h/10,g[0],dn),s,mt,g+'/Vensters',kl)
for (g,ty,w,h),mt in STN.items():
    if ty in'Bb':
        e=.33*1000 if ty=='b' and False else w/2; reeks('Boogstenen %dx%d %s'%(w/10,h/10,g[0]),comp([pp(q,-11,40) for q in boogring(w,h-w/2,245,round(math.pi*(w/2+120)/72))]),mt,g+'/Vensters','boogdonker')
    elif ty=='L':
        u=120 if w>500 else 70; reeks('Latei %dx%d %s'%(w/10,h/10,g[0]),comp([pp(Polygon([(-w/2-u,h+200),(-w/2-u,h),(-w/2+10,h),(-w/2+90,h-22),(-90,h-22),(-50,h),(50,h),(90,h-22),(w/2-90,h-22),(w/2-10,h),(w/2+u,h),(w/2+u,h+200)]) if w>900 else sbox(-w/2-u,h,w/2+u,h+200),-24,90),box(-w/2-40,w/2+40,-75,95,-65,0)]),mt,g+'/Vensters','hardsteen')
    else: reeks('Ontlastingsboog %dx%d %s'%(w/10,h/10,g[0]),comp([pp(q,-10,40) for q in segring(w+120,h+215,70 if w<1000 else 130,205,round((w+120)/72))]),mt,g+'/Vensters','kerk1')
vk={}
for g,M,q in WND: vk.setdefault(g,[]).extend(M*schuif((p.bounds[0]+p.bounds[2])/2,0,p.bounds[1]) for p in q)
for g,mt in vk.items(): reeks('Siermetselwerk - donker vierkant %s'%g[0],box(-54,54,-3,10,0,116),mt,g,'kerk2d')
log('vensters')
# ================================================================ 5. daken [L]
rh=lambda a,b,c,d:sbox(a,c,b,d); DL=[(rh(-XW,XW,-.22,YM+.12).difference(rh(-1.40,1.40,-.3,.36)),(vV,vR),12.95),(rh(-XA-.22,-XB+.22,YV+.36,YA-.36),(vLo,vLi),13.9),(rh(XB-.22,XA+.22,YV+.36,YA-.36),(vRo,vRi),13.9),(rh(-1.5,1.5,.33,6.),(vDl,vDr),14.1)]; DS=[]
muur=shapely.union_all([rh(-XB,XB,0,YM),rh(-XA,-XB,YV,YA),rh(XB,XA,YV,YA)])
for i,(g,v,zr_) in enumerate(DL):
    for p in v:
        r=g
        for q in v:
            if q is not p: r=r.intersection(hv(p,q))
        z=r
        for j,(g2,v2,_) in enumerate(DL):
            if j==i: continue
            bo=g2
            for q in v2: bo=bo.intersection(hv(p,(q[0],q[1],q[2]-1e-4)))
            z=z.difference(bo)
        n=V(-p[0],-p[1],1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); w=n.cross(u)
        for k in getattr(z,'geoms',[z]):
            if k.geom_type!='Polygon' or k.area<.05: continue
            H3=lambda c:[V(x*1000,y*1000,zv(p,(x,y))*1000) for x,y in c]; Q=H3(k.exterior.coords); o=min(Q,key=lambda q:q.z); pl2=lambda c:[((q-o).dot(u),(q-o).dot(w)) for q in c]; golf((o,u,w,n),Polygon(pl2(Q),[pl2(H3(h.coords)) for h in k.interiors]).buffer(0),G5+'/Pannen')
            for d in shapely.constrained_delaunay_triangles(k).geoms:
                c=list(shapely.geometry.polygon.orient(d).exterior.coords)[:3]
                if d.area<.002: continue
                hi=[(x*1000,y*1000,zv(p,(x,y))*1000-4) for x,y in c]; lo=[(x,y,zz-130) for x,y,zz in hi]; DS.append(veelvlak([lo,hi]+[[lo[m_],lo[(m_+1)%3],hi[(m_+1)%3]] for m_ in range(3)]+[[lo[m_],hi[(m_+1)%3],hi[m_]] for m_ in range(3)]))
zet('Dak - kap',comp(DS),G5,'pan'); n1=sn(vV,vR,vLi); n2=sn(vV,vR,vRi); dn=sn(vDl,vDr,vV); lij=[(n1,n2),((-XW,YV+.36,zv(vLo,(-XW,0))),(-XW,YA-.36,zv(vLo,(-XW,0)))),((XW,YV+.36,zv(vRo,(XW,0))),(XW,YA-.36,zv(vRo,(XW,0)))),((0,.34,15.8),dn)]
zet('Vorsten',comp(sum([vorst(a,b) for a,b in lij],[])),G5,'pan1'); kg=[]
for e,vi in((-1,vLi),(1,vRi)): kg+=[buis(mm(n1 if e<0 else n2),mm(laag(vV,vi,n1 if e<0 else n2,13.1)),55),buis(mm(n1 if e<0 else n2),mm(laag(vR,vi,n1 if e<0 else n2,13.0)),55)]
for vd in(vDl,vDr): kg.append(buis(mm(dn),mm(laag(vV,vd,dn,14.42)),40))
zet('Kilgoten',comp(kg),G5,'lood'); log('daken')
# dakramen, schoorstenen en ventilatoren [O][L]
def opdak(p,x,y): n=V(-p[0],-p[1],1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); w=n.cross(u); return App.Matrix(u.x,-w.x,n.x,x*1000,u.y,-w.y,n.y,y*1000,u.z,-w.z,n.z,zv(p,(x,y))*1000,0,0,0,1)
mr=[opdak(vLo,-16.75,y) for y in(5.3,7.55,9.8,12.05)]+[opdak(vRo,16.75,y) for y in(5.3,7.55,9.8,12.05)]; reeks('Dakraam - kozijn',box(-470,470,-650,650,10,115).cut(box(-385,385,-560,560,-50,200)),mr,G5+'/Dakramen','zwart'); reeks('Dakraam - glas',box(-390,390,-565,565,80,86),mr,G5+'/Dakramen','glaslicht')
sc=comp([box(-300,300,-260,260,-900,700),box(-230,230,-190,190,700,1650),box(-290,290,-250,250,1650,1690),box(-250,250,-210,210,1690,1720)]); reeks('Schoorsteen met zinken mantel',sc,[schuif(-13.95e3,3.3e3,17.25e3),schuif(13.9e3,4.75e3,17.2e3)],G5+'/Schoorstenen','zink')
vn=draai([(330,-500),(330,250),(420,270),(430,330),(460,480),(400,640),(240,740),(0,770)]); vn=comp([vn,box(-420,420,-420,420,-600,60)]); reeks('Dakventilator',vn,[schuif(x*1000,y*1000,zv(vR,(x,y))*1000+250) for x,y in((-8.0,9.3),(11.5,8.4))],G5+'/Schoorstenen','staallicht')
reeks('Ontluchtingspijp',comp([Part.makeCylinder(75,900,V(0,0,-300)),Part.makeCylinder(110,30,V(0,0,600)),Part.makeCone(120,30,90,V(0,0,650))]),[schuif(x*1000,y*1000,zv(p,(x,y))*1000) for x,y,p in((-9.6,6.0,vV),(-7.6,13.7,vR),(12.3,11.8,vRi),(12.9,12.9,vRi),(13.6,12.4,vRi),(12.0,13.6,vRi))],G5+'/Schoorstenen','zink')
rp=[]                                             # regenpijpen
for x in(-3.08,3.08,-XB+.18,XB-.18): rp+=[buis((x*1000,-80,60),(x*1000,-80,12450),45),buis((x*1000,-80,12450),(x*1000,-280,12920),45)]+[Part.makeCylinder(56,90,V(x*1000,-80,z)) for z in range(1500,12400,1900)]+[box(x*1000-14,x*1000+14,-80,5,z+20,z+50) for z in range(1500,12400,1900)]
for M_,L_ in((ME1,LZ),(ME2,LZ)): rp+=[_tr(comp([buis((u*1000,-80,60),(u*1000,-80,13450),45),buis((u*1000,-80,13450),(u*1000,-280,13920),45)]+[Part.makeCylinder(56,90,V(u*1000,-80,z)) for z in range(1500,13400,1900)]),M_) for u in(3.75,LZ-3.75)]
zet('Regenpijpen',comp(rp),G1+'/'+KL,'gootgroen')
# ================================================================ 6. voorterrein [F][O]
def vl(nm,P,z0,z1,kl): zet(nm,comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,z0*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(z1-z0)*1000)) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>.05]),G6,kl)
YH=-5.4; vl('Voorplein - klinkers',rh(-26,26,YH,24).difference(muur.buffer(-.1)),-.5,-.02,'klinker'); vl('Stoep',rh(-40,40,-8.4,YH),-.5,-.03,'trottoir'); vl('Fietspad',rh(-40,40,-11.0,-8.55),-.5,-.03,'fietspad'); vl('Trottoirband',rh(-40,40,-8.55,-8.4).union(rh(-40,40,-11.12,-11.0)),-.5,.0,'hardsteen'); vl('Rijbaan',rh(-40,40,-17.4,-11.12),-.5,-.1,'asfalt'); vl('Trottoirband overzijde',rh(-40,40,-17.55,-17.4),-.5,.02,'hardsteen'); vl('Plantsoen overzijde',rh(-40,40,-32,-17.55),-.5,.03,'gras')
HK='/Hek op muurtje'; XH=[-18.6+3.72*i for i in range(11)]; Mh,_h,_=vlak((XH[0],YH),(XH[-1],YH)); hl=_h; bekleed(assen(Mh*schuif(0,-150,0)),sbox(0,-50,hl,640),RB('bak'),G6+HK); M2h=vlak((XH[-1],YH+.15),(XH[0],YH+.15))[0]; bekleed(assen(M2h),sbox(0,-50,hl,640),RB('bak'),G6+HK); zet('Hekmuur - kern',_tr(box(0,hl,-140,140,-300,640),Mh),G6+HK,'bakvoeg'); zet('Hekmuur - rollaag',_tr(comp([box(x+4,x+66,-175,175,640,745) for x in np.arange(0,hl,70)]),Mh),G6+HK,'kerk1')
def zuil(x,y,b,d,z0,z1):
    for A,B in(((x-b,y-d),(x+b,y-d)),((x+b,y-d),(x+b,y+d)),((x+b,y+d),(x-b,y+d)),((x-b,y+d),(x-b,y-d))): M,L,_=vlak(A,B); bekleed(assen(M),sbox(0,z0*1000,L,z1*1000),RB('bak'),G6+HK)
    return box((x-b)*1000+10,(x+b)*1000-10,(y-d)*1000+10,(y+d)*1000-10,z0*1000-200,z1*1000)
zet('Hekpijlers - kern',comp([zuil(x,YH,.26,.24,-.05,.82) for x in XH]),G6+HK,'bakvoeg'); reeks('Hekpijler - deksteen',comp([box(-300,300,-280,280,820,890),box(-270,270,-250,250,890,940)]),[schuif(x*1000,YH*1000,0) for x in XH],G6+HK,'hardsteen')
reeks('Hek - stijl',comp([box(-24,24,-24,24,745,2980),Part.makeCone(34,0,130,V(0,0,2980))]),[schuif((a+.93*k)*1000,YH*1000,0) for a in XH[:-1] for k in(1,2,3)],G6+HK,'ijzer'); reeks('Hek - liggers',box(260,3460,-14,14,0,38),[schuif(x*1000,YH*1000,z) for x in XH[:-1] for z in(1140,1720,2760)],G6+HK,'ijzer'); reeks('Hek - spijl',comp([buis((0,0,900),(0,0,2930),8),Part.makeCone(12,0,90,V(0,0,2930))]),[schuif((x+.32+i*.1295)*1000,YH*1000,0) for x in XH[:-1] for i in range(24)],G6+HK,'ijzer')
zet('Inritpijlers - kern',comp([zuil(x,YH,.33,.33,-.05,2.65) for x in(-19.6,-23.6,19.6,23.6)]),G6+HK,'bakvoeg'); zet('Inritpijlers - rode lagen',comp([box((x-.345)*1000,(x+.345)*1000,(YH-.345)*1000,(YH+.345)*1000,z,z+62) for x in(-19.6,-23.6,19.6,23.6) for z in range(330,2600,496)]),G6+HK,'rood0'); reeks('Inritpijler - deksteen',comp([box(-430,430,-430,430,2650,2790),box(-370,370,-370,370,2790,2860)]),[schuif(x*1000,YH*1000,0) for x in(-19.6,-23.6,19.6,23.6)],G6+HK,'hardsteen')
# fietsen voor de deuren zijn aankleding in render.py
for nm,(g,l) in MAS.items(): s=fuse(l); c=GAT.get(nm,[]); zet(nm+' - muren',s.cut(comp(c)) if c else s,g,'bakvoeg')
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate([x for x in l if len(x)] or [np.zeros((0,3,3))]); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding'%BD)
_dub=[(round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])) for i_,(a__,p_) in enumerate(VLK) for b__,r__ in VLK[:i_] for t_ in[invlak(a__,b__,r__)] if t_ is not None and p_.intersection(t_).area>5e4]; log('DUBBEL: %d %s'%(len(_dub),_dub[:9]))
opslaan()
