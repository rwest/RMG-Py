# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.3
#   kernelspec:
#     display_name: rmg_env18
#     language: python
#     name: python3
# ---

# %% [markdown]
# # CH3CCH + H ⇌ CH3CCH2 in ThInK 1.0 versus its cited source
#
# ThInK 1.0 (Klippenstein et al., Combust. Flame 282, 114501, 2025) cites
# J. A. Miller, J. P. Senosiain, S. J. Klippenstein, Y. Georgievskii, *J. Phys. Chem. A* **112**, 9429 (2008)
# for this rate. That paper says its fits are accurate for 250 K ≤ T ≤ 2500 K.
# Comparing ThInK's PLOG lines with the paper's Table 3 (H + Propyne → CH3CCH2, argon bath gas):
#
# * **760 Torr (1 atm):** the paper's second term has n = −9.11. ThInK has −11.91, which is the
#   paper's 1 Torr value, so it looks like a transcription error.
# * **1 Torr (0.00132 atm):** ThInK's two terms (one with negative A) appear nowhere in the paper;
#   the paper's two terms are both positive. ThInK's sum goes negative at about 320–410 K and is
#   3–5× below the paper at 500–700 K. Wherever it came from, it looks wrong.
# * **30, 7600 and 76000 Torr:** ThInK matches the paper.
#
# Units throughout: cm³ mol⁻¹ s⁻¹. Running this (as a notebook or with `python`) also writes the
# figures as PNG files next to it.

# %% [markdown]
# ## The Chemkin entry
#
# As published, in `ThInK_1_0_Mech.txt` (lines 6437–6449 of the copy in comocheng/RMG-models
# `CombFlame2025_ThinK_1.0`; trailing whitespace removed). Each `PLOG/` line gives a pressure in
# atm, then A (cm³ mol⁻¹ s⁻¹), n and Ea (cal/mol). Two lines at the same pressure are summed. The
# Arrhenius parameters on the reaction line itself are not used when PLOG lines are present; the
# file's header says "The first line in the PLOG expressions is meant to reproduce the 1 atm rate
# constant to the extent possible with a single modified Arrhenius expression."

# %% [raw]
# CH3CCH+H=CH3CCH2                          	2.88E+53  -12.510   16853
#   PLOG/  1.32E-03     -1.36E+53     -13.270        9784/
#   PLOG/  1.32E-03      3.93E+52     -13.090        9655/
#   PLOG/  3.95E-02      3.17E+52     -12.690       14226/
#   PLOG/  3.95E-02      2.59E+45     -11.230        8046/
#   PLOG/  1.00E+00      2.87E+53     -12.510       16853/
#   PLOG/  1.00E+00      6.93E+39     -11.910        7458/
#   PLOG/  1.00E+01      9.52E+51     -11.740       18331/
#   PLOG/  1.00E+01      6.81E+34      -7.290        6722/
#   PLOG/  1.00E+02      4.51E+52     -11.580       22207/
#   PLOG/  1.00E+02      5.65E+29      -5.390        6150/
# ! JA Miller, JP Senosiain, SJ Klippenstein, Y Georgievskii JPCA, 112:9429 (2008).
# ! DH = -34.8

# %% [markdown]
# Proposed fix, using Miller et al. (2008) Table 3 with A converted from cm³ molecule⁻¹ s⁻¹ to
# cm³ mol⁻¹ s⁻¹ (× 6.022 × 10²³) and rounded to three significant figures like the rest of the file.
# Three lines change:
#
# * both 1 Torr (1.32E-03 atm) lines are replaced by the paper's two positive terms;
# * the second 1 atm line's n goes from −11.910 to −9.110.
#
# The 30, 7600 and 76000 Torr lines already match the paper. The CombFlame2025_ThinK_1.0 RMG
# library on this branch has these corrected values.
#
# The reaction line's single 1 atm expression is not used when PLOG lines are present, but the
# published one (2.88E+53 −12.510 16853) reproduces the uncorrected 1 atm PLOG, so it is replaced by
# a new fit to the corrected 1 atm rate (made below, in the Figure 1 section: 300–2500 K, within a
# factor of about 1.9).

# %% [raw]
# CH3CCH+H=CH3CCH2                          	4.28E+42  -9.396   10659
#   PLOG/  1.32E-03      8.85E+51     -13.040       12325/
#   PLOG/  1.32E-03      1.97E+46     -11.910        7456/
#   PLOG/  3.95E-02      3.17E+52     -12.690       14226/
#   PLOG/  3.95E-02      2.59E+45     -11.230        8046/
#   PLOG/  1.00E+00      2.87E+53     -12.510       16853/
#   PLOG/  1.00E+00      6.93E+39      -9.110        7458/
#   PLOG/  1.00E+01      9.52E+51     -11.740       18331/
#   PLOG/  1.00E+01      6.81E+34      -7.290        6722/
#   PLOG/  1.00E+02      4.51E+52     -11.580       22207/
#   PLOG/  1.00E+02      5.65E+29      -5.390        6150/
# ! JA Miller, JP Senosiain, SJ Klippenstein, Y Georgievskii JPCA, 112:9429 (2008).
# ! 1 Torr lines and the second 1 atm n corrected to Table 3 of that paper; first line refit
# ! to the corrected 1 atm rate over 300-2500 K.
# ! DH = -34.8

# %%
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

R = 1.987204  # cal/(mol*K)
NA = 6.02214076e23  # Table 3 gives A in cm^3/(molecule*s)
HERE = Path(__file__).parent if "__file__" in globals() else Path.cwd()
T = np.linspace(250.0, 2500.0, 1000)
x = 1000.0 / T


def arrhenius(A, n, Ea, T):
    return A * T ** n * np.exp(-Ea / (R * T))


def k_sum(terms, T):
    return sum(arrhenius(A, n, Ea, T) for A, n, Ea in terms)


def log10_positive(k):
    """log10 k, with NaN (a gap in the plot) wherever k <= 0."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(k > 0, np.log10(np.where(k > 0, k, 1.0)), np.nan)


def inverse(v):
    with np.errstate(divide="ignore"):  # matplotlib probes v = 0 when setting up the axis
        return 1000.0 / np.asarray(v, dtype=float)


def style_axes(ax, title):
    ax.set_xlabel("1000 / T  (1/K)")
    ax.set_ylabel("log$_{10}$ k   (k in cm$^3$ mol$^{-1}$ s$^{-1}$)")
    ax.set_title(title, fontsize=12)
    top = ax.secondary_xaxis("top", functions=(inverse, inverse))  # T along the top
    top.set_xticks([2500, 1500, 1000, 700, 500, 400, 300, 250])
    top.set_xlabel("T  (K)")
    ax.grid(True, color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines["right"].set_visible(False)


# %% [markdown]
# ## PLOG parameters
#
# Terms by pressure in atm, as (A, n, Ea) in cm³ mol⁻¹ s⁻¹ and cal/mol.
# `THINK` is ThInK 1.0 as published; `MILLER` is Table 3 of Miller et al. (2008), converted from
# cm³ molecule⁻¹ s⁻¹.

# %%
THINK = {
    0.00132: [(-1.36e53, -13.27, 9784.0), (3.93e52, -13.09, 9655.0)],
    0.0395: [(3.17e52, -12.69, 14226.0), (2.59e45, -11.23, 8046.0)],
    1.0: [(2.87e53, -12.51, 16853.0), (6.93e39, -11.91, 7458.0)],
    10.0: [(9.52e51, -11.74, 18331.0), (6.81e34, -7.29, 6722.0)],
    100.0: [(4.51e52, -11.58, 22207.0), (5.65e29, -5.39, 6150.0)],
}
MILLER = {
    0.00132: [(0.147e29 * NA, -13.04, 12325.0), (0.327e23 * NA, -11.91, 7456.0)],
    0.0395: [(0.527e29 * NA, -12.69, 14226.0), (0.430e22 * NA, -11.23, 8046.0)],
    1.0: [(0.476e30 * NA, -12.51, 16853.0), (0.115e17 * NA, -9.11, 7458.0)],
    10.0: [(0.158e29 * NA, -11.74, 18331.0), (0.113e12 * NA, -7.29, 6722.0)],
    100.0: [(0.749e29 * NA, -11.58, 22207.0), (0.938e6 * NA, -5.39, 6150.0)],
}
TORR = {0.00132: "1 Torr", 0.0395: "30 Torr", 1.0: "760 Torr (1 atm)", 10.0: "7600 Torr (10 atm)",
        100.0: "76000 Torr (100 atm)"}

# %% [markdown]
# ## Figure 1: 1 atm
#
# 1. ThInK as published: the two summed PLOG terms at 1 atm, with n₂ = −11.91.
# 2. Corrected: the same with n₂ = −9.11, which equals the paper's Table 3 values.
# 3. The reaction line before the PLOGs (2.88E+53 −12.510 16853). The ThInK file says
#    "The first line in the PLOG expressions is meant to reproduce the 1 atm rate constant to the
#    extent possible with a single modified Arrhenius expression."
#
# 4. A new single-expression line: a modified Arrhenius fit to the corrected 1 atm rate (below).
#
# The published single-expression line lies on top of the uncorrected PLOG: with n₂ = −11.91 the
# second term is negligible. The corrected rate is faster below about 700 K (about 3× at 400 K, 40×
# at 300 K).
#
# ### A new single-expression fit to the corrected 1 atm rate
#
# This uses RMG's `Arrhenius.fit_to_data` (linear least squares on ln k), so it needs an RMG-Py
# environment (`rmgpy` importable). The corrected rate rises to a maximum near 650 K and falls slowly
# below it, which one modified Arrhenius cannot follow everywhere, so the fit range is a compromise:
#
# | fit range (points evenly spaced in 1/T) | worst error within the range |
# |---|---|
# | 250–2500 K (the paper's stated range) | 2.7× |
# | 300–2500 K (used here) | 1.9× |
# | 500–2500 K | 1.07×, but much worse below 500 K |
#
# 300 K is the lowest temperature at which Cantera checks rates, and below about 300 K this reaction
# matters little in combustion. Change `FIT_TMIN` and `FIT_TMAX` to try others. The fitted parameters
# are rounded as they would be written in a Chemkin file, and the plotted line uses the rounded ones.

# %%
from rmgpy.kinetics import Arrhenius

FIT_TMIN, FIT_TMAX, FIT_POINTS = 300.0, 2500.0, 50
T_fit = 1.0 / np.linspace(1.0 / FIT_TMAX, 1.0 / FIT_TMIN, FIT_POINTS)
k_fit_data = k_sum(MILLER[1.0], T_fit) * 1e-6  # cm^3/(mol*s) -> m^3/(mol*s)
fit = Arrhenius().fit_to_data(T_fit, k_fit_data, "m^3/(mol*s)", T0=1)

A_fit = float(f"{fit.A.value_si * 1e6:.2e}")  # cm^3/(mol*s), 3 significant figures
n_fit = round(fit.n.value_si, 3)
Ea_fit = round(fit.Ea.value_si / 4.184)  # J/mol -> cal/mol
T_check = np.linspace(FIT_TMIN, FIT_TMAX, 2000)
ratio = arrhenius(A_fit, n_fit, Ea_fit, T_check) / k_sum(MILLER[1.0], T_check)
worst = np.argmax(np.maximum(ratio, 1 / ratio))
print(f"Chemkin reaction line:  CH3CCH+H=CH3CCH2   {A_fit:.2E}  {n_fit:.3f}   {Ea_fit:d}")
print(f"Worst error over {FIT_TMIN:.0f}-{FIT_TMAX:.0f} K: factor {max(ratio[worst], 1 / ratio[worst]):.2f}"
      f" at {T_check[worst]:.0f} K (fit {'above' if ratio[worst] > 1 else 'below'} the PLOG)")

# %%
k_single = arrhenius(2.88e53, -12.510, 16853.0, T)
series = [
    # (label, k, color, linestyle)
    ("ThInK 1 atm PLOG as published (n$_2$ = −11.91)", k_sum(THINK[1.0], T), "#257de0", ":"),
    ("Corrected (n$_2$ = −9.11, as in Miller 2008 Table 3)", k_sum(MILLER[1.0], T), "#f47230", "--"),
    ("Published single-expression line, 2.88E+53 −12.51 16853", k_single, "#00b894", ":"),
    (f"New single-expression fit, {A_fit:.2E} {n_fit:.3f} {Ea_fit:d}",
     arrhenius(A_fit, n_fit, Ea_fit, T), "#f2a600", "-."),
]
fig, ax = plt.subplots(figsize=(7.5, 5))
for label, k, color, ls in series:
    ax.plot(x, log10_positive(k), color=color, linestyle=ls, linewidth=2, label=label)
style_axes(ax, "CH$_3$CCH + H ⇌ CH$_3$CCH$_2$ at 1 atm (ThInK 1.0)")
ax.legend(frameon=False, fontsize=9, loc="lower left")
fig.tight_layout()
fig.savefig(HERE / "CH3CCH_H_CH3CCH2_1atm.png", dpi=200)
plt.show()

# %% [markdown]
# ## Figure 2: all PLOG pressures
#
# Dotted lines show ThInK as published and dashed lines show Miller et al. (2008) Table 3.
# Each pressure has a distinct color, with darker colors at higher pressures. At 30, 7600 and
# 76000 Torr the two coincide. Where ThInK's 1 Torr sum is not positive, log₁₀ k is undefined and
# the line has a gap. With ThInK's n₂ at 1 atm, the 1 atm rate falls below the 30 Torr rate under
# about 550 K, which is unphysical for an addition reaction.

# %%
PRESSURE_COLORS = ["#FBB647", "#07AF8B", "#0F7DCB", "#A82A40", "#4B2C7A"]

fig, ax = plt.subplots(figsize=(10, 5.5))
for P, color in zip(sorted(THINK), PRESSURE_COLORS):
    ax.plot(x, log10_positive(k_sum(THINK[P], T)), color=color, linestyle=":", linewidth=2)
    ax.plot(x, log10_positive(k_sum(MILLER[P], T)), color=color, linestyle="--", linewidth=2)
style_axes(ax, "CH$_3$CCH + H ⇌ CH$_3$CCH$_2$: ThInK 1.0 vs Miller et al. 2008")

pressure_handles = [Line2D([], [], color=c, linewidth=3, label=TORR[P])
                    for P, c in zip(sorted(THINK), PRESSURE_COLORS)]
style_handles = [
    Line2D([], [], color="#555555", linestyle=":", linewidth=2, label="ThInK 1.0 as published"),
    Line2D([], [], color="#555555", linestyle="--", linewidth=2, label="Corrected (Miller 2008 Table 3)"),
]
leg1 = ax.legend(handles=pressure_handles, title="Pressure", frameon=False, fontsize=9, title_fontsize=9,
                 loc="upper left", bbox_to_anchor=(1.02, 1.0), alignment="left")
ax.add_artist(leg1)
ax.legend(handles=style_handles, frameon=False, fontsize=9, loc="upper left", bbox_to_anchor=(1.02, 0.55))
ax.text(2.79, 9.3, "1 Torr ThInK:\nk ≤ 0 here\n(≈320–410 K)", ha="center", va="center", fontsize=8,
        color="#555555")
fig.tight_layout()
fig.savefig(HERE / "CH3CCH_H_CH3CCH2_all_pressures.png", dpi=200)
plt.show()
