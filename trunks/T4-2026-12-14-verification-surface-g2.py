"""幹 T4 の T4.11（2026-12-14）: 表面の道と g = 2。H1–H5。numpy・scipy。"""
import numpy as np
from scipy.integrate import solve_ivp, quad
c=1.0; lbar=1.0; lamC=2*np.pi*lbar; E0=1.0; hbar=1.0; m=1.0  # 単位: ħ = m = c = 1, λ̄ = 1
beta=0.04047

print("== H1 形に依らず赤道の g = 2、ただし大きさは半径で決まる")
for name,R in [("球 d=λ_C/2 (R=λ_C/4)",lamC/4),("球 R=λ̄",lbar),("ホース赤道 λ̄",lbar)]:
    vp=beta; vperp=np.sqrt(1-vp**2)
    L=(E0/2)*vperp*R; mu=vperp*R/2   # μ を e=1 で、μ_B = 1/2
    print(f"  {name}: L/(ħ/2) = {L/0.5:.4f}, μ/μ_B = {mu/0.5:.4f}, g = {2*mu/L:.4f}")

print("== H2 回転対称な計量の測地線は、軸上の点から出ると巻かない（Clairaut の定数 = 0）")
# 扁長楕円体 x = -(d/2)cos t, r = λ̄ sin t 上の測地線を軸のごく近くから数値積分
a=lamC/4; b=lbar
def geo(s,y):
    t,ph,tp,pp=y
    # 計量 ds² = E(t) dt² + G(t) dφ²,  E = a² sin² t + b² cos² t, G = b² sin² t
    E=a*a*np.sin(t)**2+b*b*np.cos(t)**2; G=b*b*np.sin(t)**2
    Et=2*(a*a-b*b)*np.sin(t)*np.cos(t); Gt=2*b*b*np.sin(t)*np.cos(t)
    tpp=-(Et*tp**2 - Gt*pp**2)/(2*E); ppp=-Gt*tp*pp/G
    return [tp,pp,tpp,ppp]
for eps in [1e-3,1e-5]:
    t0=eps; E=a*a*np.sin(t0)**2+b*b*np.cos(t0)**2
    # 子午線から 30° 傾けて出発
    psi=np.radians(30); G=b*b*np.sin(t0)**2
    y0=[t0,0,np.cos(psi)/np.sqrt(E),np.sin(psi)/np.sqrt(G)]
    sol=solve_ivp(geo,[0,3.0],y0,rtol=1e-10,atol=1e-12,max_step=1e-3)
    t,ph=sol.y[0],sol.y[1]; i=np.argmin(abs(t-np.pi/2))
    print(f"  出発 t0={eps:g}: 赤道までの方位の巻き Δφ = {ph[i]-ph[0]:.3e} rad（Clairaut 定数 r sinψ = {b*np.sin(t0)*np.sin(psi):.1e}）")

print("== H3 #67 のホースの螺旋（速さ c・θ 一様）は面の測地線ではない")
Om=2*beta*c/(lamC/2)   # v_p = (d/2)Ω
th=np.linspace(0.05,np.pi-0.05,7)
r=lbar*np.sin(th); rphid=np.sqrt(c**2-((lamC/4)*Om*np.sin(th))**2-(lbar*Om*np.cos(th))**2)
print("  Clairaut の量 r·v_φ/c（測地線なら一定）:", np.round(r*rphid/c,4))

print("== H4 一往復で平均すると: 電荷が常に粒と回るなら g は 2 にならない")
def avg(f): return quad(f,0,np.pi)[0]/np.pi
rv=lambda t: lbar*np.sin(t)*np.sqrt(c**2-((lamC/4)*Om*np.sin(t))**2-(lbar*Om*np.cos(t))**2)
Eflt=lambda t: 0.5*E0*np.sin(t)**2
g_all=2*avg(lambda t: rv(t)/2)/avg(lambda t: Eflt(t)*rv(t))
g_sin2=2*avg(lambda t: np.sin(t)**2*rv(t)/2)/avg(lambda t: Eflt(t)*rv(t))
print(f"  電荷 e が常に粒に乗る: g_平均 = {g_all:.4f}（解析的には 3）")
print(f"  飛んでいる電荷の割合 = sin²θ（エネルギーの割合の 2 倍）: g_平均 = {g_sin2:.4f}")

print("== H5 Bloch 球の Berry 単極（強さ ½）の中の粒: 軸上から出ても巻く")
# 半径 R の球、単極 qg = ħ/2、粒のエネルギー E = E0/2（交差項の極大）、運動量 p = E/c
R=lbar; p=(E0/2)/c; qg=0.5*hbar
kg=qg/(p*R**2)                      # 測地的曲率
rho=np.arctan(1/(kg*R))             # 円の角半径（cot ρ = κ_g R）
print(f"  κ_g R = {kg*R:.4f}, 円の角半径 ρ = {np.degrees(rho):.2f}°, 到達する最大の極角 = {np.degrees(2*rho):.2f}°")
Lz_eq=p*R                           # 最大の極角で運動は方位だけ
Lz_cons=qg*(1-np.cos(2*rho))        # 保存則 J_z = L_z − qg(1 − cos θ) = 0
print(f"  最大の極角での L_z: 直接 {Lz_eq:.4f}, 保存則から {Lz_cons:.4f}（ħ/2 = 0.5）")
print(f"  μ = e c R / 2 = {c*R/2:.4f}（μ_B = 0.5）→ g = {2*(c*R/2)/Lz_eq:.4f}")
