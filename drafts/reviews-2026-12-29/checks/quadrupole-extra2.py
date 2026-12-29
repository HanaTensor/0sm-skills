import math, numpy as np
N=1<<14; t=np.linspace(0,2*np.pi,N,endpoint=False); s=np.sin(t); c=np.cos(t)
TA=np.cos(t/2)**4; TB=np.sin(t/2)**4; K=0.5*s**2
X=0.5*c*(1+0.5*s**2); xg=X-0.5*c
def harm(f,n=10):
    F=np.fft.rfft(f)/N; return [round(2*abs(F[k]),6) if k else round(abs(F[0]),6) for k in range(n)]
dX=-0.75*s**3; dxg=dX+0.5*s
print("X harmonics",harm(X))
print("P_pair",harm((TA+TB)*dX)); print("P_gamma",harm(K*dxg))
print("xg lab max",xg.max()," vg lab max",abs(dxg).max(), "check xg=(1/4)cos sin^2:",np.allclose(xg,0.25*c*s**2))
print("harm TA*xA^2",harm(TA*(X-0.5)**2)); print("harm TB*xB^2",harm(TB*(X+0.5)**2)); print("harm K*xg^2",harm(K*xg**2))
# bodies-only closure: E0*dX + K*(d/2) sin = 0
dXb=-K*0.5*s; Xb=np.cumsum(dXb)*(2*np.pi/N); Db=Xb-0.5*c*(1+0.5*s**2)  # X_b minus required closure
print("bodies-only: residual dipole harmonics",harm(Db-Db.mean()))
beta=math.sqrt(0.00163798087); wd=math.pi*beta
print("omega d/c=",wd," k*wd:",[round(k*wd,3) for k in (2,4,6)], " d=lamC 4w:",round(8*wd,3))
for sg in (+1,-1): print("K/c sign",sg,"kernel v/c at pi/2 =",-(sg*0.5+0.5*wd)/0.5)
print("c/v_gamma:",1/(0.25*wd))
ke=0.5*(1-0.5*s**2)*(wd*dX)**2+0.5*K*(wd*dxg)**2
print("KE kernels max/E0:",(0.5*(1-0.5*s**2)*(wd*dX)**2).max()," total max:",ke.max())
print("EDM log10 ratio",math.log10(2.42631e-10/4.1e-30))
print("channeling p for nu_ZB:",80.874*beta,"MeV/c")
print("speeds/(c/n): sphere rel",0.5*wd/beta," sphere lab",0.25*wd/beta," kernel",0.75*wd/beta)
def shares(r):
    Xr=X/(1+r)
    Jr=(TA+r/2)*(Xr-0.5)**2+(TB+r/2)*(Xr+0.5)**2+K*(Xr-0.5*c)**2
    D=(TA+r/2)*(Xr-0.5)+(TB+r/2)*(Xr+0.5)+K*(Xr-0.5*c)
    F=np.fft.rfft(Jr)/N; a=2*np.abs(F[:9]); pw=(a*np.arange(9)**3)**2; pw[0]=0
    return abs(D).max(), np.round(pw[[2,4,6]]/pw.sum(),4), pw.sum()/2, abs(0.75/(1+r))*wd
for r in (0,1,1/beta,1/beta**2): print("r=%.1f  maxD, shares, <J'''^2>, vmax/c:"%r, shares(r))
