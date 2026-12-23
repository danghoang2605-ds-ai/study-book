A_=np.array
L_=np.linalg
def dt(m): return L_.det(np.array(m,float))
def sv(a,b): return L_.solve(np.array(a,float),np.array(b,float))
def ssq(x): x=np.array(x,float); return float(((x-x.mean())**2).sum())
def ls(x,y):
    x=np.array(x,float);y=np.array(y,float);b=((x-x.mean())*(y-y.mean())).sum()/((x-x.mean())**2).sum();return y.mean()-b*x.mean(),b
def sse(x,y):
    a,b=ls(x,y);return float(((np.array(y)-a-b*np.array(x))**2).sum())
def ev(m): return sorted(L_.eigvals(np.array(m,float)).real)
def oneway(*g):
    al=np.concatenate([np.array(x,float) for x in g]);G=al.mean();tr=sum(len(x)*(np.mean(x)-G)**2 for x in g);e=sum(ssq(x) for x in g);k=len(g);N=len(al);return tr,e,(tr/(k-1))/(e/(N-k))
def rcbd(Y):
    Y=np.array(Y,float);b,k=Y.shape;G=Y.mean();bl=k*((Y.mean(1)-G)**2).sum();tr=b*((Y.mean(0)-G)**2).sum();e=((Y-G)**2).sum()-bl-tr;return bl,tr,e,(tr/(k-1))/(e/((b-1)*(k-1)))
