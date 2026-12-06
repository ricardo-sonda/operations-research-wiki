"""Independent exact check of small instances by dynamic programming (no MILP solver). Needs numpy.

State: stations visited, last station, bikes on board, bikes delivered -> shortest distance.
Driving time is taken as 2 min per km.   Usage: python check_dp.py gira_2019-01-09.dat"""
import sys,re,numpy as np
def rd(p):
    t=re.sub(r"//.*","",open(p).read()); return {k:eval(v) for k,v in re.findall(r"(\w+)\s*=\s*([^;]+);",t)}
def run(D,Q=None,T=None):
    Q=Q or D['Q'];T=T or D['T'];n=D['n'];gap=[b-g for b,g in zip(D['b'],D['g'])];d=D['d'];sg=D['sigma']
    M=min(sum(max(x,0) for x in gap),sum(max(-x,0) for x in gap))
    L={};best={0:(0,())}
    for j in range(n):
        a=np.full((Q+1,M+1),np.inf)
        for q in range(1,min(gap[j],Q)+1): a[q,0]=d[0][j+1]
        if gap[j]>0: L[1<<j,j]=a
    for k in range(1,n+1):
        N={}
        for (S,i),a in L.items():
            for m in range(M+1):
                v=a[0,m]+d[i+1][0]
                if v<1e9 and v*2+sg*k<=T+.5 and v<best.get(m,(1e9,))[0]: best[m]=(v,k)
            for j in range(n):
                if S>>j&1: continue
                z=N.setdefault((S|1<<j,j),np.full((Q+1,M+1),np.inf)); D1=d[i+1][j+1]
                if gap[j]>0:
                    for q in range(1,min(gap[j],Q)+1): np.minimum(z[q:],a[:Q+1-q]+D1,out=z[q:])
                else:
                    for q in range(1,min(-gap[j],Q,M)+1): np.minimum(z[:Q+1-q,q:],a[q:,:M+1-q]+D1,out=z[:Q+1-q,q:])
        L=N
    tot=sum(map(abs,gap)); return [(tot-2*m,round(float(best[m][0]),2),best[m][1]) for m in sorted(best,reverse=True)]
D=rd(sys.argv[1])
r=run(D)
f=[];lo=1e9
for x in r:
    if x[1]<lo: f.append(x);lo=x[1]
print('frontier (missed, km, stops):',f)
if D['n']==10:
    for kw in (dict(Q=5),dict(Q=15),dict(T=180),dict(T=150),dict(T=120),dict(T=210)): print(kw,run(D,**kw)[0])
