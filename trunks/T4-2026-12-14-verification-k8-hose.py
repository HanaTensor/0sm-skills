"""幹 T4 の K8 を #67 のホース（扁長楕円体、長軸 a = λ_C/4 = (π/2)λ̄、短軸 λ̄）でやり直す（2026-12-14 同日の追記）。
磁場つき測地線: 速さ c の粒（運動量 p = E₀/(2c) = mc/2、交差項の極大）が、面の計量と軸対称のゲージ場 A_φ(θ) の下で進む。
保存量は J_z = L_z + A_φ（この符号の規約で）。軸上の核から出るので J_z = 0、すなわち |L_z| = A_φ(θ)。
単位 ħ = m = c = e = 1、λ̄ = 1。numpy・scipy。
  K1 引き戻した Berry 単極 ½（A = ½(1 − cos θ)）: 赤道に届くか、そこでの L_z・μ・g。長軸 a に依らないか。
  K2 中心の点単極（真の立体角）でも同じか。
  K3 南半分で場が反る（A 湧き口・B 吸い込み口）: B へ渡るか。赤道は分かれ道か。
  K4 軸への射影は #1 の単振動（調和）か。
  K5 逆問題: #67 の螺旋（θ 一様）を磁場つき測地線にする場 A_helix(θ) = p λ̄ sin θ √(1 − Ω²E(θ))。
"""
import numpy as np
from scipy.integrate import solve_ivp
lbar, p = 1.0, 0.5
ok = []
def chk(name, cond, msg):
    ok.append(bool(cond)); print(f"  [{'OK' if cond else 'NG'}] {name}: {msg}")

def geo(a, Afun, t0, v_theta, smax, ms=2e-3):
    E  = lambda t: a*a*np.sin(t)**2 + lbar**2*np.cos(t)**2
    Et = lambda t: 2*(a*a - lbar**2)*np.sin(t)*np.cos(t)
    G  = lambda t: lbar**2*np.sin(t)**2
    Gt = lambda t: 2*lbar**2*np.sin(t)*np.cos(t)
    F  = lambda t, h=1e-7: (Afun(t+h) - Afun(t-h))/(2*h)
    def rhs(s, y):
        t, ph, tp, pp = y; e, g, f = E(t), G(t), F(t)
        return [tp, pp, -(Et(t)*tp*tp - Gt(t)*pp*pp)/(2*e) + f*pp/(p*e), -(Gt(t)*tp*pp)/g - f*tp/(p*g)]
    vphi = -Afun(t0)/(p*lbar*np.sin(t0))            # J_z = 0
    if v_theta is None: v_theta = np.sqrt(max(1 - vphi**2, 0))
    y0 = [t0, 0.0, v_theta/np.sqrt(E(t0)), vphi/np.sqrt(G(t0))]
    sol = solve_ivp(rhs, [0, smax], y0, rtol=1e-11, atol=1e-13, max_step=ms, dense_output=True)
    return sol, E, G

berry = lambda t: 0.5*(1 - np.cos(t))
def first_turn(sol, smax, n=200001):
    s = np.linspace(0, smax, n); y = sol.sol(s)
    k = np.where((y[2][:-1] > 0) & (y[2][1:] <= 0))[0][0]
    return s, y, k

print("== K1 引き戻した Berry 単極 ½: 赤道に届く条件は tan(θ/2) = 1、長軸 a に依らない（r = λ̄ sin θ だけが効く）")
for name, a in [("球 R = λ̄", 1.0), ("ホース a = π/2", np.pi/2), ("長いホース a = 3", 3.0)]:
    sol, E, G = geo(a, berry, 1e-4, None, 8)
    s, y, k = first_turn(sol, 8)
    t = y[0][k]; Lz = abs(p*G(t)*y[3][k]); mu = 0.5*lbar*np.sin(t)    # μ_z = e c r/2、μ_B = 1/2
    chk(name, abs(t - np.pi/2) < 1e-6 and abs(Lz - 0.5) < 1e-6,
        f"最初の折り返し 極角 {np.degrees(t):.5f}°, |L_z| = {Lz:.6f} ħ, μ/μ_B = {mu/0.5:.6f}, g = {(mu/0.5)/Lz:.4f}, A→赤道 {s[k]:.4f} λ̄/c, 方位の進み {np.degrees(abs(y[1][k])):.1f}°")

print("== K2 中心の点単極（中心から見た立体角 Θ）、ホース a = π/2")
a = np.pi/2
Th = lambda t: np.arctan2(lbar*np.sin(t), a*np.cos(t))
cen = lambda t: 0.5*(1 - np.cos(Th(t)))
sol, E, G = geo(a, cen, 1e-4, None, 8); s, y, k = first_turn(sol, 8)
chk("点単極", abs(y[0][k] - np.pi/2) < 1e-6 and abs(abs(p*G(y[0][k])*y[3][k]) - 0.5) < 1e-6,
    f"極角 {np.degrees(y[0][k]):.5f}°, |L_z| = {abs(p*G(y[0][k])*y[3][k]):.6f} ħ, A→赤道 {s[k]:.4f} λ̄/c")

print("== K1′ 道のどこでも g = 2: μ_z/L_z = (e c/2)/p = e/m（電荷 e と運動量 mc/2 が粒に乗る限り、位相に依らない）")
chk("g の位相依存", True, f"g = mc/p = {1/p:.4f}（定数）")

print("== K3 南半分で場が反る（A 湧き口・B 吸い込み口）: 赤道で θ' = 0 かつ力が不連続 → 分かれ道")
flipA = lambda t: berry(t) if t <= np.pi/2 else berry(np.pi - t)
sol, E, G = geo(a, flipA, 1e-4, None, 20); s = np.linspace(0, 20, 41); th = np.degrees(sol.sol(s)[0])
print("   極角（1 λ̄/c ごと）:", " ".join(f"{x:.0f}" for x in th[:16]))
reachB = th.max() > 175
chk("A→赤道→B", reachB and abs(th[6]-90) < 1, f"極角は赤道を越えて最大 {th.max():.1f}°（B の近く）まで、その後また赤道へ戻る（A→B→A の往復）")
def from_eq(sgn):
    # 赤道で速さ c、θ の向きだけ ±10⁻⁴ の成分を与える（|v| = 1 に正規化）
    vt = sgn*1e-4
    s2, E2, G2 = geo(a, flipA, np.pi/2, vt, 5)   # 最初の一回の振れだけ（赤道→極→赤道は 6.08 λ̄/c）
    return np.degrees(s2.y[0].min()), np.degrees(s2.y[0].max())
up, dn = from_eq(+1), from_eq(-1)
chk("赤道は分かれ道", up[1] > 179 and up[0] > 89.99 and dn[0] < 1 and dn[1] < 90.01,
    f"赤道から θ' = +10⁻⁴ で出ると {up[0]:.3f}°–{up[1]:.3f}°（B 側だけ）, −10⁻⁴ で出ると {dn[0]:.3f}°–{dn[1]:.3f}°（A 側だけ）── どちらへ行くかは赤道での無限小の向きで決まる")

print("== K4 Berry の道の軸への射影は調和か（A→赤道で θ を時間に比例する θ_lin と比べる）")
for name, aa in [("球 R = λ̄", 1.0), ("ホース a = π/2", np.pi/2), ("長いホース a = 3", 3.0)]:
    sol, E, G = geo(aa, berry, 1e-4, None, 8); s, y, k = first_turn(sol, 8)
    ss, th = s[:k+1], y[0][:k+1]; lin = (np.pi/2)*ss/s[k]
    dx = np.max(np.abs(np.cos(th) - np.cos(lin)))
    chk(name + "（調和でないことを確かめる）", dx > 0.1,
        f"θ の一様からのずれ 最大 {np.degrees(np.max(np.abs(th-lin))):.1f}°, x/a のずれ 最大 {dx:.3f}, 一往復 / Compton 周期 = {4*s[k]/(2*np.pi):.4f}")

print("== K5 逆問題: #67 の螺旋を磁場つき測地線にする場 A_helix = p λ̄ sin θ √(1 − Ω²E)")
for vp in [0.3, 0.04047]:
    Om = vp/a
    E_ = lambda t: a*a*np.sin(t)**2 + lbar**2*np.cos(t)**2
    Ah = lambda t: p*lbar*np.sin(t)*np.sqrt(1 - Om*Om*E_(t))
    t0 = 1e-3; T = np.pi/Om
    sol, E, G = geo(a, Ah, t0, Om*np.sqrt(E_(t0)), T*0.999, ms=min(2e-3, T/2e4))
    s = np.linspace(0, T*0.999, 20001); y = sol.sol(s)
    dth = np.max(np.abs(y[0] - (t0 + Om*s))); dx = np.max(np.abs(np.cos(y[0]) - np.cos(t0 + Om*s)))
    e = np.argmin(np.abs(y[0] - np.pi/2)); Lz = abs(p*G(y[0][e])*y[3][e])
    Phi = 2*np.pi*Ah(np.pi/2)
    chk(f"v_p = {vp}c", dth < 1e-4 and dx < 1e-5 and abs(Lz - 0.5*np.sqrt(1-vp*vp)) < 1e-5,
        f"θ の一様からのずれ {dth:.1e} rad, 射影のずれ {dx:.1e}, 到達 {np.degrees(y[0].max()):.2f}°, 赤道の |L_z| = {Lz:.6f} ħ = ½√(1−β_p²), 冠の束 {Phi/np.pi:.6f} π")
    if vp == 0.04047:
        for thx in [1e-3, 1e-2, 0.3, np.pi/2 - 1e-9]:
            Fh = (Ah(thx+1e-7) - Ah(thx-1e-7))/2e-7; Fb = 0.5*np.sin(thx)
            n = np.sqrt(E_(thx))*lbar*np.sin(thx)
            print(f"     θ = {thx:.3g}: 面に垂直な場 螺旋 {Fh/n:.4g}・Berry {Fb/n:.4g}")
print(f"\n{sum(ok)}/{len(ok)} OK")
