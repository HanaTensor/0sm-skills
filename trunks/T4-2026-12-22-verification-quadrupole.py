"""幹 T4 の T4.5・K1 の再点検: 全スピン 1/2 の条件の下での四重極。numpy のみ。hbar = 1、θ は #1 の全角。"""
import numpy as np
def ok(name, v, tol=1e-9): print("OK " if abs(v) < tol else "NG ", name, f"{v:.1e}")
def J(j):
    m = np.arange(j, -j-1, -1); p = np.diag(np.sqrt(np.maximum(j*(j+1)-m[1:]*(m[1:]+1), 0)), 1).astype(complex)
    return [(p+p.T)/2, (p-p.T)/2j, np.diag(m).astype(complex)]
def rotor(Lmax):  # 本体の回転の状態。角運動量と、A-B 軸の単位ベクトル n
    idx = [(l, m) for l in range(Lmax+1) for m in range(-l, l+1)]; k = {q: i for i, q in enumerate(idx)}; N = len(idx)
    nz, Lp, Lz = (np.zeros((N, N), complex) for _ in range(3))
    for (l, m), i in k.items():
        Lz[i, i] = m
        if m < l: Lp[k[l, m+1], i] = np.sqrt(l*(l+1)-m*(m+1))
        if l < Lmax: nz[k[l+1, m], i] = nz[i, k[l+1, m]] = np.sqrt(((l+1)**2-m*m)/((2*l+1)*(2*l+3)))
    q = -(Lp@nz-nz@Lp); h = lambda a: [(a+a.conj().T)/2, (a-a.conj().T)/2j]
    return h(Lp)+[Lz], h(q)+[nz], np.array([a[0] for a in idx])
Lop, n, l = rotor(5); NN = len(l); kr = np.kron
Q = [[n[i]@n[j]-np.eye(NN)*(i == j)/3 for j in range(3)] for i in range(3)]; QQ = sum(Q[i][j]@Q[j][i] for i in range(3) for j in range(3))
def moments(spins, Jt):
    dims = [int(2*s+1) for s in spins]; D = int(np.prod(dims)); T = [kr(q, np.eye(D)) for q in Lop]
    for a, s in enumerate(spins):
        for i, q in enumerate(J(s)): T[i] = T[i]+kr(np.eye(NN), kr(kr(np.eye(int(np.prod(dims[:a]))), q), np.eye(int(np.prod(dims[a+1:])))))
    sel = np.where(np.repeat(l <= 3, D))[0]; w, v = np.linalg.eigh(sum(q@q for q in T)[np.ix_(sel, sel)]); B = v[:, abs(w-Jt*(Jt+1)) < 1e-8]
    f = lambda q: B.conj().T@kr(q, np.eye(D))[np.ix_(sel, sel)]@B
    return max(np.abs(f(Q[i][j])).max() for i in range(3) for j in range(3)), np.linalg.eigvalsh(f(QQ))
m, e = moments((1, .5), .5); ok("G1 J = 1/2 の中の四重極の行列要素はすべて零", m); ok("G2 四重極の二乗 <Q:Q> = 2/3（零でない）", np.abs(e-2/3).max())
for sp, Jt, lab in (((1, .5), 1.5, "J = 3/2"), ((.5, .5), 1, "スピン 1/2 二つの J = 1")): print(f"G3 対照 {lab}: 最大の行列要素 {moments(sp, Jt)[0]:.3f}（零でない）")
c, G, me, h, eV = 299792458., 6.67430e-11, 9.1093837139e-31, 6.62607015e-34, 1.602176634e-19; lc = h/(me*c); w = 2*np.pi*.04047197635*c/lc
for lab, d, P0 in (("λ_C", lc, 1.00e-43), ("λ_C/2", lc/2, 6.28e-45)):
    P = 2*G/(15*c**5)*(me*d*d)**2*w**6*4045/4096; ok(f"G4 軸を固定した古典の出力 d = {lab}: {P:.2e} W（宇宙年齢で {P*4.355e17/eV:.1e} eV）", P/P0-1, 5e-3)
th = np.arange(4096)*2*np.pi/4096; a = np.abs(np.fft.rfft(np.sin(th)**4*(1+np.sin(th)**2)/16)); p = a**2*np.arange(len(a))**6.; p /= p.sum()
ok("G5 エネルギーを分け合う読み: 出力の割合 2ω・4ω・6ω = 11.88・79.11・9.01%", np.abs(p[[2, 4, 6]]-[.118789, .791100, .090111]).max(), 1e-5)
H = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])/2**.5; ww, u = np.linalg.eigh(H); psi = u@(np.exp(-1j*np.outer(ww, th))*u[0][:, None]); rng = np.random.default_rng(0); mx = 0
for _ in range(200):
    O = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)); O = O+O.conj().T; mx = max(mx, np.abs(np.fft.rfft(np.einsum('it,ij,jt->t', psi.conj(), O, psi).real))[3:].max()/4096)
ok("G6 三状態の鎖では、どの観測量の平均にも 2ω より上は無い（無作為 200 個）", mx)
x = (np.arange(200000)+.5)/200000; P2 = (3*x*x-1)/2
ok("G7 半球に一様な軸の <P2> = 0", P2.mean()); ok("G8 半球に余弦の重みの軸の <P2> = 1/4", (2*x*P2).mean()-.25)
