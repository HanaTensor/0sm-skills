"""光圧の受け入れ試験の案（2026-12-29 の棚卸し §4）で使う式と数値の検算。

恒等式 1 = cos^4(θ/2) + sin^4(θ/2) + (1/2) sin^2 θ を、
核 A のエネルギー E_A、核 B のエネルギー E_B、受け渡し中のエネルギー K と読む（E0 = 1）。
ここで確かめるのは微分の恒等式と数値だけで、物理の読み（どの式が力か）は確かめていない。
"""
import math
import sympy as sp

th = sp.symbols('theta', real=True)
EA = sp.cos(th/2)**4
EB = sp.sin(th/2)**4
K = sp.Rational(1, 2)*sp.sin(th)**2

ok = True
def check(name, expr):
    """記号で 0 になることを確かめ、あわせて 1000 点の数値でも確かめる。"""
    global ok
    sym = sp.simplify(sp.expand(expr.rewrite(sp.exp))) == 0
    f = sp.lambdify(th, expr, 'math')
    num = max(abs(f(-7.0 + 14.0*k/999)) for k in range(1000)) < 1e-12
    good = bool(sym) and num
    ok &= good
    print(('OK   ' if good else 'FAIL ') + name + f'   [記号: {bool(sym)}, 数値: {num}]')

check('恒等式 E_A + E_B + K = 1', EA + EB + K - 1)
Pout = -sp.diff(EA, th)          # 核 A が手放す率（θ あたり）
Pin = sp.diff(EB, th)            # 核 B が受け取る率
check('P_out = cos^2(θ/2) sin θ', Pout - sp.cos(th/2)**2*sp.sin(th))
check('P_in  = sin^2(θ/2) sin θ', Pin - sp.sin(th/2)**2*sp.sin(th))
check('P_out + P_in = sin θ  （#1 の勾配 d(E_B − E_A)/dθ と同じ量）', Pout + Pin - sp.sin(th))
check('d(E_B − E_A)/dθ = sin θ', sp.diff(EB - EA, th) - sp.sin(th))
check('P_out − P_in = dK/dθ = sin θ cos θ', Pout - Pin - sp.diff(K, th))
check('dK/dθ = (1/2) sin 2θ', sp.diff(K, th) - sp.sin(2*th)/2)

# 数値（CODATA 2022）
c = 299792458.0
h = 6.62607015e-34
me = 9.1093837139e-31
beta = 0.04047
E0 = me*c**2
lamC = h/(me*c)
d = lamC/2
omega = 2*math.pi*beta*c/lamC     # 一往復（A→B→A）で θ が 2π 進む。一往復の道のりは λ_C
print()
print(f'E0 = m_e c^2 = {E0:.6e} J,  λ_C = {lamC:.6e} m,  d = λ_C/2')
print(f'ω d / c = π β = {omega*d/c:.6f}   (π β = {math.pi*beta:.6f})')
F_cav = E0/lamC                    # (II) 行き来する光の圧力 K/d の最大値（θ = π/2）
F_one = omega*E0/c                 # (I) 片道の流れの反跳と押し (ω/c) E0 sin θ の最大値
print(f'(II) K/d の最大 = E0/λ_C            = {F_cav:.6e} N')
print(f'(I)  (ω/c) E0 の最大 = 2πβ E0/λ_C   = {F_one:.6e} N   比 (I)/(II) = {F_one/F_cav:.6f} = 2πβ')
print(f'(I)′ 運び手の速さが βc のとき (×β)  = {beta*F_one:.6e} N')
print(f'E0 sin θ を力にする長さ: c/ω = λ_C/(2πβ) = {c/omega:.6e} m（速さ βc なら c²/(ω βc) = {c/omega/beta:.6e} m）')
print()
print('内部の線の量子 E = h ν_ZB = β m_e c^2（約 %.2f keV）1 個が持つ運動量の三つの読み（m_e c を 1 として）' % (beta*E0/1.602176634e-16))
print(f'  真空の運動量   E/c            = {beta:.5f}   （#67 の 456 行が使う値）')
print(f'  媒質の運動量   n_ph E/c       = {1.0:.5f}   （正準・Minkowski 型。#67 の 305・478 行。n_ph = 1/β）')
print(f'  運動の運動量   E/(n_g c)=Ev/c² = {beta**2:.6f}  （Abraham 型。四重極の草稿の帳簿が要る形。n_g = 1/β）')
print(f'  正準 / 運動 = n_ph n_g = 1/β² = {1/beta**2:.1f}')
print()
print('受け渡し中のエネルギー K の最大値 E0/2（量子 %.2f 個）が持つ運動量（m_e c を 1 として）' % (0.5/beta))
print(f'  真空 K/c = {0.5:.5f},   媒質 K/(βc) = {0.5/beta:.5f},   運動 Kβ/c = {0.5*beta:.5f}')
print()
print('エネルギーの流れ P = ω E0 sin θ（核 A が手放す率と核 B が受け取る率の和）を力に直すと（最大値）')
print(f'  真空   P/c        = {F_one:.4e} N')
print(f'  媒質   n_ph P/c   = {F_one/beta:.4e} N')
print(f'  運動   P/(n_g c)  = {F_one*beta:.4e} N')
print(f'  比べる相手: K/d の最大 = E0/λ_C = {F_cav:.4e} N')
lbar = lamC/(2*math.pi)
print(f'  #1 の勾配 E0 sin θ を力に直す長さ（幹 T1.10 の未決の一歩）。換算コンプトン波長 λ_C/2π = {lbar:.4e} m を 1 として')
print(f'    媒質 βc/ω = {beta*c/omega/lbar:.6f},   真空 c/ω = {c/omega/lbar:.4f} (= 1/β),   運動 c/(βω) = {c/(beta*omega)/lbar:.2f} (= 1/β²)')
print()
print('運搬の読み（A を出て B に着く）の限界')
EB = math.sin(omega*d/(2*c))**4
print(f'  光が d を渡る時間 d/c のあいだに θ は ω d/c = πβ = {omega*d/c:.5f} 進む')
print(f'  その時刻までに恒等式が核 B に置くエネルギー E0 sin^4(πβ/2) = {EB:.3e} E0 = {EB*E0/1.602176634e-19:.2f} eV')
print(f'  速さ βc の担い手が d を渡る時間は ω d/(βc) = {omega*d/(beta*c)/math.pi:.6f} π（ちょうど半周期）')
# K を線密度 K/d、速さ βc の一様な流れと読んだとき、半周期に運べるエネルギー
N = 200000
tot = sum(0.5*math.sin(math.pi*(k+0.5)/N)**2 for k in range(N))*(math.pi/N)   # ∫_0^π K dθ / E0
carried = tot*beta*c/(d*omega)
print(f'  K を線密度 K/d・速さ βc の一様な流れと読むと、半周期に運べるのは {carried:.6f} E0（恒等式が要るのは 1 E0）')
print()
print('L0 の下調べ: ディラック方程式の静止解（p = 0）の正負二つの枝の重ね合わせ（標準の物理）')
t, w, m, cc, hb = sp.symbols('t omega m c hbar', positive=True)
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2')          # 複素の振幅
I2 = sp.eye(2); Z2 = sp.zeros(2)
sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
alpha = [sp.Matrix(sp.BlockMatrix([[Z2, s_], [s_, Z2]])) for s_ in sig]
betaM = sp.Matrix(sp.BlockMatrix([[I2, Z2], [Z2, -I2]]))
H = betaM*m*cc**2                                   # p = 0 のハミルトニアン
psi = sp.Matrix([a1*sp.exp(-sp.I*w*t), a2*sp.exp(-sp.I*w*t), b1*sp.exp(sp.I*w*t), b2*sp.exp(sp.I*w*t)])
psid = psi.H
def chk2(name, cond):
    global ok
    ok &= bool(cond)
    print(('OK   ' if cond else 'FAIL ') + name)
# ω = m c²/ħ のとき ψ は iħ ∂_t ψ = H ψ を満たす
res = sp.simplify((sp.I*hb*sp.diff(psi, t) - H*psi).subs(w, m*cc**2/hb))
chk2('ψ は iħ ∂ψ/∂t = βmc² ψ を満たす（ω = mc²/ħ）', res == sp.zeros(4, 1))
rho = sp.simplify((psid*psi)[0])
chk2('密度 ψ†ψ は時間に依らない', sp.simplify(sp.diff(rho, t)) == 0)
u = sp.simplify(((sp.I*hb/2)*(psid*sp.diff(psi, t) - sp.diff(psid, t)*psi))[0])
chk2('エネルギー密度（対称化した形）は時間に依らない', sp.simplify(sp.diff(u, t)) == 0)
# 対称なテンソルの運動量密度 T^{0i} ∝ ψ†{α_i, H}ψ（一様な状態では空間微分の項は零）
anti = [sp.simplify(alpha[i]*H + H*alpha[i]) for i in range(3)]
chk2('{α_i, βmc²} = 0 なので、運動量密度（＝エネルギーの流束 / c²）は恒等的に零', all(A == sp.zeros(4) for A in anti))
j = [sp.simplify((psid*alpha[i]*psi)[0]) for i in range(3)]
osc = any(sp.simplify(sp.diff(ji, t)) != 0 for ji in j)
chk2('流れ c ψ†α_i ψ は振動する（振動数 2mc²/ħ。交差項 a* b e^{2iωt} だけから成る）', osc)
comm = [sp.simplify(H*alpha[i] - alpha[i]*H) for i in range(3)]
chk2('[H, α_i] ≠ 0（速度 cα は保存しない）。一方、自由な電子では [H, p] = 0（運動量は保存する）', all(C != sp.zeros(4) for C in comm))
print('  → 一様な静止解では、エネルギー密度も運動量密度も応力も動かず、振動するのは流れ（速度）だけである。')
print()
print('ALL OK' if ok else 'SOME FAILED')
