import sympy as sp, math
th=sp.symbols('theta',real=True); d=1
TA=sp.cos(th/2)**4; TB=sp.sin(th/2)**4; K=sp.sin(th)**2/2
X=sp.Rational(1,2)*sp.cos(th)*(1+sp.sin(th)**2/2); xg=X-sp.cos(th)/2
def four(e,n=9):
    return [sp.nsimplify(sp.integrate(e*sp.cos(k*th),(th,0,2*sp.pi))/sp.pi) for k in range(n)],[sp.nsimplify(sp.integrate(e*sp.sin(k*th),(th,0,2*sp.pi))/sp.pi) for k in range(n)]
print("X cos-coeffs",four(X)[0])
Ppair=(TA+TB)*sp.diff(X,th); Pg=K*sp.diff(xg,th)
print("P_pair sin-coeffs",four(Ppair)[1]); print("P_gamma sin-coeffs",four(Pg)[1])
print("xg lab =",sp.simplify(xg), " max", sp.N(sp.maximum(xg,th,sp.Interval(0,sp.pi))))
print("vg lab =",sp.factor(sp.simplify(sp.diff(xg,th))))
# naive degree of products
c=sp.symbols('c'); XA=sp.Rational(1,2)*c*(1+(1-c**2)/2)-sp.Rational(1,2)
print("deg T_A*(xA)^2 in cos:", sp.degree(sp.expand(((1+c)/2)**2*XA**2),c))
J=sp.simplify(TA*(X-sp.Rational(1,2))**2+TB*(X+sp.Rational(1,2))**2+K*xg**2)
print("each term harmonics up to: TA*xA^2", [k for k,v in enumerate(four(TA*(X-sp.Rational(1,2))**2,10)[0]) if v!=0])
# bodies-only closure
Xb=sp.integrate(-K*sp.sin(th)/2,th); Db=sp.simplify(Xb-sp.cos(th)/2*(1+sp.sin(th)**2/2)); print("bodies-only: D(theta)-const =",sp.simplify(Db))
# transfer-free placement
g=sp.symbols('g'); tr=sp.diff(TA,th)*(-sp.Rational(1,2))+sp.diff(TB,th)*sp.Rational(1,2)+sp.diff(K,th)*g
print("transfer-free g:",sp.simplify(sp.solve(tr,g)[0]))
beta=math.sqrt(0.00163798087); wd=math.pi*beta  # omega d/c for d=lambda_C/2
print("omega d/c=",wd," k*wd:",[k*wd for k in (2,4,6)], " d=lamC, 4w:",4*2*wd)
# K/c photon momentum: required kernel speed at pi/2, both signs
for s in (+1,-1):
    v=-(s*0.5+0.5*wd)/0.5; print("K/c sign",s,"kernel v/c at pi/2 =",v)
print("c/v_gamma min ratio:",1/(0.25*wd), " (d=lamC:",1/(0.5*wd),")")
print("KE kernels max/E0:",0.5*0.5*(0.75*wd)**2," + sphere:",0.5*0.5*(0.25*wd)**2)
import numpy as np
t=np.linspace(0,2*np.pi,200001); s=np.sin(t)
ke=0.5*(1-0.5*s**2)*(0.75*wd*s**3)**2+0.5*0.5*s**2*(0.25*wd*s*(2-3*s**2))**2
print("max total KE/E0:",ke.max())
print("EDM ratio:",2.42631e-10/4.1e-30, "log10",math.log10(2.42631e-10/4.1e-30))
gb=80.874/0.51099895; 
p0=80.874; print("channeling: p for nu_ZB =",p0*beta,"MeV/c (if 80.874 is momentum*c); via gamma*beta scaling")
print("photon sphere rel speed max /(c/n):",0.5*wd/beta," lab:",0.25*wd/beta, "kernel:",0.75*wd/beta)
# B1 alternative: kernels with large rest mass -> X->0: J ~ (1 - sin^4/2)/4 : shares
a2,a4=4/8/8,1/8/8; p2=(a2*8)**2; p4=(a4*64)**2; print("no-recoil limit shares 2w,4w:",p2/(p2+p4),p4/(p2+p4))
# general rest mass ratio r = (rest energy of both kernels)/E0 : X scaled by 1/(1+r)
def shares(r):
    Xr=(0.5*np.cos(t)*(1+0.5*s**2))/(1+r); TAn=np.cos(t/2)**4;TBn=np.sin(t/2)**4;Kn=0.5*s**2
    Jr=(TAn+r/2)*(Xr-0.5)**2+(TBn+r/2)*(Xr+0.5)**2+Kn*(Xr-0.5*np.cos(t))**2
    c=np.fft.rfft(Jr[:-1])/(len(t)-1); a=2*np.abs(c[:9]); pw=(a*np.arange(9)**3)**2; pw[0]=0
    return pw[[2,4,6]]/pw.sum(), pw.sum()/2
for r in (0,1,1/beta,1/beta**2): print("r=%.1f"%r, shares(r))
