"""幹 T4 の K10（角運動量の分配式・候補）の検算。numpy のみ。角運動量の単位は hbar、θ は #1 の全角。"""
import numpy as np
th = np.linspace(0, 2*np.pi, 200001); c, s = np.cos(th/2), np.sin(th/2)
TA, TB, KE = c**4, s**4, .5*np.sin(th)**2; D = TA - TB
ok = lambda name, v, tol=1e-9: print(("OK " if abs(v) < tol else "NG "), name, f"{v:.1e}")
p = KE; Lk = .5*(1-p) + (-.5)*p; Lg = p
ok("N1 核 + 光子球 = 1/2", np.abs(Lk+Lg-.5).max())
ok("N2 L_核 = D^2/2 = (T_A+T_B-KE)/2", max(np.abs(Lk-D**2/2).max(), np.abs(Lk-(TA+TB-KE)/2).max()))
ok("N3 dL_核/dθ = -(1/2) sin 2θ = D D'", max(np.abs(np.gradient(Lk, th)[1:-1]+.5*np.sin(2*th)[1:-1]).max(), np.abs(D*-np.sin(th)+.5*np.sin(2*th)).max()), 1e-8)
ok("N4 受け渡しの一周期平均 = 0", np.sin(2*th)[:-1].mean())
ok("N5 赤道で L_光 = 1/2、L_核 = 0", abs(np.interp(np.pi/2, th, Lg)-.5)+abs(np.interp(np.pi/2, th, Lk)))
# N6: |核ダウン, 光子 +1> の全スピン 1/2 の割合（1 ⊗ 1/2 を対角化）
def J(j):
    m = np.arange(j, -j-1, -1); q = np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)), 1).astype(complex)
    return (q+q.T)/2, (q-q.T)/2j, np.diag(m).astype(complex)
T = [np.kron(a, np.eye(2)) + np.kron(np.eye(3), b) for a, b in zip(J(1), J(.5))]
w, v = np.linalg.eigh(sum(t@t for t in T)); psi = np.zeros(6); psi[1] = 1
ok("N6 J = 1/2 の割合 = 2/3", (np.abs(v[:, w < 1].conj().T@psi)**2).sum() - 2/3)
# N7: 光子球だけが磁気モーメント（g = 2 相当、μ_B sin^2θ）を持つときの平均は μ_B/2
ok("N7 <μ_光>/μ_B = 1/2", (np.sin(th)**2)[:-1].mean() - .5)
# N8: エネルギー比例の別案では赤道の光子球は 1/4
ok("N8 別案 L_光 = KE/2 の赤道値 = 1/4", np.interp(np.pi/2, th, KE/2) - .25)
