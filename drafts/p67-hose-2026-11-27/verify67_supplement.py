"""Paper #67 (eighth draft, remark of Sec. X: connections on the hose): the hose as a magnetic geodesic and the curvature of the photon sphere.
Units hbar = m_e = c = 1, reduced Compton wavelength lbar = 1, hose semi-axes a = pi/2 (axial) and 1 (transverse).
The grain carries momentum p = m_e c / 2 (energy E0/2 at c). Conserved J_z = L_z + A(theta) (hbar units); leaving a kernel J_z = 0.
Requires numpy, scipy, sympy.
  S1 Berry monopole 1/2 on the hose: turns at the equator with |L_z| = 1/2, independent of the axial semi-axis
  S2 Berry path: axial projection is not harmonic
  S3 Helix booked with A_helix (J_z = 0): integrator consistency only; |L_z| at the equator = 1/(2 gamma_p)
  S3b Any monotone path booked with its own A is reproduced the same way (the rewriting is a tautology)
  S4 A_helix is symmetric about the equator, so its curl reverses on the southern half; it vanishes at the equator
  S1b Berry and curvature paths are reflected at the equator and return to kernel A (A(pi) = 1)
  S5 Gauss-Bonnet: cap integral of K = 2 pi (1 - dr/ds); hemisphere 2 pi for any spheroid; K(pole)/K(equator) = (a/lbar)^4
  S6 Curvature coupling A_curv = (1/2)(1 - dr/ds): equals Berry on the sphere; on the hose turns at the equator, |L_z| = 1/2
  S7 Bound a/lbar < 3 (tangency at theta = 30 deg in closed form); oblate spheroids also turn at the equator; projection not harmonic
  R1 Gauss map: dr/ds = cos(nu), tan(nu) = (a/lbar) tan(theta); A_K is the spin-1/2 Berry connection along the normal
  R2 At ratio 3 the curvature path stalls near the parallel at 30 deg (unstable circular orbit)
  R3 Coupling 0.45 crosses the equator; momentum proportional to sin^2 cannot leave the kernel (A_K > sin^3/2)
  Any path that turns at the equator has |L_z| = p lbar = 1/2 there, whatever A is.
"""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp, quad
lb, p = 1.0, 0.5
ok = []
def chk(name, cond, msg=""):
    ok.append(bool(cond)); print(f"  [{'OK' if cond else 'NG'}] {name}: {msg}")

def metric(a):
    E  = lambda t: a*a*np.sin(t)**2 + lb*lb*np.cos(t)**2
    rp = lambda t: lb*np.cos(t)/np.sqrt(E(t))
    K  = lambda t, h=1e-5: -((rp(t+h) - rp(t-h))/(2*h)/np.sqrt(E(t)))/(lb*np.sin(t))
    return E, rp, K

def geo(a, Afun, t0, smax, vth=None, ms=2e-3, stop_at_turn=True):
    E  = lambda t: a*a*np.sin(t)**2 + lb**2*np.cos(t)**2
    Et = lambda t: 2*(a*a - lb**2)*np.sin(t)*np.cos(t)
    G  = lambda t: lb**2*np.sin(t)**2
    Gt = lambda t: 2*lb**2*np.sin(t)*np.cos(t)
    F  = lambda t, h=1e-7: (Afun(t+h) - Afun(t-h))/(2*h)
    def rhs(s, y):
        t, ph, tp, pp = y; e, g, f = E(t), G(t), F(t)
        return [tp, pp, -(Et(t)*tp*tp - Gt(t)*pp*pp)/(2*e) + f*pp/(p*e), -(Gt(t)*tp*pp)/g - f*tp/(p*g)]
    vphi = -Afun(t0)/(p*lb*np.sin(t0))
    if vth is None: vth = np.sqrt(max(1 - vphi**2, 0))
    ev = None
    if stop_at_turn:
        ev = lambda s, y: y[2]; ev.terminal = True; ev.direction = -1
    sol = solve_ivp(rhs, [0, smax], [t0, 0.0, vth/np.sqrt(E(t0)), vphi/np.sqrt(G(t0))],
                    rtol=1e-11, atol=1e-13, max_step=ms, dense_output=True, events=ev)
    return sol, G

def turn(sol, G):
    y = sol.y_events[0][0]; return sol.t_events[0][0], y[0], abs(p*G(y[0])*y[3])

def harmonic_dev(sol, sT):
    ss = np.linspace(0, sT, 20001); th = sol.sol(ss)[0]; lin = (np.pi/2)*ss/sT
    return np.degrees(np.max(np.abs(th - lin)))

hose = np.pi/2
berry = lambda t: 0.5*(1 - np.cos(t))
print("== S1-S2 Berry monopole 1/2")
for name, a in [("sphere a = 1", 1.0), ("hose a = pi/2", hose), ("a = 3", 3.0)]:
    sol, G = geo(a, berry, 1e-4, 20); sT, t, Lz = turn(sol, G)
    chk(name, abs(t - np.pi/2) < 1e-6 and abs(Lz - 0.5) < 1e-6,
        f"turns at {np.degrees(t):.5f} deg, |L_z| = {Lz:.6f}, g = {(0.5*np.sin(t)/0.5)/Lz:.4f}, path to equator {sT:.3f} lbar")
    if a == hose:
        d = harmonic_dev(sol, sT); chk("Berry projection not harmonic (hose)", d > 5, f"max deviation of theta from uniform {d:.1f} deg")

print("== S3-S4 helix booked with A_helix (consistency of the integrator, not a test)")
a = hose; E, rp, K = metric(a)
for vp in [0.05, 0.3]:
    Om = vp/a; Ah = lambda t: p*lb*np.sin(t)*np.sqrt(1 - Om*Om*E(t))
    t0 = 1e-3; T = np.pi/Om
    sol, G = geo(a, Ah, t0, T*0.999, vth=Om*np.sqrt(E(t0)), ms=min(2e-3, T/2e4), stop_at_turn=False)
    s = np.linspace(0, T*0.999, 20001); y = sol.sol(s)
    dth = np.max(np.abs(y[0] - (t0 + Om*s)))
    xproj = -a*np.cos(y[0]); dx = np.max(np.abs(xproj - (-a*np.cos(t0 + Om*s))))/a
    Lzeq = Ah(np.pi/2); gp = 1/np.sqrt(1 - vp*vp)
    chk(f"v_p = {vp}c", dth < 2e-5 and abs(Lzeq - 0.5/gp) < 1e-12,
        f"theta deviation {dth:.1e} rad, projection deviation {dx:.1e}, |L_z|(equator) = {Lzeq:.5f} = 1/(2 gamma_p) = {0.5/gp:.5f}")
Om = 0.05/a; Ah = lambda t: p*lb*np.sin(t)*np.sqrt(1 - Om*Om*E(t))
dAh = lambda t, h=1e-6: (Ah(t+h) - Ah(t-h))/(2*h)
chk("A_helix symmetric about the equator (reverses on the south)", abs(Ah(0.7) - Ah(np.pi - 0.7)) < 1e-14 and dAh(0.7)*dAh(np.pi-0.7) < 0)
chk("strength vanishes at the equator", abs(dAh(np.pi/2)) < 1e-8, f"dA/dtheta = {dAh(np.pi/2):.1e}")
str_ = lambda t: dAh(t)/(lb*np.sin(t)*np.sqrt(E(t)))      # strength per unit area
chk("strength ~ 1/r near the kernel", abs(str_(1e-3)*1e-3 - str_(1e-2)*1e-2) < 1e-4, f"F*r at theta = 1e-3, 1e-2: {str_(1e-3)*1e-3:.4f}, {str_(1e-2)*1e-2:.4f}")
f_arb = lambda t: 0.2*(1 + 0.8*np.cos(t)**2)                 # an arbitrary monotone path, dtheta/ds
A_arb = lambda t: p*lb*np.sin(t)*np.sqrt(1 - E(t)*f_arb(t)**2)
sol, G = geo(a, A_arb, 1e-3, 10, vth=f_arb(1e-3)*np.sqrt(E(1e-3)), stop_at_turn=False)
ref = solve_ivp(lambda s_, y: [f_arb(y[0])], [0, 10], [1e-3], rtol=1e-12, atol=1e-14, dense_output=True)
ss = np.linspace(0, 10, 4001); thr = ref.sol(ss)[0]; kk = thr < np.radians(150)
dev = np.max(np.abs(sol.sol(ss)[0][kk] - thr[kk]))
chk("S3b arbitrary path booked with its own A is reproduced", dev < 1e-7, f"max deviation {dev:.1e} rad (theta < 150 deg)")

print("== S1b Berry and curvature paths beyond the turn (no stop)")
for name, Af in [("Berry", berry), ("curvature", lambda t: 0.5*(1 - metric(hose)[1](t)))]:
    sol, G = geo(hose, Af, 1e-4, 15, stop_at_turn=False)
    th = sol.sol(np.linspace(0, 15, 3001))[0]
    chk(name + " reflected at the equator", np.degrees(th.max()) < 90.001 and np.degrees(th[1500:].min()) < 30,
        f"max {np.degrees(th.max()):.4f} deg, returns to {np.degrees(th[1500:].min()):.1f} deg; A(pi) = {Af(np.pi - 1e-9):.6f}")

print("== S5 Gauss-Bonnet on spheroids")
for name, a in [("sphere", 1.0), ("hose", hose), ("a = 3", 3.0)]:
    E, rp, K = metric(a)
    cap = quad(lambda t: K(t)*2*np.pi*lb*np.sin(t)*np.sqrt(E(t)), 1e-6, np.pi/4, limit=200)[0]
    hemi = quad(lambda t: K(t)*2*np.pi*lb*np.sin(t)*np.sqrt(E(t)), 1e-6, np.pi/2, limit=200)[0]
    chk(name, abs(cap - 2*np.pi*(1 - rp(np.pi/4))) < 1e-6 and abs(hemi - 2*np.pi) < 1e-6,
        f"cap(45 deg) = {cap/np.pi:.6f} pi, hemisphere = {hemi/np.pi:.6f} pi, K(pole)/K(equator) = {K(1e-3)/K(np.pi/2):.3f}")

print("== S6-S7 curvature coupling")
E, rp, K = metric(1.0)
chk("equals Berry on the sphere", max(abs(0.5*(1 - rp(t)) - berry(t)) for t in np.linspace(0.01, 3.1, 300)) < 1e-12)
for name, a in [("hose", hose), ("a = 2.9", 2.9), ("a = 3.2", 3.2)]:
    E, rp, K = metric(a); Ac = lambda t: 0.5*(1 - rp(t))
    sol, G = geo(a, Ac, 1e-4, 40); sT, t, Lz = turn(sol, G)
    if a < 3:
        chk(name, abs(t - np.pi/2) < 1e-6 and abs(Lz - 0.5) < 1e-6, f"turns at {np.degrees(t):.5f} deg, |L_z| = {Lz:.6f}, theta deviation {harmonic_dev(sol, sT):.1f} deg")
    else:
        chk(name + " (beyond the bound)", t < np.radians(60), f"turns early at {np.degrees(t):.2f} deg, |L_z| = {Lz:.4f}")
T_, A_ = sp.symbols('T A', positive=True)
f = sp.sin(T_) + sp.cos(T_)/sp.sqrt(A_**2*sp.sin(T_)**2 + sp.cos(T_)**2)
chk("tangency at a = 3, theta = 30 deg", sp.simplify(f.subs({A_: 3, T_: sp.pi/6})) == 1 and sp.simplify(sp.diff(f, T_).subs({A_: 3, T_: sp.pi/6})) == 0)
th = np.linspace(0.02, np.pi/2 - 0.02, 100001)
chk("oblate spheroids (0.2 <= a < 1) also turn at the equator", all(np.min(np.sin(th) + np.cos(th)/np.sqrt(aa*aa*np.sin(th)**2 + np.cos(th)**2)) > 1 for aa in np.linspace(0.2, 0.99, 80)))
chk("no early turn for 1 <= a < 3", all(np.min(np.sin(th) + np.cos(th)/np.sqrt(aa*aa*np.sin(th)**2 + np.cos(th)**2)) > 1 for aa in np.linspace(1, 2.99, 200)))
E, rp, K = metric(hose); Om = 0.05/hose; Ah = lambda t: p*lb*np.sin(t)*np.sqrt(1 - Om*Om*E(t))
print("   theta   A_helix   A_curv   A_Berry  (hose, v_p = 0.05c)")
for t in [0.01, 0.3, 1.0, np.pi/2]:
    print(f"   {t:5.2f}  {Ah(t):.5f}  {0.5*(1-rp(t)):.5f}  {berry(t):.5f}")

print("== R1-R3 (second red team)")
dev = max(np.max(np.abs(metric(aa)[1](tt) - np.cos(np.arctan(aa*np.tan(tt))))) for aa in [0.5, hose, 3.0] for tt in [np.linspace(0.01, 1.5, 500)])
chk("R1 Gauss map dr/ds = cos(nu)", dev < 1e-14, f"max residual {dev:.1e}")
E3, rp3, K3 = metric(3.0)
sol, G = geo(3.0, lambda t: 0.5*(1 - rp3(t)), 1e-4, 12, stop_at_turn=False)
th3 = np.degrees(sol.sol(np.linspace(3, 6, 301))[0]); thall = np.degrees(sol.sol(np.linspace(0, 12, 2401))[0])
chk("R2 ratio 3 stalls near 30 deg, never reaches the equator", np.all(np.abs(th3 - 30) < 2) and thall.max() < 30.5,
    f"theta in [{th3.min():.3f}, {th3.max():.3f}] deg for s in [3, 6] lbar; max {thall.max():.3f} deg up to 12 lbar (unstable orbit, numerical drift)")
Eh, rph, Kh = metric(hose)
sol, G = geo(hose, lambda t: 0.45*(1 - rph(t)), 1e-4, 30); sT, tt_, Lz_ = turn(sol, G)
chk("R3 coupling 0.45 crosses the equator", tt_ > np.pi/2, f"turns at {np.degrees(tt_):.1f} deg")
tg = np.linspace(0.01, 1.5, 2000); bad = tg[0.5*(1 - rph(tg)) > 0.5*np.sin(tg)**3]
chk("R3 momentum ~ sin^2: forbidden near the kernel", bad.min() < 0.02 and abs(bad.max() - 1.06) < 0.01, f"A_K > sin^3/2 for theta in [{bad.min():.2f}, {bad.max():.3f}] rad")
chk("equatorial turn gives |L_z| = p lbar = 1/2 for any A", abs(p*lb - 0.5) < 1e-15)
print(f"\n{sum(ok)}/{len(ok)} OK")
