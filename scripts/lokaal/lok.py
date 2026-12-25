"""lokale assen: x langs de straatgevel naar het noordwesten, y het gebouw in (zuidwest), oorsprong = midden straatgevel, z = 0 = maaiveld = NAP + 11,4 m"""
import numpy as np,os
P=os.path.dirname(os.path.abspath(__file__)); a,h=78100,390700; O=np.array((78315.75,390444.615)); EX=np.array((-.542407,.840116)); EY=np.array((-.840116,-.542407)); Z0=11.4; D=np.load(P+'/dsm.npy'); T=np.load(P+'/dtm.npy')
def lok(X,Y): X,Y=np.asarray(X,float)-O[0],np.asarray(Y,float)-O[1]; return X*EX[0]+Y*EX[1],X*EY[0]+Y*EY[1]
def rd(x,y): x,y=np.asarray(x,float),np.asarray(y,float); return O[0]+x*EX[0]+y*EY[0],O[1]+x*EX[1]+y*EY[1]
def _v(A,x,y): X,Y=rd(x,y); i=np.clip(((h-Y)*2).astype(int),0,A.shape[0]-1); j=np.clip(((X-a)*2).astype(int),0,A.shape[1]-1); return A[i,j]
def H(x,y): return _v(D,x,y)
def HT(x,y): return _v(T,x,y)
