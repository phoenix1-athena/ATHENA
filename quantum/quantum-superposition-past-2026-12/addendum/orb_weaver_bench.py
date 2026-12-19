#!/usr/bin/env python3
"""Orb-weaver bench: past signal on a web graph.
Radial spokes + sticky spiral (orb) vs random graph, same nodes/edges.
Signal = past state components diffused over graph; read k nodes,
ridge-reconstruct past; shuffled control. Sam, 2026-12-19:
"Orb weavers build the best webs" / "Use that. Build"
"""
import math, random
random.seed(19)
SPOKES, RINGS = 8, 4
N = 1 + SPOKES*RINGS  # hub + rings
def orb_edges():
    e=set()
    def node(s,r): return 1+s*RINGS+r
    for s in range(SPOKES):
        e.add((0,node(s,0)))
        for r in range(RINGS-1): e.add((node(s,r),node(s,r+1)))
        for r in range(RINGS): e.add((node(s,r),node((s+1)%SPOKES,r)))  # spiral
    return list(e)
def random_edges(m):
    e=set()
    while len(e)<m:
        a,b=random.randrange(N),random.randrange(N)
        if a!=b: e.add((min(a,b),max(a,b)))
    return list(e)
def diffuse(edges, src, steps=6, alpha=0.35):
    adj=[[] for _ in range(N)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    x=[0.0]*N; x[src]=1.0
    for _ in range(steps):
        y=[(1-alpha)*x[i] for i in range(N)]
        for i in range(N):
            if adj[i]:
                share=alpha*x[i]/len(adj[i])
                for j in adj[i]: y[j]+=share
        x=y
    return x
def rand_state():
    th=math.acos(random.uniform(-1,1)); ph=random.uniform(0,2*math.pi)
    return (math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th))
def run(edges,label):
    # each past component injected at hub, diffuses; node readings = sum
    # features: readings at all nodes; target: past vector. Linear exact
    # in noiseless case, so add readout noise sigma=0.02, read subsets.
    base=diffuse(edges,0)
    for k in [1,4,9,17,33]:
        idx=list(range(k)) if k<=N else list(range(N))
        errs=[]; shuf=[]
        for _ in range(800):
            s=rand_state()
            # three injections weighted by components, distinct sources
            feats=[0.0]*N
            for comp,src in zip(s,[0,1,2]):
                d=diffuse(edges,src)
                for i in range(N): feats[i]+=comp*d[i]
            read=[feats[i]+random.gauss(0,0.02) for i in idx]
            # least squares via normal equations (small)
            # design rows: diffusion profiles of 3 sources at read nodes
            D=[[diffuse(edges,src)[i] for src in range(3)] for i in idx]
            # solve 3x3
            A=[[sum(D[r][a]*D[r][b] for r in range(len(idx)))+(1e-6 if a==b else 0) for b in range(3)] for a in range(3)]
            v=[sum(D[r][a]*read[r] for r in range(len(idx))) for a in range(3)]
            # gaussian elim
            M=[row[:]+[v[i]] for i,row in enumerate(A)]
            for c in range(3):
                piv=max(range(c,3),key=lambda r:abs(M[r][c])); M[c],M[piv]=M[piv],M[c]
                for r in range(3):
                    if r!=c:
                        f=M[r][c]/M[c][c]
                        for cc in range(4): M[r][cc]-=f*M[c][cc]
            est=tuple(M[i][3]/M[i][i] for i in range(3))
            n=math.sqrt(sum(x*x for x in est)) or 1; est=tuple(x/n for x in est)
            errs.append((1+sum(est[i]*s[i] for i in range(3)))/2)
            s2=rand_state(); shuf.append((1+sum(est[i]*s2[i] for i in range(3)))/2)
        print(f"{label} read {k:2d} nodes: fidelity {sum(errs)/len(errs):.3f} shuffled {sum(shuf)/len(shuf):.3f}")
orb=orb_edges(); print(f"orb web: {N} nodes, {len(orb)} threads")
run(orb,"ORB   ")
run(random_edges(len(orb)),"RANDOM")
