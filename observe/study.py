"""TRIA Observe 1.0. Deterministic integer decision layer. Python >=3.10."""
import math as M, csv, random, hashlib, sys
from fractions import Fraction as F
from dataclasses import dataclass
from pathlib import Path
from itertools import product
from collections import Counter
out=Path(sys.argv[1] if len(sys.argv)>1 else 'results'); out.mkdir(exist_ok=True)
def save(name,rows):
    with open(out/(name+'.csv'),'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerows(rows)
@dataclass(frozen=True)
class Sensor:
    name:str
    x:tuple
    eps:int
    sigma:int
    cost:int
    def __post_init__(self):
        assert self.eps>=0 and min(self.sigma,self.cost)>0
    def scale(self,k,b=0):
        return Sensor(self.name,tuple(k*t+b for t in self.x),k*self.eps,k*self.sigma,self.cost)
def cut(S,o,y):
    return tuple(i for i in S if abs(o.x[i]-y)<=o.eps)
def worst(S,o):
    return max((len(cut(S,o,o.x[i]-o.eps)) for i in S),default=0)
from functools import lru_cache
@lru_cache(maxsize=4000)
def info(S,o):
    d=max(o.x[i] for i in S)-min(o.x[i] for i in S)
    w=worst(S,o)
    return d,F(d,o.sigma*o.cost),F(len(S)-w,o.cost),w
def choice(S,obs,m):
    if len(S)<2 or not obs:return None
    ws=[info(S,o)[m] for o in obs]
    return obs[ws.index(max(ws))] if max(ws)>0 else None
def name(o):return o.name if o else '-'
def at(S,obs):
    return tuple(name(choice(S,obs,m)) for m in range(3))
toy=[Sensor('x',(30,60,120),3,1,1),Sensor('v',(60,120,240),18,6,2),Sensor('h',(10,20,40),6,2,3)]
toy += [Sensor(s,(a,a,a),3,1,1) for s,a in zip(['theta','omega','period'],[64,120,201])]
tr=(0,1,2);assert at(tr,toy)==('v','x','x')
conv=[toy[0].scale(100),*toy[1:]]
assert at(tr,conv)==('x','x','x')
save('toy',[['unit','name','centres','radius','sigma','cost','raw','scaled','gain_per_cost','W']]+
 [[k,o.name,' '.join(map(str,o.x)),o.eps,o.sigma,o.cost,*info(tr,o)] for k,z in [('base',toy),('x100',conv)] for o in z])
# Uniform-cost row/column example, entire ternary label set.
grid=[Sensor(n,tuple(x),1,1,1) for n,x in [('outlier',[0]*8+[100]),('row',[10*(i//3) for i in range(9)]),('col',[10*(i%3) for i in range(9)])]]
def run(obs,t,mode,noise):
    S=tuple(range(len(obs[0].x))); rem=list(obs); cost=0; path=[]
    while len(S)>1 and rem:
        o=choice(S,rem,mode)
        if o is None:break
        rem.remove(o); cost+=o.cost
        y=o.x[t]+noise[o.name]
        S=cut(S,o,y); path.append(o.name)
        if not S:break
    return ('empty' if not S else 'hold' if len(S)>1 else 'right' if t in S else 'wrong',cost,len(S),'/'.join(path))
modes=['raw','normalized','certified']
save('grid',[['truth','policy','outcome','cost','remaining','path']]+[[t,modes[m],*run(grid,t,m,{o.name:0 for o in grid})] for t,m in product(range(9),range(3))])
assert sum(run(grid,t,2,{o.name:0 for o in grid})[1] for t in range(9))==18
# A synthetic, known initial state, small-angle oscillator. The period
# is a supplied model observable, not inferred from the one snapshot.
world=list(product([490,735,980,1225,1470],[50,75,100,125,150]))
def model(g,L,t):
    f=M.sqrt(g/L); l=L/100
    a=.25*M.cos(f*t); w=-.25*f*M.sin(f*t)
    return tuple(round(10000*z) for z in (a,w,l*M.sin(a),l*(1-M.cos(a)),l*w,2*M.pi/f))
def sensors(t):
    vs=[model(g,L,t) for g,L in world]
    return [Sensor(n,tuple(v[i] for v in vs),3*s,s,c) for i,(n,s,c) in enumerate(zip(
       ['theta','omega','x','h','v','period'],[40,80,30,10,90,65],[1,1,2,2,3,6]))]
# CSV is a portable frozen forward model for exact integer replay.
pred=[['phase_ms','g100','L100','theta','omega','x','h','v','period']]
rows=[['phase_ms','truth','trial','policy','outcome','cost','remaining','path']]
results=[]; rng=random.Random(104729)
units=0; scales=0;checks=0; first=[]
for ms in (0,150,350,500,750,1000,1500,2000):
    obs=sensors(ms/1000); S=tuple(range(25))
    for i,(g,L) in enumerate(world):pred.append([ms,g,L,*[o.x[i] for o in obs]])
    first.append([ms,*at(S,obs),*[worst(S,o) for o in obs]])
    for os in product([1,100],repeat=6):
        alt=[o.scale(k,13) for k,o in zip(os,obs)]
        p,q=at(S,obs),at(S,alt);assert p[1:]==q[1:]
        units+=int(p[0]!=q[0]);scales+=1
    for t,k in product(S,range(41)):
        err={o.name:0 if k==0 else rng.randint(-o.eps,o.eps) for o in obs}
        for m in range(3):
            res=run(obs,t,m,err)
            assert res[0] in ('right','hold')
            rows.append([ms,t,k,modes[m],*res])
save('forecasts',pred);save('runs',rows)
save('first',[['ms',*modes,'Wtheta','Womega','Wx','Wh','Wv','Wperiod'],*first])
summary=[['trial','policy','n','correct','hold','wrong','empty','cost_sum','mean_cost','mean_remaining']]
for trial in ['zero','bounded']:
    for m in modes:
        rr=[r for r in rows[1:] if r[3]==m and (r[2]==0)==(trial=='zero')]
        h=Counter(r[4] for r in rr)
        summary.append([trial,m,len(rr),*[h[a] for a in ['right','hold','wrong','empty']],sum(r[5] for r in rr),round(sum(r[5] for r in rr)/len(rr),6),round(sum(r[6] for r in rr)/len(rr),6)])
save('summary',summary)
# Endpoint check vs independent enumeration on all 5^4 centres, 3 radii.
for centres in product(range(-2,3),repeat=4):
    for e in range(3):
        o=Sensor('test',centres,e,1,1)
        assert worst(range(4),o)==max(len(cut(range(4),o,y)) for y in range(-4,5))
        checks+=1
print('initial scale/shift trials',scales,'raw choice changes',units,'normalized and certified changes 0')
print('brute force cases',checks)
for r in summary:print(*r)
# Exact discrete decision trees. Candidate predictions are read from the
# rounded model. Each sensor is available at most once for the same state.
from functools import lru_cache
def tree(obs):
    @lru_cache(None)
    def cells(S,j):
        o=obs[j]
        points={o.x[i]-o.eps for i in S}|{o.x[i]+o.eps+1 for i in S}
        states={cut(S,o,y) for y in points}
        return tuple(sorted(states-{()}))
    @lru_cache(None)
    def cost(S,A,mode):
        if len(S)==1:return 0
        if not A:return 10**6
        if mode<3:
            o=choice(S,[obs[j] for j in A],mode)
            if o is None:return 10**6
            tests=[obs.index(o)]
        else:tests=A
        return min(obs[j].cost+max(cost(U,tuple(i for i in A if i!=j),mode)
                         for U in cells(S,j)) for j in tests)
    return [cost(tuple(range(len(obs[0].x))),tuple(range(len(obs))),m) for m in range(4)]
trees=[['ms',*modes,'minimax']]
for ms in (0,150,350,500,750,1000,1500,2000):
    trees.append([ms,*tree(sensors(ms/1000))])
save('trees',trees)
for r in trees:print(*r)
# Stress test with out-of-model data. Same errors across policies.
rng=random.Random(104729)
stress=[]
for ms in (0,150,350,500,750,1000,1500,2000):
    obs=sensors(ms/1000)
    for t,k in product(range(25),range(40)):
        err={o.name:rng.randint(-2*o.eps,2*o.eps) for o in obs}
        stress.append([run(obs,t,m,err)[0] for m in range(3)])
report=[['policy','right','wrong','hold','empty']]
for m in range(3):
    c=Counter(r[m] for r in stress);report.append([modes[m],*[c[k] for k in report[0][1:]]])
for r in report:print(*r)
save('stress',report)
