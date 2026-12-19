#!/usr/bin/env python3
"""Bench v4: neutrino channel + unknown dynamics.
Neutrino: near-zero noise, near-zero readout probability.
Unknown dynamics: channel strength unknown to reconstructor.
"""
import json, math, random
random.seed(19)
def rand_state():
    th=math.acos(random.uniform(-1,1)); ph=random.uniform(0,2*math.pi)
    return (math.sin(th)*math.cos(ph), math.sin(th)*math.sin(ph), math.cos(th))
def fid(r,s): return (1+r[0]*s[0]+r[1]*s[1]+r[2]*s[2])/2
def dephase(r,p): return ((1-p)*r[0],(1-p)*r[1],r[2])
def norm(r):
    n=math.sqrt(sum(x*x for x in r)) or 1; return tuple(x/n for x in r)
N=2000
# Neutrino: p=0.001 noise, readout prob q per shot, 1000 attempts
for q in [0.001,0.01,0.1,1.0]:
    present=[]; rec=[]
    for _ in range(N):
        s=rand_state(); cur=dephase(s,0.001)
        present.append(fid(cur,s))
        hits=sum(1 for _ in range(1000) if random.random()<q)
        if hits==0:
            rec.append(0.5)  # no record caught: guess
        else:
            # noisy estimate, error ~1/sqrt(hits)
            est=tuple(cur[i]+random.gauss(0,1/math.sqrt(hits)) for i in range(3))
            rec.append(fid(norm(est),s))
    print(f"neutrino q={q}: present {sum(present)/N:.3f} recovered {sum(rec)/N:.3f}")
# Unknown dynamics: true p varies, reconstructor assumes p=0.3
for label,assume in [("known",None),("assume0.3",0.3)]:
    present=[];rec=[]
    for _ in range(N):
        s=rand_state(); p=random.uniform(0,0.8); cur=dephase(s,p)
        present.append(fid(cur,s))
        a=p if assume is None else assume
        est=(cur[0]/(1-a),cur[1]/(1-a),cur[2])
        rec.append(fid(norm(est),s))
    print(f"unknown-dynamics {label}: present {sum(present)/N:.3f} recovered {sum(rec)/N:.3f}")
