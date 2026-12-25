import numpy as np
from scipy.optimize import least_squares
u=lambda X,Y:(110+X/6.414,Y/6.414); a=lambda X,Y:(X/4,Y/4+80); b=lambda X,Y:(430+X/3.804,60+Y/3.804)
# vensters 2e verdieping: naam -> (uit TL,TR,BL,BR),(zw2 ...)
W={'mid':([(405,550),(605,560),(402,828),(605,832)],[(118,992),(340,945),(30,1400),(258,1370)],b),
'mr':([(655,565),(838,575),(655,835),(845,840)],[(410,935),(640,880),(325,1355),(560,1335)],b),
'r1':([(1118,592),(1212,597),(1122,858),(1222,862)],[(1075,790),(1228,755),(985,1270),(1150,1250)],b),
'r2':([(1272,605),(1440,610),(1280,872),(1452,877)],[(1340,735),(1655,665),(1255,1235),(1585,1195)],b),
'r3':([(1495,612),(1588,618),(1508,877),(1608,882)],[(1785,640),(1985,605),(1705,1180),(1920,1155)],b)}
L={'r3':[(950,1165),(885,1180),(860,1515),(795,1522)],'r2':[(1150,1115),(1015,1145),(1055,1490),(915,1505)],'r1':[(1295,1085),(1215,1105),(1200,1470),(1118,1480)]}  # gespiegeld: TL<->TR
nm=list(W); 
def cam(p,X):
    f,cx,cy,cz,yaw,pit,rol=p; d=np.asarray(X,float)-np.array([cx,cy,cz]); c,s=np.cos(yaw),np.sin(yaw); x=c*d[...,0]-s*d[...,1]; y=s*d[...,0]+c*d[...,1]; z=d[...,2]; c,s=np.cos(pit),np.sin(pit); dep=c*y+s*z; up=-s*y+c*z; c,s=np.cos(rol),np.sin(rol); r,q=c*x-s*up,s*x+c*up; return np.stack([f*r/dep,-f*q/dep],-1)
PU=np.array([200,200.]);PZ=np.array([480,270.])
extra=[] # (camera, punt (x,y,z met None = vrij index), px, gewicht)
EZ=['s2','s2o','kn','top','ks','cr1','cr2','cr3','b1','gb1','door']
def res(v,uitv=False):
    c1,c2=v[:7],v[7:14]; w=v[14:14+10].reshape(5,2); z0,z1=v[24:26]; e=v[26:]; r=[]
    for i,k in enumerate(nm):
        x0,x1=w[i]; P=np.array([(x0,0,z1),(x1,0,z1),(x0,0,z0),(x1,0,z0)]); r.append((cam(c1,P)+PU-np.array([u(*q) for q in W[k][0]]))/.8); r.append((cam(c2,P)+PZ-np.array([W[k][2](*q) for q in W[k][1]]))/1.5)
        if k in L: Q=P*[-1,1,1]; r.append((cam(c2,Q)+PZ-np.array([a(*q) for q in L[k]]))/1.5)
    A=lambda c,pp,P,px,s: r.append((cam(c,np.array(P))+pp-np.array(px))/s)
    zs,zkn,ztop,zspl=e[:4]
    A(c2,PZ,(-10.6,-.74,zs),a(540,1518),1.5); A(c2,PZ,(-18.44,-.74,zs),a(18,1585),4)
    A(c2,PZ,(-14.5,-.74,ztop),a(640,250),3); A(c1,PU,(10.45,-.3,12.88),u(1715,452),1.5); A(c2,PZ,(-10.5,-.3,12.88),a(800,975),2)
    A(c1,PU,(10.6,-.74,zs),u(1860,880),1.5)
    for (px,Y_) in zip(((735,450),(905,555),(1200,735)),e[4:7]): A(c2,PZ,(-14.5,Y_,17.85),a(*px),1.5)
    for (px,X_) in zip(((672,400),(735,525),(798,652)),(e[7],e[8],e[9])): A(c2,PZ,(X_,-.8,17.8-.965*(X_+14.5)+e[10]),a(*px),2)
    for (px,X_) in zip(((165,888),(330,690),(505,462)),(e[11],e[12],e[13])): A(c2,PZ,(X_,-.8,17.8+.965*(X_+14.5)+e[10]),a(*px),2)
    r.append(np.array([(e[10]-.35)/.12,(e[4]+.3)/.3,(e[11]+18.7)/.15,(e[9]+10.4)/.15]))
    r.append(np.array([w[0].sum()/.05,(v[0]-500)/300,(v[7]-900)/600]))
    r.append(np.array([(v[3]-1.6)/.4,(v[10]-1.6)/.4]))
    return np.concatenate([np.ravel(x) for x in r])
v0=np.r_[380,1.,-20,1.6,0,.25,.0, 900,14,-22,1.6,-.5,.35,.1, -1.5,1.5,2.2,4.,5.5,6.3,6.8,8.4,8.9,9.7, 8.2,11, 7.6,14,18.5,5,-.3,2,6,-13.6,-12,-10.4,.35,-18.7,-17,-15.4]
best=None
for y2 in(-.6,):
    for r2 in(-.15,):
        v=v0.copy(); v[11]=y2; v[13]=r2; s=least_squares(res,v,loss='soft_l1',max_nfev=400); 
        if best is None or s.cost<best.cost: best=s
v=best.x; print('kosten',best.cost.round(1),'cam1',v[:7].round(3),'cam2',v[7:14].round(3)); print('vensters x',dict(zip(nm,v[14:24].reshape(5,2).round(2).tolist())),'z',v[24:26].round(2),'extra zs,-,ztop',v[26:].round(2)); r=res(v); print('grootste resten',np.sort(abs(r))[-8:].round(1)); np.save('teruggerekend.npy',v)
