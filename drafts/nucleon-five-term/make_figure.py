#!/usr/bin/env python3
"""fig_five_terms.png を描く。式は本文の式 (C5)・(P4) のとおり。
実行: python3 make_figure.py（出力は同じフォルダ）"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 13})
GAMMA_P = 2.79284734463                      # μ_p/μ_N（CODATA 2022）
th = np.linspace(0, 2 * np.pi, 1441)
c, s = np.cos(th / 2) ** 2, np.sin(th / 2) ** 2
C5 = [c**2, 2*c**3*s, 4*c**2*s**2, 2*c*s**3, s**2]
P4 = [c**4, 4*c**3*s, 6*c**2*s**2, 4*c*s**3, s**4]
for terms in (C5, P4):
    assert np.allclose(sum(terms), 1)
H, F = r"\frac{\theta}{2}", r"\theta"
LAB = {
    "C5": [r"kernel $A$: $\cos^4" + H + "$", r"link $A$: $\frac{1}{2}\cos^4" + H + r"\,\sin^2\theta$",
           r"middle: $\frac{1}{4}\sin^4\theta$", r"link $B$: $\frac{1}{2}\sin^4" + H + r"\,\sin^2\theta$",
           r"kernel $B$: $\sin^4" + H + "$"],
    "P4": [r"$m=+2$: $\cos^8" + H + "$", r"$m=+1$: $\cos^4" + H + r"\,\sin^2\theta$",
           r"$m=0$: $\frac{3}{8}\sin^4\theta$", r"$m=-1$: $\sin^4" + H + r"\,\sin^2\theta$",
           r"$m=-2$: $\sin^8" + H + "$"],
}
STY = [("#1f5fa8", "-"), ("#5b9bd5", "--"), ("#c0392b", "-"), ("#e08e1b", "--"), ("#2e8b57", "-")]
fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.1), sharey=True)
for ax, name, terms, title in ((axes[0], "C5", C5, "C5: carrier resolved, kernels unchanged"),
                               (axes[1], "P4", P4, "P4: squared identity (spin-2 coherent state)")):
    for y, (col, ls), lab in zip(terms, STY, LAB[name]):
        ax.plot(th, y, color=col, ls=ls, lw=2.3, label=lab)
    for x in (np.pi / 2, 3 * np.pi / 2):
        ax.axvline(x, color="0.35", ls=":", lw=1.3)
    ax.axvline(np.arccos(1 / GAMMA_P), color="#7d3c98", ls="-.", lw=1.4)
    ax.set(title=title, xlim=(0, 2 * np.pi), ylim=(0, 1.0), xlabel=r"$\theta$")
    ax.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi], ["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax.grid(alpha=0.25)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False, fontsize=12.5, handlelength=2.6)
axes[0].set_ylabel(r"fraction of $E_0$")
fig.tight_layout()
fig.savefig(Path(__file__).with_name("fig_five_terms.png"), dpi=300, bbox_inches="tight", pad_inches=0.04)
