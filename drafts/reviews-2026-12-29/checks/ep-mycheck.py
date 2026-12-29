import numpy as np
ae=1.15965218059e-3; ap=1.79284734; an=1.91304276; amu=1.16592071e-3
def b(a):
    g=1+abs(a)/np.sqrt(2); return np.sqrt(1-g**-2)
be,bp,bn,bm=b(ae),b(ap),b(an),b(amu)
print(be,bp,bn,bn/bp-1)
me=5.48579909e-4; mp=1.007276467; mn=1.008664916
def mgmi(Z,N,M):
    # masses in u; binding: assign remaining (negative) to nucleons pro rata
    xe=Z*me/M; xp=Z*mp/M; xn=N*mn/M
    return xe, xp, xn
for name,Z,A,M in [('Ti',22,47.867,47.867),('Pt',78,195.084,195.084)]:
    N=A-Z
    print(name, mgmi(Z,N,M))
def ratio(Z,A,M,mode):
    N=A-Z; xe=Z*me/M
    if mode=='draft': return xe*be/bp+(1-xe)
    # nucleon part split by number fraction weighted by mass, normalised so nucleon part = 1-xe
    wp=Z*mp; wn=N*mn; fp=wp/(wp+wn); fn=1-fp
    return (xe*be+(1-xe)*(fp*bp+fn*bn))/bp
for mode in ['draft','np']:
    rT=ratio(22,47.867,47.867,mode); rP=ratio(78,195.084,195.084,mode)
    print(mode, rT-rP, 2*(rT-rP)/(rT+rP))
# LPI
print('Yb 1sig',14+11,'2sig',14+22,' Dy 1sig',8.7+6.6,'2sig',8.7+13.2)
print(2/2.5e-8, 2/1.9e-5)
# hbar freq
h=6.62607015e-34;c=299792458;m=9.1093837015e-31
print('mc2/h',m*c*c/h,'mc2/hbar',m*c*c/h*2*np.pi)
# Thomas: gamma-1 exact vs v^2/2c^2 at proton beta
for bb in (be,bp):
    g=1/np.sqrt(1-bb*bb); print(bb, g-1, bb*bb/2, (g-1)/(bb*bb/2))
# E2 lever numbers
print(9.375e-3-8.511e-3, (9.375e-3-8.511e-3)/2.7e-15)
print((bp/be)**2)
# 1.55e20 rad/s -> ? 
print(1.55e20/(2*np.pi), 2*m*c*c/h, 2*m*c*c/(h/(2*np.pi)), m*c*c/(h/(2*np.pi))/5)
