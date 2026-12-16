"""壁練 2026-12-14: #1 の grad sin を起点に、勾配流・平均曲率流と 0SM／GR の接点を検算する。
G1–G12。sympy と numpy（G12 は数値）。G9–G12 は同日の追加検算。"""
import sympy as sp

ok = []
def check(name, expr):
    v = sp.simplify(expr)
    ok.append((name, v == 0))
    print(f"{name}: {'OK' if v == 0 else 'NG  -> ' + str(v)}")

th, t, tau, R, x, z, E0, w, v, c, M, r = sp.symbols('theta t tau R x z E0 omega v c M r', positive=True)
C, S = sp.cos(th/2), sp.sin(th/2)
T1, T2 = E0*C**4, E0*S**4

# G1 差は純粋に cos θ（内部の円の n = 1 だけ）
check("G1 T2-T1 = -E0 cos(theta)", sp.expand_trig(T2 - T1 + E0*sp.cos(th)))
# G2 各項の Fourier 分解と、和は n = 0 と n = 2 だけ
check("G2a cos^4(th/2) = 3/8 + cos/2 + cos2/8", sp.expand_trig(C**4 - (sp.Rational(3,8) + sp.cos(th)/2 + sp.cos(2*th)/8)))
check("G2b T1+T2 = E0(3/4 + cos2/4)", sp.expand_trig(T1 + T2 - E0*(sp.Rational(3,4) + sp.cos(2*th)/4)))
# G3 #1 の grad は d/dθ: 差の勾配 = E0 sin θ（#1 式 e3_simple_harmonic_motion）
check("G3 d(T2-T1)/dtheta = E0 sin", sp.diff(T2 - T1, th) - E0*sp.sin(th))

# G4 内部位相 θ = ω_C τ の時空勾配: 静止系では時間成分だけ、ブーストで de Broglie の波数
m, hbar = sp.symbols('m hbar', positive=True)
g = 1/sp.sqrt(1 - v**2/c**2)
wC = m*c**2/hbar
theta_field = wC*g*(t - v*x/c**2)        # τ = γ(t − v x / c²)
check("G4a dtheta/dx = -gamma m v / hbar", sp.diff(theta_field, x) + g*m*v/hbar)
check("G4b dtheta/dt = gamma m c^2 / hbar", sp.diff(theta_field, t) - g*wC)
# 固有の大きさ: g^{μν}∂θ∂θ = (ω_C/c)²（アイコナール、ブーストに依らない）
check("G4c eikonal invariant", (sp.diff(theta_field, t)/c)**2 - sp.diff(theta_field, x)**2 - (wC/c)**2)
# #51 v3: σ_S = S²/(2ω²) と平坦時空の σ = Δτ²/2 は θ = ω τ で同じもの
S_dyn = sp.symbols('S_dyn', positive=True)
check("G4d sigma_S = tau^2/2 when S = omega tau", (S_dyn**2/(2*w**2)).subs(S_dyn, w*tau) - tau**2/2)

# G5 平均曲率流の定常点（H = 0）とその Wick 回転
# (a) 懸垂面 r = R cosh(z/R) は Euclid の極小曲面: 回転面の H ∝ 1/(r sqrt(1+r'^2)) - r''/(1+r'^2)^{3/2}
rz = R*sp.cosh(z/R)
H_cat = 1/(rz*sp.sqrt(1 + sp.diff(rz, z)**2)) - sp.diff(rz, z, 2)/(1 + sp.diff(rz, z)**2)**sp.Rational(3, 2)
check("G5a catenoid H = 0", sp.simplify(H_cat.rewrite(sp.exp)))
# (b) Minkowski の円形の Nambu–Goto 弦: r'' = -(1 - r'^2)/r（c = 1）。r = R cos(t/R) が解
rt = R*sp.cos(t/R)
check("G5b NG loop r = R cos(t/R)", sp.diff(rt, t, 2) + (1 - sp.diff(rt, t)**2)/rt)
# (c) 二つは z = i t で移り合う（cosh(i t/R) = cos(t/R)）
check("G5c Wick: cosh(i t/R) = cos(t/R)", sp.cosh(sp.I*t/R).rewrite(sp.cos) - sp.cos(t/R))
# (d) 速度は -sin: #1 の u = -E0 sin θ と同形（θ = t/R）
check("G5d dr/dt = -sin(t/R)", sp.diff(rt, t) + sp.sin(t/R))

# G6 Euclid の平均曲率流: 半径 r0 の 2 球面は r^2 = r0^2 - 4 t で潰れる（dr/dt = -2/r）
r0 = sp.symbols('r0', positive=True)
rs = sp.sqrt(r0**2 - 4*t)
check("G6 MCF sphere dr/dt = -H = -2/r", sp.diff(rs, t) + 2/rs)

# G7 Hawking 質量: Schwarzschild の時間対称な切片（共形平坦 ψ^4 δ, ψ = 1 + M/2r）で座標球の m_H = M
psi = 1 + M/(2*r)
A = 4*sp.pi*r**2*psi**4
# 共形平坦 h = ψ^4 δ の座標球の平均曲率: H = (2/(r ψ^2)) (1 + 2 r ψ'/ψ)
H = 2/(r*psi**2)*(1 + 2*r*sp.diff(psi, r)/psi)
mH = sp.sqrt(A/(16*sp.pi))*(1 - H**2*A/(16*sp.pi))
check("G7 Hawking mass = M (G = c = 1)", mH - M)

# G8 T8.11 の δ(n) = E_ij n^i n^j d^2/(12 c^2) を向きで平均すると E_ii/3 ── Raychaudhuri の焦点項 R_00 の 1/3
n1, n2, n3 = sp.symbols('n1 n2 n3')
Eij = sp.Matrix(3, 3, sp.symbols('E11 E12 E13 E12 E22 E23 E13 E23 E33'))
ph, ps = sp.symbols('phi psi_', real=True)
nvec = sp.Matrix([sp.sin(ps)*sp.cos(ph), sp.sin(ps)*sp.sin(ph), sp.cos(ps)])
quad = (nvec.T*Eij*nvec)[0]
avg = sp.integrate(sp.integrate(quad*sp.sin(ps), (ph, 0, 2*sp.pi)), (ps, 0, sp.pi))/(4*sp.pi)
check("G8 <E_ij n n> = trace/3", avg - Eij.trace()/3)

import numpy as np
# G9 方程式の水準で: 回転面の H = 0（r r'' = 1 + r'^2）を z = i t で回すと NG の輪 r r̈ = -(1 - ṙ^2)
t=sp.symbols('t'); r=sp.Function('r')  # 上の r は使わない
z=sp.I*t  # r(z) = r(t) で dz = i dt → d/dz = -i d/dt
rp = -sp.I*sp.diff(r(t),t); rpp = -sp.diff(r(t),t,2)
euc = r(t)*rpp - (1 + rp**2)            # Euclid の極小曲面
lor = r(t)*sp.diff(r(t),t,2) + (1 - sp.diff(r(t),t)**2)   # NG の輪
check("G9 Wick maps minimal-surface ODE to NG ODE", sp.expand(euc + lor))

# G10 Schwarzschild: アイコナールを満たす S = -E t + W(r) の勾配の流れは測地線
tt,rr,M,E,m=sp.symbols('t r M E m',positive=True)
f=1-2*M/rr; X=[tt,rr]; g=sp.diag(-f,1/f); gi=g.inv()
Wp=sp.sqrt(E**2-m**2*f)/f
dS=sp.Matrix([-E,Wp])
check("G10a eikonal g^{mn} dS dS = -m^2", (dS.T*gi*dS)[0]+m**2)
u_lo=dS/m; u_up=gi*u_lo
Gam=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(2))/2 for c in range(2)] for b in range(2)] for a in range(2)]
acc=[sp.simplify(sum(u_up[mu]*(sp.diff(u_lo[nu],X[mu])-sum(Gam[l][mu][nu]*u_lo[l] for l in range(2))) for mu in range(2))) for nu in range(2)]
check("G10b acceleration a_t = 0", acc[0]); check("G10c acceleration a_r = 0", acc[1])

# G11 球対称な物質: h = dr^2/(1-2m(r)/r) + r^2 dΩ。スカラー曲率 R、Hawking 質量、IMCF の dm/dt と Geroch の式
r_,th,ph=sp.symbols('r theta phi',positive=True); mf=sp.Function('m')(r_)
Y=[r_,th,ph]; h=sp.diag(1/(1-2*mf/r_), r_**2, r_**2*sp.sin(th)**2); hi=h.inv()
G=[[[sum(hi[a,d]*(sp.diff(h[d,b],Y[c])+sp.diff(h[d,c],Y[b])-sp.diff(h[b,c],Y[d])) for d in range(3))/2 for c in range(3)] for b in range(3)] for a in range(3)]
def Ric(b,c):
    return sum(sp.diff(G[a][b][c],Y[a]) - sp.diff(G[a][b][a],Y[c]) + sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(3)) for a in range(3))
Rs=sp.simplify(sum(hi[b,c]*Ric(b,c) for b in range(3) for c in range(3)))
check("G11a scalar curvature R = 4 m'/r^2", Rs - 4*sp.diff(mf,r_)/r_**2)
H=2/r_*sp.sqrt(1-2*mf/r_); A=4*sp.pi*r_**2
mH=sp.sqrt(A/(16*sp.pi))*(1-H**2*A/(16*sp.pi))
check("G11b Hawking mass = Misner-Sharp m(r)", mH-mf)
drdt=sp.sqrt(1-2*mf/r_)*(1/H)          # 法線速度 1/H を固有距離で
check("G11c IMCF dr/dt = r/2", drdt-r_/2)
lhs=sp.diff(mf,r_)*drdt
rhs=sp.sqrt(A)/(16*sp.pi)**sp.Rational(3,2)*Rs*A   # 球では Å = 0, ∇H = 0
check("G11d dm_H/dt = sqrt(A)/(16π)^{3/2} ∫R dμ", lhs-rhs)

# G12 平坦な R^3 の非球面の回転面を IMCF で数値的に流し、dm_H/dt と sqrt(A)/(16π)^{3/2} ∫(2|∇H|²/H² + |Å|²) を比べる
def geom(rho,zz,s):
    d=lambda y: np.gradient(y,s,edge_order=2)
    r1,z1=d(rho),d(zz); r2,z2=d(r1),d(z1); L=np.hypot(r1,z1)
    k1=-(r1*z2-z1*r2)/L**3; k2=(-z1/L)/rho
    Hh=k1+k2; dmu=2*np.pi*rho*L
    nu=np.stack([-z1/L, r1/L])
    return Hh,k1,k2,L,dmu,nu
def integ(y,s): return (np.trapezoid(y,s) if hasattr(np,"trapezoid") else np.trapz(y,s))
def mhawk(rho,zz,s):
    Hh,k1,k2,L,dmu,nu=geom(rho,zz,s); A=integ(dmu,s)
    return np.sqrt(A/(16*np.pi))*(1-integ(Hh**2*dmu,s)/(16*np.pi))
def test(rho,zz,s,dt=1e-5):
    Hh,k1,k2,L,dmu,nu=geom(rho,zz,s)
    assert (Hh>0).all()
    def step(sg):
        return rho+sg*dt*nu[0]/Hh, zz+sg*dt*nu[1]/Hh
    num=(mhawk(*step(1),s)-mhawk(*step(-1),s))/(2*dt)
    A=integ(dmu,s); gradH=np.gradient(Hh,s,edge_order=2)/L
    Q=integ((2*gradH**2/Hh**2 + 0.5*(k1-k2)**2)*dmu,s)
    return num, np.sqrt(A)*Q/(16*np.pi)**1.5
N=20001; s=np.linspace(1e-4,np.pi-1e-4,N)
shapes={"prolate a=1,b=1.6":(np.sin(s),1.6*np.cos(s)),
        "oblate a=1.5,b=1":(1.5*np.sin(s),np.cos(s)),
        "bumpy":(np.sin(s)*(1+0.12*np.cos(2*s)),np.cos(s)*(1-0.05*np.cos(2*s)))}
for k,(a,b) in shapes.items():
    num,form=test(a,b,s); rel=abs(num-form)/abs(form)
    print(f"G12 {k}: dm/dt numeric {num:.6e}  formula {form:.6e}  rel {rel:.1e}")
    ok.append((f'G12 {k}', rel<1e-3))

# G12 の感度: 係数を変えた式は外れる（記録用、判定には入れない）
for k,(a,b) in shapes.items():
    Hh,k1,k2,L,dmu,nu=geom(a,b,s); A=integ(dmu,s); gH=np.gradient(Hh,s,edge_order=2)/L
    num,_=test(a,b,s)
    errs=[abs(np.sqrt(A)*integ((cg*gH**2/Hh**2+ca*0.5*(k1-k2)**2)*dmu,s)/(16*np.pi)**1.5-num)/num for cg,ca in [(1,1),(2,0.5),(2,2),(0,1)]]
    print(f"  {k}: wrong-coefficient variants rel err min {min(errs):.1e}")

print(f"\n{sum(o for _, o in ok)}/{len(ok)} OK")
