import numpy as np
from scipy.integrate import quad
k=np.pi/2
# winding number of helix from eps to pi-eps, v_p=bp
for bp in [0.05,0.04047,0.0636]:
    Om=bp/k  # units lbar=c=1
    f=lambda t: np.sqrt(1-Om**2*(k*k*np.sin(t)**2+np.cos(t)**2))/(np.sin(t)*Om)
    for eps in [1e-1,1e-2,1e-3,1e-6]:
        N=quad(f,eps,np.pi-eps,limit=500)[0]/(2*np.pi)
        print(bp,eps,"turns",round(N,2))
# instantaneous g(theta) with flight energy 1/2 sin^2 and whole charge; cycle averages
bp=0.05;Om=bp/k
t=np.linspace(1e-6,np.pi-1e-6,2000001)
w=np.sqrt(1-Om**2*(k*k*np.sin(t)**2+np.cos(t)**2))  # v_phi/c
mu=np.sin(t)*w          # mu/muB = r v_phi (e/2) -> sin*w
L=0.5*np.sin(t)**2*np.sin(t)*w   # L/hbar = (1/2 sin^2) * r * v_phi
print("g at 30,60,90 deg:",[ (np.sin(a)*1)/(0.5*np.sin(a)**3) for a in np.radians([30,60,90])])
print("time-avg mu/muB",mu.mean()," L/hbar",L.mean()," ratio g_avg",mu.mean()/L.mean())
print("A_B(1)=",0.5*(1-np.cos(1.0)))
print("L_z 3.2:",0.5*np.sin(np.radians(18.5)))
h=6.62607015e-34;c=299792458.;m=9.1093837139e-31;e=1.602176634e-19
mc2=m*c*c/e
print("mc2 keV",mc2/1e3,"(pi/2-1)mc2",(k-1)*mc2/1e3, "thermal beta",np.sqrt(2*0.026/mc2))
lamC=h/(m*c); print("nu_C",c/lamC,"nu at vp=.04047:",2/np.pi*0.04047*c/lamC,"vbar=.04047:",0.04047*c/lamC)
# centroid of energy if flight energy sits at the grain
th=np.linspace(0,np.pi,7)
print("energy centroid/(d/2) with flight at grain:",-(np.cos(th))*(1+0.5*np.sin(th)**2)," occupation:",-np.cos(th))
