"""幹 T3 の T3.14・幹 T4 の T4.12（2026-12-14）: 子午線の平面は運動学では破れない／運ばれる向きのずれ 2π(γ−1) と g−2。M1–M3。numpy・scipy。"""
import numpy as np
from scipy.integrate import solve_ivp
a_e=0.00115965218059; beta=0.04047197635

print("== M1 中心力で球面に拘束された運動は、相対論でも平面に留まる（子午線の平面は破れない）")
def central(t,y,k=1.0):
    x=y[:3]; p=y[3:]; gam=np.sqrt(1+p@p)          # m = c = 1
    v=p/gam; F=-k*x/np.linalg.norm(x)**3
    return np.r_[v,F]
for vz in [0.0,1e-3]:
    x0=np.array([1.0,0,0]); v0=np.array([0,0.6,vz]); g0=1/np.sqrt(1-v0@v0)
    # 円軌道に必要な k を与え、少し外す
    k=g0*(v0@v0)*1.0*1.03
    s=solve_ivp(central,[0,200],np.r_[x0,g0*v0],args=(k,),rtol=1e-11,atol=1e-12)
    X=s.y[:3].T; P=s.y[3:].T; Lv=np.cross(X,P); n=Lv/np.linalg.norm(Lv,axis=1)[:,None]
    print(f"  初速の面外成分 {vz:g}: 軌道面の法線の変化 max|Δn| = {np.max(np.linalg.norm(n-n[0],axis=1)):.1e}（面は動かない）")

print("== M2 等速円運動の Fermi–Walker（Thomas）回転は一周あたり 2π(γ−1)")
def thomas_per_turn(v,N=200000):
    om=1.0; R=v/om; gam=1/np.sqrt(1-v*v)
    T=2*np.pi/om; dt=T/N
    # 4元ベクトル S（S·U = 0）を Fermi–Walker で運ぶ: dS/dτ = (U·S... ) 計量 (+,-,-,-)
    eta=np.diag([1,-1,-1,-1.])
    def U(t): return gam*np.array([1,-v*np.sin(om*t),v*np.cos(om*t),0])
    def A(t): return gam**2*np.array([0,-v*om*np.cos(om*t),-v*om*np.sin(om*t),0])  # dU/dτ
    def rhs(t,S):
        u=U(t); acc=A(t)
        dS_dtau=(S@eta@acc)*u-(S@eta@u)*acc
        dS_dtau=-dS_dtau  # FW: dS/dτ = -(S·A)U + (S·U)A  with (+,-,-,-) → 符号を合わせる
        return dS_dtau/gam   # d/dt = (1/γ) d/dτ
    # 初期のスピン: 静止系の x 軸を実験室に写す
    u0=U(0); s_rest=np.array([0,1,0,0.])
    # ブースト（速度 (0,v,0)）で静止系の x 軸はそのまま
    S0=s_rest
    sol=solve_ivp(rhs,[0,T],S0,rtol=1e-11,atol=1e-13,max_step=dt*50)
    S=sol.y[:,-1]
    # 一周後の静止系（速度は元に戻っている）での向き: 空間成分の角度
    ang=np.arctan2(S[2]/gam,S[1])   # 速度 (0,v,0) のブーストを外して静止系の成分に
    return ang, 2*np.pi*(gam-1), gam
for v in [0.5, beta]:
    ang,pred,gam=thomas_per_turn(v)
    print(f"  v = {v:.5f}c: 数値の回転 {abs(ang):.6e} rad, 2π(γ−1) = {pred:.6e}")

print("== M3 二つのずれの大きさ")
gZB=1/np.sqrt(1-beta**2)
print(f"  γ_ZB − 1 = {gZB-1:.6e}, a_e/√2 = {a_e/np.sqrt(2):.6e}, a_e = {a_e:.6e}")
print(f"  内部の一周あたりの Thomas のずれ 2π(γ_ZB−1) = {2*np.pi*(gZB-1):.6e} rad")
print(f"  g−2 実験: スピンが運動量より一周あたり先へ進む角 2π a γ（γ≈1 で）= {2*np.pi*a_e:.6e} rad")
print(f"  比 = {(gZB-1)/a_e:.6f}（= 1/√2 なら #10 の置き方、1 なら #15 の極大の置き方）")
v_max=np.sqrt(1-1/(1+a_e)**2)
print(f"  γ = 1 + a となる速さ = {v_max:.6f}c（#15 の極大）")
