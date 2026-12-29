from fractions import Fraction as F
from itertools import combinations, product
import math, random
# --- A. independent enumeration up to degree 4 (cos^8)
pts=[F(1,3),F(2,7),F(3,5),F(5,11),F(7,9),F(1,13)]
def val(m,c): return c**m[0]*(1-c)**m[1]
mixed=[(i,d-i) for d in range(2,5) for i in range(1,d)]
counts={k:0 for k in range(2,6)}; sym5=[]; all5=[]
for i in range(1,5):
  for j in range(1,5):
    for r in range(0,4):
      for sub in combinations(mixed,r):
        for co in product(*[range(1,2**(m[0]+m[1])+1) for m in sub]):
          if all(c**i+(1-c)**j+sum(a*val(m,c) for a,m in zip(co,sub))==1 for c in pts):
            counts[r+2]+=1
            if r==3:
              d={(i,0):1,(0,j):1}; d.update(dict(zip(sub,co))); all5.append(d)
              if all(d.get((b,a))==v for (a,b),v in d.items()): sym5.append(d)
print("A counts",counts,"sym5",len(sym5))
for d in sym5: print("   ",d)
# --- B. chains: symmetric, N-L-N-L-N, any degree up to Nmax (rational coeffs allowed)
import sympy as sp
x=sp.symbols('x'); c=sp.symbols('c')
def chains(Nmax):
    out=[]
    mons=[(i,d-i) for d in range(2,Nmax+1,2) for i in range(d,-1,-1)]
    kind=lambda m:'N' if m[0]%2==0 and m[1]%2==0 else ('L' if m[0]%2==1 and m[1]%2==1 else 'x')
    ends=[m for m in mons if kind(m)=='N' and m[0]>m[1]]
    links=[m for m in mons if kind(m)=='L' and m[0]>m[1]]
    mids=[m for m in mons if m[0]==m[1] and kind(m)=='N']
    e,l,mm=sp.symbols('e l m')
    for E in ends:
      for L in links:
        if not F(E[0],sum(E))>F(L[0],sum(L)): continue
        for M in mids:
          s=1-c
          expr=sp.expand(e*(c**E[0]*s**E[1]+c**E[1]*s**E[0])+l*(c**L[0]*s**L[1]+c**L[1]*s**L[0])+mm*c**M[0]*s**M[1]-1)
          sol=sp.solve(sp.Poly(expr,c).coeffs(),[e,l,mm],dict=True)
          if sol and all(v>0 for v in sol[0].values()) and len(sol[0])==3: out.append((E,L,M,sol[0]))
    return out
for N in (6,10,14):
    r=chains(N); print("B Nmax",N,len(r)); [print("   ",t) for t in r]
# also relax ordering: any symmetric 5-term N/L only with pattern NLNLN ordering not by share? (skip)
# --- C. sd of look-elsewhere random count
vals_n=97
QCD=[0.09,0.33,0.37,0.23,0.618,0.427,0.510,0.501,0.382,0.374,16/25,16/28,16/31,0.25]
random.seed(1); hs=[]
for _ in range(4000):
    rv=[random.uniform(0.02,0.98) for _ in range(vals_n)]
    hs.append(sum(1 for q in QCD for z in rv if abs(z-q)/q<=0.05))
mu=sum(hs)/len(hs); sd=(sum((h-mu)**2 for h in hs)/len(hs))**.5
print("C random pairs mean %.1f sd %.1f; P(>=70)=%.3f"%(mu,sd,sum(h>=70 for h in hs)/len(hs)))
# --- D. numbers not in script
b2=0.00163798087
print("D  S matter", -0.5*(1+405*math.pi**2/256*b2), " 405pi^2/256=",405*math.pi**2/256)
print("   hbar c/336 MeV fm", 197.3269804/(938.27208943/2.79284734463), " m_p/gamma_p", 938.27208943/2.79284734463)
print("   mu_n/mu_p", -1.91304276/2.79284734463, " dm", 939.56542194-938.27208943, (939.56542194-938.27208943)/938.9)
print("   amplitude angle", math.degrees(math.acos(1/2.79284734463))/2)
print("   neutron internal period h/(m c^2) s", 4.135667696e-21/939.565, " electron", 4.135667696e-21/0.51099895)
