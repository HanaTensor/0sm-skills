"""壁練 2026-12-14: #1 の grad sin を起点に、勾配流・平均曲率流と 0SM／GR の接点を検算する。
G1–G8。sympy のみ。"""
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

print(f"\n{sum(o for _, o in ok)}/{len(ok)} OK")
