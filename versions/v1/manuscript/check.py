"""Compare rooted rows and every entry with direct subset enumeration."""
from itertools import combinations, product
from functools import lru_cache
from collections import Counter

def graphs(n):
    edges = list(combinations(range(n),2))
    for mask in range(1<<len(edges)):
        adj = [0]*n
        for j,(x,y) in enumerate(edges):
            if mask>>j&1:
                adj[x] |= 1<<y
                adj[y] |= 1<<x
        yield tuple(adj)

def splice(family):
    h=[0]
    for g in family:
        s=len(h)-1
        h[0] |= g[0]<<s
        h.extend((x&1)|((x&~1)<<s) for x in g[1:])
    return tuple(h)

def put(d,q,w):
    d[q]=min(w,d.get(q,w))

@lru_cache(None)
def direct(g,k):
    # Observation vectors are independent of the row recurrence.
    n=len(g)
    rows={}; answers={}
    for mask in range(1<<n):
        chosen=[i for i in range(n) if mask>>i&1]
        d=[[0 if i==j else 1 if g[i]>>j&1 else 2 for j in chosen] for i in range(n)]
        def sep(x,y):
            return sum(a!=b for a,b in zip(x,y))
        def minimum(it):
            return min([k,*it])
        if any(sep(d[x],d[y])<k for x,y in combinations(range(1,n),2)):
            continue
        m=minimum(sep(x,d[0]) for x in d[1:])
        e=mask&1
        l=min(k-e,d[0].count(1))
        r=min(k-e,d[0].count(2))
        o=minimum(len(chosen)-x.count(1) for x in d[1:])
        def external(p):
            return minimum(sep(x,[1 if j==0 and p else 2 for j in chosen]) for x in d[1:])
        put(rows,(e,min(k,len(chosen)-e),l,r,m,o,external(0),external(1)),len(chosen))
        if all(sep(d[x],d[y])>=k for x,y in combinations(range(n),2)):
            amax=minimum(sum(t!=1 for t in x) for x in d)
            bmax=minimum(sum(t!=2 for t in x) for x in d)
            for a,b in product(range(amax+1),range(bmax+1)):
                put(answers,(a,b),len(chosen))
    return rows,answers

def merge(left,right,k,counts):
    z={}
    for (e,n,l,r,m,o,u,v),c in left.items():
        for (f,N,L,R,M,O,U,V),C in right.items():
            if e!=f:continue
            counts['same_bit']+=1
            if u+U<k or v+V<k:
                if u+U>=k:counts['fails_only_second']+=1
                if v+V>=k:counts['fails_only_first']+=1
                continue
            q=(e,min(k,n+N),min(k-e,l+L),min(k-e,r+R),min(k,m+L,M+l),
               min(k,o+N,O+n),min(u,U),min(v,V))
            put(z,q,c+C-e)
    return z

def blocks(rows):
    groups={}
    for (e,n,l,r,m,o,u,v),w in rows.items():
        groups.setdefault((e,n,l,r,v-u),[]).append((m,o,u,w))
    return groups

def index(rows,dl,dn,k):
    # Fix a block of each input. Shift and cap before taking suffix minima.
    points={}
    for m,o,u,w in rows:
        put(points,(min(m+dl,k),min(o+dn,k),u),w)
    axes=[set(v) for v in zip(*points)]
    @lru_cache(None)
    def query(q,exact):
        if max(q)>k:return float('inf')
        for i in range(3):
            if not exact>>i&1:
                higher=list(q)
                higher[i]+=1
                return min(query(q,exact|1<<i),query(tuple(higher),exact))
        return points.get(q,float('inf'))
    return axes,query

def fast(left,right,k):
    z={}
    A,B=blocks(left),blocks(right)
    for (e,n,l,r,d),a in A.items():
        for (f,N,L,R,D),b in B.items():
            if e!=f:continue
            ax,x=index(a,L,N,k)
            bx,y=index(b,l,n,k)
            prefix=(e,min(k,n+N),min(k-e,l+L),min(k-e,r+R))
            # Guess the side attaining each minimum. For F1 it suffices
            # to require equality on that side and a lower bound on the other.
            for m,o,u in product(*(s|t for s,t in zip(ax,bx))):
                for v in range(max(0,u-e),min(k,u+e)+1):
                    best=float('inf')
                    for bit in range(16):
                        # bits 0,1,2,3 assign M,O,F0,F1 to the left if set
                        def lookup(query,mask,delta):
                            lo=max(u,v-delta)
                            hi=k
                            if mask&4:hi=min(hi,u)
                            else:lo=max(lo,k-u)
                            if mask&8:hi=min(hi,v-delta)
                            else:lo=max(lo,k-v-delta)
                            if lo>hi:return float('inf')
                            return query((m,o,lo),(mask&3)|(4 if mask&12 else 0))
                        best=min(best,lookup(x,bit,d)+lookup(y,15-bit,D)-e)
                    if best<float('inf'):put(z,prefix+(m,o,u,v),best)
            x.cache_clear()
            y.cache_clear()
    return z

def solve(rows,k):
    answers={}
    for (e,n,l,r,m,o,u,v),c in rows.items():
        assert 0<=n-min(k,l+r)<=e and abs(u-v)<=e
        if m==k:
            for a,b in product(range(min(o,e+r)+1),range(min(u,e+l)+1)):
                put(answers,(a,b),c)
    return answers

def test():
    if not __debug__:raise RuntimeError("Enable Python assertions")
    small=sum((list(graphs(n)) for n in range(1,4)),[])
    all4=list(graphs(4))
    counts=Counter()
    for k in (1,2,3,4):
        for length in range(4):
            fams=product(small,repeat=length)
            if length==2:
                fams=list(fams)+list(product(all4,repeat=2))
            for fam in fams:
                g=splice(fam)
                rows=direct((0,),k)[0]
                for h in fam:
                    other=direct(h,k)[0]
                    slow=merge(rows,other,k,counts)
                    assert fast(rows,other,k)==slow,(fam,k)
                    rows=slow
                    counts['merges']+=1
                expected,ans=direct(g,k)
                assert rows==expected,(fam,k)
                assert solve(rows,k)==ans
                counts['family_k']+=1
                counts['subsets']+=1<<len(g)
                counts['entries']+=(k+1)**2
                counts['infinite']+=(k+1)**2-len(ans)
                counts['finite']+=len(ans)
        direct.cache_clear()
    for p in [(2,5,2),(6,1,1)]:
        print('P3 splice',p,direct(splice((p,p)),1)[1][0,0])
    print(dict(counts))


def boundary_rows(g,t,k):
    # Vertices 0,...,t-1 are the labelled common induced subgraph.
    B=range(t)
    X=range(t,len(g))
    pairs=list(combinations(B,2))
    tab={}
    def cap(values):return min([k,*values])
    for mask in range(1<<len(g)):
        T=tuple(i for i in B if mask>>i&1)
        U=tuple(i for i in X if mask>>i&1)
        def dist(i,j):return 0 if i==j else 1 if g[i]>>j&1 else 2
        def count(x,y,landmarks):
            return sum(dist(x,z)!=dist(y,z) for z in landmarks)
        if any(count(i,j,T+U)<k for i,j in combinations(X,2)):continue
        A=tuple(min(k,sum(dist(i,z)==1 for z in U)) for i in B)
        R=tuple(min(k,sum(dist(i,z)==2 for z in U)) for i in B)
        P=tuple(min(k,count(i,j,U)) for i,j in pairs)
        M=tuple(cap(count(i,x,T+U) for x in X) for i in B)
        O=cap(sum(dist(x,z)!=1 for z in T+U) for x in X)
        F=tuple(cap(sum(dist(x,z)!=2 for z in U)+
                    sum(dist(x,z)!=p for z,p in zip(T,pattern)) for x in X)
                for pattern in product((2,1),repeat=len(T)))
        put(tab,(T,A,R,P,M,O,F),len(T+U))
    return tab

def boundary_merge(left,right,k):
    out={}
    def plus(a,b):return tuple(min(k,x+y) for x,y in zip(a,b))
    for (t,a,r,p,m,o,f),w in left.items():
        for (T,A,R,P,M,O,F),W in right.items():
            if t!=T or any(u+v<k for u,v in zip(f,F)):continue
            mixed=tuple(map(min,plus(m,A),plus(M,a)))
            outside=min(k,o+A[0]+R[0],O+a[0]+r[0])
            key=(t,plus(a,A),plus(r,R),plus(p,P),mixed,outside,tuple(map(min,f,F)))
            put(out,key,w+W-len(t))
    return out

def boundary_test():
    cases=0
    for t in (2,3):
        mask=(1<<t)-1
        sample=sum((list(graphs(i)) for i in range(t,5)),[])
        for k in (1,2,3,4):
            tables={g:boundary_rows(g,t,k) for g in sample}
            for g,h in product(sample,repeat=2):
                if any((g[i]^h[i])&mask for i in range(t)):continue
                def shift(x):return (x&mask)|((x&~mask)<<(len(g)-t))
                joint=tuple(g[i]|shift(h[i]) for i in range(t))+g[t:]+tuple(map(shift,h[t:]))
                assert boundary_rows(joint,t,k)==boundary_merge(tables[g],tables[h],k)
                cases+=1
    print('Common induced subgraph cases',cases)


def pendant_triangle_test():
    # x,a,b,c form a triangle xab with one pendant edge ac.
    paw=(6,13,3,2)
    for m in range(1,5):
        g=splice([paw]*m)
        n=len(g)
        best=n
        for mask in range(1<<n):
            traces=[mask&g[i] for i in range(n) if not (mask>>i&1)]
            if 0 not in traces and len(set(traces))==len(traces):
                best=min(best,n-len(traces))
        assert best==m+1
        print('Triangles with pendant edges',m,'locating-domination number',best)

if __name__=='__main__':
    test()
    boundary_test()
    pendant_triangle_test()
