"""幹 T4 の T4.14（2026-12-14 同日の追記）: 場を置かずに、光子球の表面そのものの曲がりに結合 ½ で結ぶ。
回転面の Gauss–Bonnet: 極を含む帽子の ∫K dA = 2π(1 − dr/ds)。結合 ½ の接続 A_curv(θ) = ½(1 − dr/ds)。
球では A_curv = ½(1 − cos θ) ＝ Berry 単極 ½（#48）と一致し、扁長楕円体では別物になる。
単位 ħ = m = c = e = 1、λ̄ = 1、粒の運動量 p = mc/2。numpy・scipy。
  C1 帽子の曲率積分 = 2π(1 − r')、半球は形に依らず 2π
  C2 極と赤道の曲率、比 (a/λ̄)⁴
  C3 曲率の道: 赤道で折り返し |L_z| = ħ/2 ── ただし a/λ̄ < 3 に限る（a/λ̄ > 3 では赤道の手前で折り返す）
  C4 曲率の道の軸射影は単振動でない（弱点）
  C5 三つの候補（#67 の螺旋に要る量・曲率 × ½・Berry）は赤道で ½ にそろい、途中で分かれる
  C6 ローレンツ収縮の数
  C7 境目 a/λ̄ = 3: 折り返しの条件 sin θ + r'(θ) = 1 が θ = 30° で接する（閉じた式）: ホースの π/2 を乗る観測者に真球とする γ、#15 の γ = 1 + a
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
lb, p = 1.0, 0.5
ok = []
def chk(name, cond, msg):
    ok.append(bool(cond)); print(f"  [{'OK' if cond else 'NG'}] {name}: {msg}")

def shape(a):
    E  = lambda t: a*a*np.sin(t)**2 + lb*lb*np.cos(t)**2
    rp = lambda t: lb*np.cos(t)/np.sqrt(E(t))                     # dr/ds
    K  = lambda t, h=1e-5: -((rp(t+h) - rp(t-h))/(2*h)/np.sqrt(E(t)))/(lb*np.sin(t))   # K = −r''/r
    return E, rp, K

def geo(a, Afun, t0, smax, ms=2e-3):
    E  = lambda t: a*a*np.sin(t)**2 + lb**2*np.cos(t)**2
    Et = lambda t: 2*(a*a - lb**2)*np.sin(t)*np.cos(t)
    G  = lambda t: lb**2*np.sin(t)**2
    Gt = lambda t: 2*lb**2*np.sin(t)*np.cos(t)
    F  = lambda t, h=1e-7: (Afun(t+h) - Afun(t-h))/(2*h)
    def rhs(s, y):
        t, ph, tp, pp = y; e, g, f = E(t), G(t), F(t)
        return [tp, pp, -(Et(t)*tp*tp - Gt(t)*pp*pp)/(2*e) + f*pp/(p*e), -(Gt(t)*tp*pp)/g - f*tp/(p*g)]
    vphi = -Afun(t0)/(p*lb*np.sin(t0))                           # J_z = L_z + A = 0（軸上の核から出る）
    vth = np.sqrt(max(1 - vphi**2, 0))
    turn = lambda s, y: y[2]; turn.terminal = True; turn.direction = -1
    sol = solve_ivp(rhs, [0, smax], [t0, 0.0, vth/np.sqrt(E(t0)), vphi/np.sqrt(G(t0))],
                    rtol=1e-11, atol=1e-13, max_step=ms, dense_output=True, events=turn)
    return sol, G

shapes = [("球 a = λ̄", 1.0), ("ホース a = π/2", np.pi/2), ("長いホース a = 3", 3.0)]
print("== C1 帽子の曲率積分（Gauss–Bonnet）")
for name, a in shapes:
    E, rp, K = shape(a)
    for th in [np.pi/4, np.pi/2]:
        cap = quad(lambda t: K(t)*2*np.pi*lb*np.sin(t)*np.sqrt(E(t)), 1e-6, th, limit=200)[0]
        chk(f"{name} θ≤{np.degrees(th):.0f}°", abs(cap - 2*np.pi*(1 - rp(th))) < 1e-6,
            f"∫K dA = {cap/np.pi:.6f}π, 2π(1 − r') = {2*(1 - rp(th)):.6f}π")

print("== C2 極と赤道の曲率（扁長: 極 a²/λ̄⁴、赤道 1/a²）")
for name, a in shapes:
    E, rp, K = shape(a); Kp, Ke = K(1e-3), K(np.pi/2)
    chk(name, abs(Kp - a*a) < 1e-3*a*a and abs(Ke - 1/a**2) < 1e-6,
        f"K(極) = {Kp:.4f}, K(赤道) = {Ke:.4f} λ̄⁻², 比 {Kp/Ke:.3f}（(a/λ̄)⁴ = {a**4:.3f}）")

print("== C3・C4 曲率の道（A_curv = ½(1 − r')）: 赤道で折り返すか、軸射影は単振動か")
for name, a in shapes[:2] + [("a = 2.9", 2.9), ("a = 3.2（境目の外）", 3.2)]:
    E, rp, K = shape(a); Ac = lambda t: 0.5*(1 - rp(t))
    sol, G = geo(a, Ac, 1e-4, 40)
    sT = sol.t_events[0][0]; yT = sol.y_events[0][0]
    t = yT[0]; Lz = abs(p*G(t)*yT[3])
    expect_eq = a < 3
    chk(name + " 折り返し", (abs(t - np.pi/2) < 1e-6 and abs(Lz - 0.5) < 1e-6) if expect_eq else (t < np.radians(60) and Lz < 0.45),
        f"極角 {np.degrees(t):.5f}°, |L_z| = {Lz:.6f} ħ, A→赤道 {sT:.4f} λ̄/c")
    ss = np.linspace(0, sT, 20001); th = sol.sol(ss)[0]; lin = (np.pi/2)*ss/sT
    dev = np.degrees(np.max(np.abs(th - lin)))
    if expect_eq:
        chk(name + " 射影（単振動でないことを確かめる）", dev > 5, f"θ の一様からのずれ 最大 {dev:.1f}°")

print("== C5 三つの候補（ホース a = π/2、v_p = 0.04047c）")
a = np.pi/2; E, rp, K = shape(a); Om = 0.04047/a
Ah = lambda t: p*lb*np.sin(t)*np.sqrt(1 - Om*Om*E(t))
Ac = lambda t: 0.5*(1 - rp(t)); Ab = lambda t: 0.5*(1 - np.cos(t))
for th in [0.01, 0.3, 1.0, np.pi/2]:
    print(f"   θ = {th:.2f}: 螺旋 {Ah(th):.5f}  曲率 × ½ {Ac(th):.5f}  Berry {Ab(th):.5f}")
chk("赤道で曲率 = Berry = ½", abs(Ac(np.pi/2) - 0.5) < 1e-12 and abs(Ab(np.pi/2) - 0.5) < 1e-12, "")
chk("球では曲率 × ½ = Berry（全域）", max(abs(0.5*(1 - shape(1.0)[1](t)) - Ab(t)) for t in np.linspace(0.01, 3.1, 300)) < 1e-12, "")
chk("ホースでは別物", abs(Ac(1.0) - Ab(1.0)) > 0.05, f"θ = 1 で {Ac(1.0):.4f} と {Ab(1.0):.4f}")

print("== C6 ローレンツ収縮の数")
b1 = np.sqrt(1 - (2/np.pi)**2); aE = 0.00115965218; b2 = np.sqrt(1 - 1/(1 + aE)**2)
chk("π/2 を真球にする γ = π/2", abs(b1 - 0.77118) < 1e-4, f"β = {b1:.5f}（今ある速さ 0.04047・≈1 のどれとも合わない）")
chk("ひずみ 1 + a（#15 の γ = 1 + a）", abs(b2 - 0.04812) < 1e-4, f"β = {b2:.5f}")
print("== C7 境目 a/λ̄ = 3（閉じた式）と、それより内側で根が無いこと（格子）")
import sympy as sp
T, A = sp.symbols('T A', positive=True)
fs = sp.sin(T) + sp.cos(T)/sp.sqrt(A**2*sp.sin(T)**2 + sp.cos(T)**2)
v0 = sp.simplify(fs.subs({A: 3, T: sp.pi/6})); v1 = sp.simplify(sp.diff(fs, T).subs({A: 3, T: sp.pi/6}))
chk("a = 3 で θ = 30° に接する", v0 == 1 and v1 == 0, f"f = {v0}, f' = {v1}")
th = np.linspace(0.02, np.pi/2 - 0.02, 100001)
inner = all(np.min(np.sin(th) + np.cos(th)/np.sqrt(aa*aa*np.sin(th)**2 + np.cos(th)**2)) > 1 for aa in np.linspace(1.0, 2.99, 200))
chk("1 ≤ a/λ̄ < 3 では途中で折り返さない", inner, "ホース π/2 は内側")
print(f"\n{sum(ok)}/{len(ok)} OK")
