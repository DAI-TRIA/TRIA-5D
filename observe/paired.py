"""Independent paired comparisons for Observe 1.1, pp. 3, 16–18. Standard library."""
import math
from random import Random
from collections import Counter,defaultdict

def initial(r):
    return r.uniform(-2.5,2.5),r.uniform(-2,2)

def predict(state,g=9.8,length=1.):
    a,w=state
    for _ in range(3):
        w-=g/length*math.sin(a)*.05
        a+=w*.05
    return a,w

def features(state):
    a,w=state
    q=math.sin(a)
    energy=.5*w*w+(1-math.cos(a))
    pairs=[(a,[.2,.6,1.2,2]),(w,[.3,.8,1.6,2.5]),(q,[.3,.8]),(math.cos(a),[0])]
    return tuple(int(x>b)-int(x< -b) for x,levels in pairs for b in levels)+(int(energy>1.5)-int(energy<=.5),)

def pairs(r,n):
    for _ in range(n):
        z=initial(r)
        prev=features(z)
        for _ in range(200):
            z=predict(z)
            nxt=features(z)
            yield prev,nxt
            prev=nxt

def trajectories():
    r=Random(42)
    counts=defaultdict(Counter)
    for x,y in pairs(r,300):
        counts[x][y]+=1
    mode={x:max(row,key=row.get) for x,row in counts.items()}
    for stream in [r,Random(123)]:
        test=list(pairs(stream,100))
        assert all(x in mode for x,y in test)
        print("Fixed 12, all fine states known:",format(sum(mode[x]==y for x,y in test)/len(test),'.2%'))

def gravity(rule):
    r=Random(7)
    pool=[8.8,9.3,9.8,10.3,10.8]
    memory=[0.]*5
    total=0.
    for t in range(1,201):
        z=initial(r)
        a,w=predict(z,9.7)
        pred=[predict(z,h) for h in pool]
        total+=abs(pred[memory.index(min(memory))][0]-a)
        # Preserve the two Gaussian draws even at zero noise.
        r.gauss(0,0)
        r.gauss(0,0)
        loss=[abs(x-a)+abs(y-w) for x,y in pred]
        memory=[.9*m+d for m,d in zip(memory,loss)]
        if t%20 or rule=='off':
            continue
        ids=([i for i,d in enumerate(loss) if .01<=d<.1] if rule=='held'
             else sorted(range(len(pool)),key=memory.__getitem__)[:2])
        values=[pool[i] for i in ids]
        if len(values)<2:
            continue
        h=(min(values)+max(values))/2
        if min(abs(v-h) for v in pool)>1e-6:
            pool.append(h)
            memory.append(min(memory))
    print(rule,'mean',round(total/200,9),'choice',pool[memory.index(min(memory))],'added',pool[5:])

def spread(shared):
    r=Random(7)
    for i,label in enumerate(['angle','omega','v','x','y','period']):
        if shared:
            r.seed(7)
        gaps=[]
        for _ in range(200):
            z=initial(r)
            a,w=predict(z)
            values=[(a,w,L*w,L*math.sin(a),-L*math.cos(a),2*math.pi*math.sqrt(1/9.8))[i] for L in [1,.5,2]]
            gaps.append(max(values)-min(values))
        delta=sum(gaps)/len(gaps)
        score=(delta if shared else round(delta,4))/[1,1,.01,.005,.005,1][i]/[1,1,1,1,2,1][i]
        print('paired' if shared else 'separate',label,round(delta,6),round(score,2))
trajectories()
for name in ['off','held','top2']:
    gravity(name)
for flag in [False,True]:
    spread(flag)
