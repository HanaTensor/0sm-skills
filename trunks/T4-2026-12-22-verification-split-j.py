"""幹 T4 の K10 の条件①③: 全スピン 1/2 を厳密に保つ三状態の鎖 A - 光子球 - B。numpy のみ。hbar = 1、θ は #1 の全角。
中間状態 = 光子球の全角運動量 j（スピン 1 ＋ 軌道）⊗ 本体 K（核のスピン 1/2 ＋ 本体の回転 R）を J = 1/2, M = +1/2 に合成。"""
import numpy as np
def ok(name, v, tol=1e-9): print("OK " if abs(v) < tol else "NG ", name, f"{v:.1e}")
def J(j):
    m = np.arange(j, -j-1, -1); p = np.diag(np.sqrt(np.maximum(j*(j+1)-m[1:]*(m[1:]+1), 0)), 1).astype(complex)
    return [(p+p.T)/2, (p-p.T)/2j, np.diag(m).astype(complex)]
kr = np.kron; ev = lambda O, v: (v.conj()@O@v).real
def middle(j, R, K):
    a, b, c = J(j), J(R), J(.5); E = [np.eye(len(q[0])) for q in (a, b, c)]
    P = [kr(kr(q, E[1]), E[2]) for q in a]; Ro = [kr(kr(E[0], q), E[2]) for q in b]; s = [kr(kr(E[0], E[1]), q) for q in c]
    Kv = [x+y for x, y in zip(Ro, s)]; T = [x+y for x, y in zip(P, Kv)]; T2 = sum(q@q for q in T); K2 = sum(q@q for q in Kv)
    w, v = np.linalg.eigh(T2+100*K2+1e4*T[2]); i = np.where(abs(w-(.75+100*K*(K+1)+5e3)) < 1e-6)[0]; assert len(i) == 1
    return v[:, i[0]], P[2], Kv[2], Ro[2], s[2], T2
def chain(j, R, K, gB=1., D=0.):
    v, P, Kz, _, _, T2 = middle(j, R, K); d = len(v); N = 4+d; H = np.zeros((N, N), complex); H[4:, 4:] = D*np.eye(d)
    for k, g in ((0, 1.), (2, gB)): H[k, 4:] = g*v.conj(); H[4:, k] = g*v
    LK, Lg, J2 = (np.zeros((N, N), complex) for _ in range(3)); LK[:4, :4] = np.diag([.5, -.5, .5, -.5]); LK[4:, 4:] = Kz; Lg[4:, 4:] = P
    J2[:4, :4] = .75*np.eye(4); J2[4:, 4:] = T2; th = np.linspace(0, 2*np.pi, 401); w, u = np.linalg.eigh(H); p0 = np.eye(N)[0]
    psi = u@(np.exp(-1j*np.outer(w, th/2**.5))*(u.conj().T@p0)[:, None]); e = lambda O: np.real(np.sum(psi.conj()*(O@psi), 0))
    q = np.abs(psi)**2; return th, q[:2].sum(0), q[2:4].sum(0), q[4:].sum(0), e(LK), e(Lg), e(J2)
print("P1 光子球の取り分（光子一つ分、K = j - 1/2 なら (j+1)/3）")
for j, R, K in ((1, 0, .5), (2, 1, 1.5), (2, 2, 1.5), (3, 2, 2.5)):
    v, P, Kz, Rz, s, T2 = middle(j, R, K); ok(f"  j={j} R={R} K={K}: 光子球 {ev(P,v):+.4f} 本体 {ev(Kz,v):+.4f}", ev(P, v)-(j+1)/3)
for j, R, K in ((1, 0, .5), (2, 1, 1.5), (2, 2, 1.5)):
    th, pA, pB, pg, LK, Lg, J2 = chain(j, R, K); sn = np.sin(th)**2
    ok(f"P2 j={j} R={R}: 割合 = cos^4(θ/2), sin^2θ/2, sin^4(θ/2)", max(abs(pA-np.cos(th/2)**4).max(), abs(pg-.5*sn).max(), abs(pB-np.sin(th/2)**4).max()))
    ok(f"P3 j={j} R={R}: L_核+L_光 = 1/2 と J^2 = 3/4", max(abs(LK+Lg-.5).max(), abs(J2-.75).max()))
    ok(f"P4 j={j} R={R}: L_光 = {(j+1)/6:.4f} sin^2θ", abs(Lg-(j+1)/6*sn).max())
for lab, kw in (("離調 0.5g", dict(D=.5)), ("g_B = 0.8 g_A", dict(gB=.8))):
    th, pA, pB, pg, LK, Lg, J2 = chain(2, 1, 1.5, **kw); print(f"P5 {lab}: 割合の sin^2θ/2 からのずれ {abs(pg-.5*np.sin(th)**2).max():.3f}、P_B の最大 {pB.max():.3f}"); ok("   保存は保たれる", max(abs(LK+Lg-.5).max(), abs(J2-.75).max()))
print("P6 一往復の平均の g（光子球の磁気モーメント 0、核のスピン g = 2、本体の回転 g_R）")
for j, R, K in ((1, 0, .5), (2, 1, 1.5), (2, 2, 1.5)):
    v, P, Kz, Rz, s, T2 = middle(j, R, K); print(f"   j={j} R={R}: g_R=0 → {2*(.75+.5*ev(s,v)):.3f}、g_R=1 → {2*(.75+.25*(2*ev(s,v)+ev(Rz,v))):.3f}")
