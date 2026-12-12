# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.5
#   kernelspec:
#     display_name: py313
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Zádor & Miller (2015) C3H5O rates in ThInK 1.0: fits versus tabulated rates
#
# ThInK 1.0 (Klippenstein et al., Combust. Flame 282, 114501, 2025) takes 27 rates from
# J. Zádor, J. A. Miller, "Adventures on the C3H5O potential energy surface: OH + propyne, OH + allene
# and related reactions", *Proc. Combust. Inst.* **35**, 181–188 (2015),
# [doi:10.1016/j.proci.2014.05.103](https://doi.org/10.1016/j.proci.2014.05.103).
# The paper's supplementary material includes:
#
# * `mmc3.txt`: a Chemkin file of PLOG fits, each pressure a sum of two modified Arrhenius terms,
#   with a comment giving the fitted temperature range and the fit's mean and maximum error;
# * `mmc2.xlsx`: the master-equation rate coefficients those fits were made to, at 0.001–100 bar
#   and 300–2500 K.
#
# ThInK's A, n and Ea match `mmc3.txt` exactly. The one ThInK difference is that 100 Torr
# (1.313E-01 atm in `mmc3.txt`; 0.133 bar in the table) is written as 1.37E-01 atm in six reactions.
#
# This notebook plots the supplement's PLOG fits (lines) against its tabulated rates (+ markers)
# for the reactions whose fits look worst: some PLOG sums go negative, two pressures repeat
# one expression twice, and one reaction has physically odd parameters. These problems are in the
# paper's fits, not ThInK's transcription.
#
# The supplement files are not in git; they are expected in `zador-miller-2015/supplements/`
# next to this notebook. Running this (as a notebook or with `python`) also writes the figures as
# PNG files next to it.

# %%
import csv
import io
import re
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
from matplotlib.lines import Line2D

R = 1.987204  # cal/(mol*K)
NA = 6.02214076e23
ATM_PER_BAR = 1 / 1.01325
HERE = Path(__file__).parent if "__file__" in globals() else Path.cwd()
SUPP = HERE / "zador-miller-2015" / "supplements"
CHEMKIN = SUPP / "1-s2.0-S1540748914001060-mmc3.txt"
TABLE = SUPP / "1-s2.0-S1540748914001060-mmc2.xlsx"

# %% [markdown]
# ## Reading the supplement
#
# `read_plogs` returns, for each reaction in `mmc3.txt`, its PLOG terms by pressure (atm) as
# (A, n, Ea) in cm³ mol⁻¹ s⁻¹ or s⁻¹ and cal/mol, plus the fitted temperature range and mean/max
# error from the comment on each pressure's second line.
#
# `read_table` returns, for each reaction in `mmc2.xlsx`, k by pressure (bar) and temperature (K),
# in cm³ molecule⁻¹ s⁻¹ or s⁻¹. Cells marked `***` (the paper: "the phenomenological rate
# coefficient does not exist at that temperature") and empty cells ("small, but numerically unstable
# results") are left out.

# %%
PLOG_RE = re.compile(r"\s*PLOG/\s*(\S+)\s+(\S+)\s+(\S+)\s+([^/\s]+)\s*/(.*)")
RANGE_RE = re.compile(r"fit btw\. (\d+) and (\d+) K with MAE of ([\d.]+)%, ([\d.]+)%")


def read_plogs(path):
    reactions = {}
    name = None
    for line in path.read_text().splitlines():
        if re.match(r"^[A-Za-z0-9]", line) and "=" in line:
            name = line.split()[0]
            reactions.setdefault(name, {"terms": {}, "fit": {}})
            continue
        m = PLOG_RE.match(line)
        if m and name:
            P, A, n, Ea = (float(v) for v in m.groups()[:4])
            reactions[name]["terms"].setdefault(P, []).append((A, n, Ea))
            r = RANGE_RE.search(m.group(5))
            if r:
                reactions[name]["fit"][P] = tuple(float(v) for v in r.groups())
    return {k: v for k, v in reactions.items() if v["terms"]}


def read_table(path):
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True).worksheets[0]
    rows = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
    tables, name, Ts = {}, None, None
    for r in rows:
        first = r[0].strip() if r else ""
        if "-->" in first:
            name, Ts = first, None
        elif first.startswith("P\\T"):
            Ts = [float(t) for t in r[1:] if t]
            tables[name] = {}
        elif Ts and first:
            try:
                P = float(first)
            except ValueError:  # 'O-O' and similar rows
                continue
            tables[name][P] = {T: float(v) for T, v in zip(Ts, r[1:]) if v not in ("", "***")}
        elif not first and Ts and tables.get(name):
            Ts = None
    return tables


import warnings

with warnings.catch_warnings():
    warnings.simplefilter("ignore")  # openpyxl: "Unknown extension is not supported"
    TABLES = read_table(TABLE)
PLOGS = read_plogs(CHEMKIN)
print(f"{len(PLOGS)} PLOG reactions in mmc3.txt; {len(TABLES)} tabulated reactions in mmc2.xlsx")


# %% [markdown]
# ## Plotting
#
# For each reaction: one color per pressure, darker at higher pressure. The solid line is the PLOG
# fit over the temperature range it was fitted to (from the `mmc3.txt` comment); the thin dotted
# line continues it over 300–2500 K. Where a PLOG sum is negative, log₁₀ k is undefined, so the
# line is replaced by a dashed line showing |k|, a bar in the pressure's color along the bottom of
# the plot marks the negative range, and the ranges are printed above the figure. + markers are the tabulated master-equation rates. The legend gives, for each
# pressure, the fitted temperature range and the paper's stated mean and maximum fit error.
#
# The lower panel shows the same tabulated rates (no fits) against log₁₀ P, one color per
# temperature, with the high-pressure limit (the table's `inf` row) at the right. Faint lines join
# neighbouring pressures to guide the eye. Zeros, blanks and `***` cells in the table are not
# plotted. At a fixed temperature a thermal rate coefficient should rise smoothly with pressure
# toward its high-pressure limit (see the discussion under the first reaction below).

# %%
PRESSURE_COLORS = ["#FBB647", "#F47230", "#07AF8B", "#0F7DCB", "#A82A40", "#6B3FA0", "#2B1A4A"]
T = np.linspace(300.0, 2500.0, 1500)


def k_sum(terms, T):
    return sum(A * T ** n * np.exp(-Ea / (R * T)) for A, n, Ea in terms)


def log10_positive(k):
    """log10 k, with NaN (a gap in the plot) wherever k <= 0."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(k > 0, np.log10(np.where(k > 0, k, 1.0)), np.nan)


def inverse(v):
    with np.errstate(divide="ignore"):  # matplotlib probes v = 0 when setting up the axis
        return 1000.0 / np.asarray(v, dtype=float)


def table_key(chemkin_name):
    """The mmc2.xlsx heading for a mmc3.txt reaction name."""
    lhs, rhs = chemkin_name.split("=")
    rhs = rhs.replace("CH2CHO+CH3", "CH2CO+CH3")  # mmc3.txt typo; the table and mass balance say CH2CO
    return " + ".join(lhs.split("+")) + " --> " + " + ".join(rhs.split("+"))


T_CMAP = mpl.colormaps["plasma"].resampled(256)
T_NORM = mpl.colors.Normalize(vmin=300.0, vmax=2500.0)
X_INF = 3.0  # where the high-pressure limit is drawn on the log10 P axis


def plot_pressure_dependence(ax, table, to_mol, units):
    """log10 k against log10 P at each tabulated temperature, with the high-pressure limit at X_INF."""
    finite = sorted(P for P in table if np.isfinite(P))
    temperatures = sorted({t for P in table for t in table[P]})
    for t in temperatures:
        color = T_CMAP(T_NORM(t))
        pts = [(np.log10(P), table[P][t] * to_mol) for P in finite if table[P].get(t, 0) > 0]
        if pts:
            xs, ks = zip(*pts)
            ax.plot(xs, np.log10(ks), color=color, linewidth=0.8, alpha=0.35)
            ax.plot(xs, np.log10(ks), "+", color=color, markersize=8, markeredgewidth=1.4)
        k_inf = table.get(float("inf"), {}).get(t, 0)
        if k_inf > 0:
            ax.plot(X_INF, np.log10(k_inf * to_mol), "+", color=color, markersize=8, markeredgewidth=1.4)
    ax.axvline(0.5 * (np.log10(finite[-1]) + X_INF), color="#999999", linewidth=0.8, linestyle="--")
    ax.set_xticks([np.log10(P) for P in finite] + [X_INF])
    # 0.1 and 0.133 bar are close together: put the 0.133 label on a second line
    ax.set_xticklabels([("\n" if P == 0.133 else "") + f"{P:g}" for P in finite] + ["∞"])
    ax.set_xlabel("P  (bar, log scale; ∞ = high-pressure limit)")
    ax.set_ylabel(f"log$_{{10}}$ k   (k in {units})")
    ax.set_title("Tabulated rates against pressure, one color per temperature", fontsize=11)
    ax.grid(True, color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines["right"].set_visible(False)
    cbar = ax.figure.colorbar(mpl.cm.ScalarMappable(norm=T_NORM, cmap=T_CMAP), ax=ax, pad=0.02)
    cbar.set_label("T  (K)")


def plot_reaction(name, title, filename, plog=None):
    """Plot a reaction's PLOG fits against the table. `plog` (same layout as PLOGS[name]) replaces
    the supplement's fits, e.g. with a refit."""
    plog = plog or PLOGS[name]
    table = TABLES[table_key(name)]
    bimolecular = "+" in name.split("=")[0]
    to_mol = NA if bimolecular else 1.0  # table is per molecule
    units = "cm$^3$ mol$^{-1}$ s$^{-1}$" if bimolecular else "s$^{-1}$"
    x = 1000.0 / T

    fig, (ax, axp) = plt.subplots(2, 1, figsize=(10, 10.5), height_ratios=[1, 0.85])
    handles = []
    negative_ranges = []
    for P_atm, color in zip(sorted(plog["terms"]), PRESSURE_COLORS):
        k = k_sum(plog["terms"][P_atm], T)
        Tmin, Tmax, mae, maxe = plog["fit"].get(P_atm, (300.0, 2500.0, np.nan, np.nan))
        inside = (T >= Tmin) & (T <= Tmax)
        ax.plot(x, log10_positive(np.where(inside, k, np.nan)), color=color, linewidth=2)
        ax.plot(x, log10_positive(np.where(inside, np.nan, k)), color=color, linewidth=1, linestyle=":")
        negative = k <= 0
        if negative.any():
            # |k| as a dashed line, and a bar along the bottom edge spanning the negative range
            ax.plot(x, log10_positive(np.where(negative, -k, np.nan)), color=color, linewidth=1.5,
                    linestyle=(0, (4, 2)))
            row = len(negative_ranges)
            ax.fill_between(x, 0.01 + 0.025 * row, 0.03 + 0.025 * row, where=negative, color=color,
                            transform=ax.get_xaxis_transform(), linewidth=0)
            runs = np.flatnonzero(np.diff(np.concatenate([[0], negative.astype(int), [0]])))
            negative_ranges.extend(f"{P_atm:.3g} atm: {T[a]:.0f}–{T[b - 1]:.0f} K"
                                   for a, b in zip(runs[::2], runs[1::2]))
        P_bar = min(table, key=lambda p: abs(np.log(p / (P_atm / ATM_PER_BAR))))
        Ts = np.array(sorted(table[P_bar]))
        ks = np.array([table[P_bar][t] for t in Ts]) * to_mol
        Ts, ks = Ts[ks > 0], ks[ks > 0]
        ax.plot(1000.0 / Ts, np.log10(ks), "+", color=color, markersize=9, markeredgewidth=1.6)
        repeated = len(plog["terms"][P_atm]) == 2 and plog["terms"][P_atm][0] == plog["terms"][P_atm][1]
        handles.append(Line2D([], [], color=color, linewidth=2, marker="+", markersize=9,
                              label=f"{P_bar:g} bar: {Tmin:.0f}–{Tmax:.0f} K"
                                    + ("" if np.isnan(mae) else f", {mae:g}% / {maxe:g}%")
                                    + (" ¹" if repeated else "")))

    ax.set_xlabel("1000 / T  (1/K)")
    ax.set_ylabel(f"log$_{{10}}$ k   (k in {units})")
    ax.set_title(title, fontsize=12)
    top = ax.secondary_xaxis("top", functions=(inverse, inverse))
    top.set_xticks([2500, 1500, 1000, 700, 500, 400, 300])
    top.set_xlabel("T  (K)")
    ax.grid(True, color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines["right"].set_visible(False)

    leg1 = ax.legend(handles=handles, title="Pressure: fit range, error mean / max", frameon=False,
                     fontsize=8, title_fontsize=9, loc="upper left", bbox_to_anchor=(1.02, 1.0),
                     alignment="left")
    ax.add_artist(leg1)
    style = [Line2D([], [], color="#555555", linewidth=2, label="Fit, within its fitted range"),
             Line2D([], [], color="#555555", linewidth=1, linestyle=":", label="Fit, extrapolated"),
             Line2D([], [], color="#555555", linestyle="none", marker="+", markersize=9,
                    label="Tabulated (mmc2.xlsx)")]
    if negative_ranges:
        style.append(Line2D([], [], color="#555555", linewidth=1.5, linestyle=(0, (4, 2)),
                            label="|k| where the fit is negative\n(bars along the bottom mark where)"))
        print("PLOG sum is negative at", "; ".join(negative_ranges))
    if any(h.get_label().endswith("¹") for h in handles):
        style.append(Line2D([], [], linestyle="none", label="¹ the same expression written twice"))
    ax.legend(handles=style, frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1.02, 0.42))
    plot_pressure_dependence(axp, table, to_mol, units)
    fig.tight_layout()
    fig.savefig(HERE / filename, dpi=200, bbox_inches="tight", bbox_extra_artists=[leg1])
    plt.show()


# %% [markdown]
# ## CH3C(OH)CH ⇌ CH3C(O)CH2
#
# ThInK line 6813. The fits use extreme parameters (A from 10¹¹⁴ to 10⁻¹⁶¹, Ea down to
# −155 kcal/mol) and the paper reports a maximum error of 18,942% at 100 Torr.

# %%
plot_reaction("CH3C(OH)CH=CH3C(O)CH2", "CH$_3$C(OH)CH ⇌ CH$_3$C(O)CH$_2$  (Zádor & Miller 2015)",
              "ZM2015_CH3COHCH_CH3COCH2.png")

# %% [markdown]
# ### How should k depend on pressure here?
#
# For a thermal unimolecular reaction out of a single well, k at fixed T rises smoothly and
# monotonically with pressure, from the low-pressure limit (k ∝ P) to the high-pressure limit k∞:
# on log–log axes the slope runs from 1 down to 0.
#
# This isomerization is different. Crossing its barrier gives *hot* acetonyl, CH3C(O)CH2, which
# must be stabilized by collisions before it falls apart to CH2CO + CH3. In the master-equation
# results, hot acetonyl that falls apart is counted as CH3C(OH)CH → CH2CO + CH3 (well-skipping),
# and only stabilized acetonyl as CH3C(OH)CH → CH3C(O)CH2. Both the activation of CH3C(OH)CH and
# the stabilization of the hot acetonyl need collisions, so at low pressure the isomerization can
# fall off as steeply as P² (slope up to 2). Meanwhile the CH2CO + CH3 channel *falls* with pressure
# at low T, as its own lower panel shows.
#
# Their sum is the total rate of crossing the isomerization barrier (plus any direct route to
# CH2CO + CH3). It should behave like an ordinary falloff curve: rising with pressure toward the
# isomerization's k∞. The table below checks this: (k_isomerization + k_CH2CO+CH3) / k∞.
# A blank means one of the two is missing from the spreadsheet.

# %%
iso = TABLES["CH3C(OH)CH --> CH3C(O)CH2"]
skip = TABLES["CH3C(OH)CH --> CH2CO + CH3"]
k_inf = iso[float("inf")]
pressures = sorted(P for P in iso if np.isfinite(P))
print("    T   " + "".join(f"{P:>8g}" for P in pressures) + "   bar")
for t in [500.0, 600.0, 700.0, 800.0, 900.0, 1000.0, 1100.0, 1200.0]:
    cells = []
    for P in pressures:
        if t in iso[P] and t in skip[P] and k_inf.get(t, 0) > 0:
            cells.append(f"{(iso[P][t] + skip[P][t]) / k_inf[t]:8.3f}")
        else:
            cells.append(" " * 8)
    print(f"{t:6.0f}  " + "".join(cells))

# %% [markdown]
# The sum behaves well: it rises steadily toward k∞ at every temperature except 700 K, where it
# overshoots k∞ at 10 bar (1.09) and drops back at 100 bar (0.94), so at least one 700 K entry is
# off. Otherwise the master-equation results look consistent, and the problems lie with particular
# isomerization entries and with the fits:
#
# * **300 and 400 K: zeros.** k∞ is also 0 there, yet CH2CO + CH3 (which goes over the same barrier)
#   is 10⁻⁸–10⁻⁴ s⁻¹. The zeros mean "too small to resolve", not zero. No fit should be trusted below
#   500 K.
# * **Low pressure, 500–800 K.** At 500 K the 0.001 bar value (0.013 s⁻¹) is above the 0.1 bar value
#   (0.0071) and the 0.01 bar value is 0. At 600–800 K the 0.001 and 0.01 bar values are all about
#   0.2 s⁻¹, regardless of T and P, although at a slope of 1–2 they should differ by 10–100× per
#   decade of pressure. These look like numerical noise from the small-eigenvalue extraction near
#   where the wells merge (the `***` region), which the spreadsheet warns about.
# * Elsewhere, the isomerization rises smoothly with pressure, with log–log slopes of about 2 near
#   0.1 bar, falling to about 1 near 1–10 bar and toward 0 near 100 bar, as expected.

# %% [markdown]
# ## CH3C(OH)CH ⇌ CH2CO + CH3
#
# ThInK line 3872 (`mmc3.txt` writes the products as CH2CHO + CH3, which does not balance). At
# 0.1 bar one term has a negative A and the sum goes negative near 310–370 K; at 100 Torr the same
# expression is written twice.

# %%
plot_reaction("CH3C(OH)CH=CH2CHO+CH3", "CH$_3$C(OH)CH ⇌ CH$_2$CO + CH$_3$  (Zádor & Miller 2015)",
              "ZM2015_CH3COHCH_CH2CO_CH3.png")

# %% [markdown]
# ## CH3CHCHO ⇌ CH2CH2CHO
#
# ThInK line 4989. At 1 atm the same expression is written twice.

# %%
plot_reaction("CH3CHCHO=CH2CH2CHO", "CH$_3$CHCHO ⇌ CH$_2$CH$_2$CHO  (Zádor & Miller 2015)",
              "ZM2015_CH3CHCHO_CH2CH2CHO.png")

# %% [markdown]
# ## CH3CHCHO ⇌ CH2CHCHOH
#
# ThInK line 5005.

# %%
plot_reaction("CH3CHCHO=CH2CHCHOH", "CH$_3$CHCHO ⇌ CH$_2$CHCHOH  (Zádor & Miller 2015)",
              "ZM2015_CH3CHCHO_CH2CHCHOH.png")

# %% [markdown]
# # Refitting CH3C(OH)CH ⇌ CH3C(O)CH2
#
# Goal: PLOG expressions that follow the trustworthy tabulated rates, and that stay positive,
# smooth, monotonic in pressure, below the high-pressure limit, and free of extreme coefficients
# when extrapolated anywhere in 300–2500 K, even where they will rarely matter.
#
# Steps:
#
# 1. Fit a smooth, physically shaped surface k(T, P) to the trustworthy table values, and use it to
#    fill the missing and suspect (T, P) points.
# 2. Give every (T, P) point an uncertainty: small for trustworthy table values, larger for filled
#    ones, larger again for extrapolated ones, and larger where the rate matters little (it is a
#    small share of CH3C(OH)CH's loss, or slow).
# 3. Fit one modified Arrhenius expression at each pressure, weighted by those uncertainties, with all
#    pressures fitted together so that k never falls with pressure.
#
# ## Step 1: a smooth surface
#
# The surface describes both channels that cross the isomerization barrier, following the
# well-skipping picture above:
#
# * k_total(T, P) = k∞(T) · F₁ is the rate of crossing the barrier, where F₁ is a Troe falloff
#   factor in x₁ = P / P₁(T);
# * S(T, P) is the fraction of the hot acetonyl that is stabilized, also a Troe-shaped function of
#   x₂ = P / P₂(T);
# * k_isomerization = k_total · S and k_CH2CO+CH3 = k_total · (1 − S).
#
# log₁₀ P₁ and log₁₀ P₂ are each a + b·(1000/T) + c·log₁₀(T/1000), and each Troe F_cent is a
# logistic function of T. k∞ is a modified Arrhenius fitted to the table's `inf` row (500–2500 K)
# plus a second Arrhenius term fitted together with everything else. The second term lets k∞ curve
# upward below 500 K (tunnelling, presumably): the table's CH2CO + CH3 rates at 300–400 K, which go
# over the same barrier, need it, being up to 40× faster at 300 K than the first term alone.
#
# Data used, all in log₁₀ k with an uncertainty of 0.05: the CH2CO + CH3 rates at all (T, P); the
# isomerization rates at T ≥ 500 K and P ≥ 0.1 bar (omitting the zeros and the noisy low-pressure
# values discussed above); and k∞ (uncertainty 0.02). A robust (soft-L1) loss keeps a few outliers
# from distorting the fit. The fit is nonlinear, so it is started from several random points.

# %%
from scipy.optimize import least_squares

ISO = TABLES["CH3C(OH)CH --> CH3C(O)CH2"]
SKIP = TABLES["CH3C(OH)CH --> CH2CO + CH3"]
BACK = TABLES["CH3C(OH)CH --> CH3CCH + OH"]
K_INF = {t: k for t, k in ISO[float("inf")].items() if k > 0}
P_BAR = sorted(P for P in ISO if np.isfinite(P))
LN10 = np.log(10)

# k_inf, first term: modified Arrhenius fitted to the inf row
T_inf = np.array(sorted(K_INF))
X_inf = np.column_stack([np.ones_like(T_inf), np.log(T_inf), -1 / T_inf])
C_INF, *_ = np.linalg.lstsq(X_inf, np.log([K_INF[t] for t in T_inf]), rcond=None)


def log10_sigmoid(z):
    """log10 of 1/(1 + 10^-z), computed stably."""
    return -np.logaddexp(0, -z * LN10) / LN10


def troe_log10_F(log10x, log10Fc):
    c = -0.4 - 0.67 * log10Fc
    N = 0.75 - 1.27 * log10Fc
    f = (log10x + c) / (N - 0.14 * (log10x + c))
    return log10Fc / (1 + f ** 2)


def surface_log10_kinf(p, T):
    ln1 = C_INF[0] + C_INF[1] * np.log(T) - C_INF[2] / T + p[13]
    ln2 = p[10] + p[11] * np.log(T / 1000) - p[12] * 1000 / T
    return np.logaddexp(ln1, ln2) / LN10


def surface(p, T, P):
    """log10 k_isomerization and log10 k_CH2CO+CH3 (s^-1) at T (K) and P (bar)."""
    lx1 = np.log10(P) - (p[0] + p[1] * 1000 / T + p[2] * np.log10(T / 1000))
    lx2 = np.log10(P) - (p[3] + p[4] * 1000 / T + p[5] * np.log10(T / 1000))
    lFc1 = log10_sigmoid(p[6] + p[7] * T / 1000)
    lFc2 = log10_sigmoid(p[8] + p[9] * T / 1000)
    log_total = surface_log10_kinf(p, T) + log10_sigmoid(lx1) + troe_log10_F(lx1, lFc1)
    log_S = log10_sigmoid(lx2) + troe_log10_F(lx2, lFc2)
    return log_total + log_S, log_total + np.log10(np.clip(1 - 10 ** log_S, 1e-300, None))


points = [(0, t, P, np.log10(k)) for P in P_BAR for t, k in ISO[P].items() if k > 0 and t >= 500 and P >= 0.1]
points += [(1, t, P, np.log10(k)) for P in P_BAR for t, k in SKIP[P].items() if k > 0]
channel, T_pts, P_pts, y_pts = np.array(points).T
y_inf = np.log10([K_INF[t] for t in T_inf])


def surface_residuals(p):
    log_iso, log_skip = surface(p, T_pts, P_pts)
    model = np.where(channel == 0, log_iso, log_skip)
    return np.concatenate([(model - y_pts) / 0.05, (surface_log10_kinf(p, T_inf) - y_inf) / 0.02])


p_start = np.array([2.4, -3.4, 0.2, 1.0, 0.6, 5.6, 0.0, -0.6, -10.0, 39.0, -20.0, 0.0, 5.0, 0.0])
rng = np.random.default_rng(0)
best = None
for attempt in range(12):
    start = p_start if attempt == 0 else p_start + rng.normal(0, [1, 1, 1, 1, 1, 1, .5, .5, 2, 5, 5, 2, 2, .2])
    with np.errstate(all="ignore"):
        r = least_squares(surface_residuals, start, loss="soft_l1", f_scale=2.0, max_nfev=3000)
    if best is None or r.cost < best.cost:
        best = r
P_SURF = best.x

log_iso, log_skip = surface(P_SURF, T_pts, P_pts)
err = np.where(channel == 0, log_iso, log_skip) - y_pts
print(f"Surface fit: rms error {np.sqrt(np.mean(err ** 2)):.2f} decades over {len(err)} points; largest:")
for i in np.argsort(-np.abs(err))[:6]:
    print(f"  {'isomerization ' if channel[i] == 0 else 'CH2CO + CH3   '} {T_pts[i]:5.0f} K {P_pts[i]:6g} bar:"
          f"  surface / table = {10 ** err[i]:.2g}")
print("log10 k_inf at 300, 400, 500 K:", np.round(surface_log10_kinf(P_SURF, np.array([300.0, 400, 500])), 2),
      "  (first term alone:", np.round((C_INF[0] + C_INF[1] * np.log([300, 400, 500])
                                        - C_INF[2] / np.array([300, 400, 500])) / LN10, 2), ")")

# %% [markdown]
# The two worst points are the 700 K isomerization values at 0.1 and 1 bar, which the sum check above
# had already flagged. Elsewhere the surface is within about a factor of 2 of the table; its
# largest misses are isomerization values at 0.1–0.133 bar and 900–1100 K, where (see step 2) the
# isomerization is under 1% of CH3C(OH)CH's loss.
#
# The figure compares the surface (lines) with the table (+) for both channels.

# %%
T_line = np.linspace(300.0, 2500.0, 400)
fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
for ax, ch, label, table in [(axes[0], 0, "CH$_3$C(OH)CH → CH$_3$C(O)CH$_2$", ISO),
                             (axes[1], 1, "CH$_3$C(OH)CH → CH$_2$CO + CH$_3$", SKIP)]:
    for P, color in zip(P_BAR, PRESSURE_COLORS):
        ax.plot(1000 / T_line, surface(P_SURF, T_line, np.full_like(T_line, P))[ch], color=color,
                linewidth=1.5, label=f"{P:g} bar")
        Ts = np.array([t for t, k in table[P].items() if k > 0])
        ax.plot(1000 / Ts, np.log10([table[P][t] for t in Ts]), "+", color=color, markersize=8,
                markeredgewidth=1.4)
    if ch == 0:
        ax.plot(1000 / T_line, surface_log10_kinf(P_SURF, T_line), color="#999999", linestyle="--",
                linewidth=1.2, label="k∞ (surface)")
        ax.plot(1000 / T_inf, y_inf, "x", color="#999999", markersize=6, label="k∞ (table)")
    ax.set_title(label, fontsize=11)
    ax.set_xlabel("1000 / T  (1/K)")
    ax.grid(True, color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    top = ax.secondary_xaxis("top", functions=(inverse, inverse))
    top.set_xticks([2500, 1500, 1000, 700, 500, 400, 300])
axes[0].set_ylabel("log$_{10}$ k   (k in s$^{-1}$)")
axes[0].set_ylim(-13, 11)
axes[0].legend(frameon=False, fontsize=8, loc="lower left")
fig.suptitle("Smooth surface (lines) vs tabulated rates (+)", fontsize=12)
fig.tight_layout()
fig.savefig(HERE / "ZM2015_CH3COHCH_surface.png", dpi=200, bbox_inches="tight")
plt.show()

# %% [markdown]
# ## Step 2: target values and their uncertainties
#
# On a grid of the table's temperatures (300–2500 K, every 100 K) at each tabulated pressure, the
# target log₁₀ k and its uncertainty σ (in decades) are:
#
# | point | value | σ₀ |
# |---|---|---|
# | trustworthy table value: T ≥ 500 K, P ≥ 0.1 bar, within 0.5 decades of the surface | table | 0.05 |
# | gap or suspect table value inside the tabulated range | surface | 0.3 |
# | outside the tabulated range (below 500 K, or the high-T `***` region) | surface | 0.5 |
#
# and σ = √(σ₀² + σ_share² + σ_slow²), with two terms that relax the fit where the rate matters
# little:
#
# * σ_share = 0.3 · max(0, log₁₀(0.1 / f)), where f is the isomerization's share of CH3C(OH)CH's
#   total loss (isomerization + CH2CO + CH3 + CH3CCH + OH; table values, or the surface where the
#   table has none). Above 10% it adds nothing; at 1% it adds 0.3; at 0.1%, 0.6.
# * σ_slow = 0.15 · max(0, −log₁₀ k), with k in s⁻¹: it adds 0.15 for each decade below 1 s⁻¹.

# %%
T_GRID = np.arange(300.0, 2501.0, 100.0)
TARGETS = {}
for P in P_BAR:
    s_iso, s_skip = surface(P_SURF, T_GRID, np.full_like(T_GRID, P))
    value, sigma, source = [], [], []
    for t, si, ss in zip(T_GRID, s_iso, s_skip):
        k = ISO[P].get(t)
        if k is not None and k > 0 and t >= 500 and P >= 0.1 and abs(np.log10(k) - si) < 0.5:
            v, s0, tag = np.log10(k), 0.05, "table"
        else:
            inside = t >= 500 and any(ISO[q].get(t, 0) > 0 for q in P_BAR)
            v, s0, tag = si, (0.3 if inside else 0.5), ("filled" if inside else "extrapolated")
        k_skip = SKIP[P].get(t, 10 ** ss)
        share = 10 ** v / (10 ** v + k_skip + BACK[P].get(t, 0.0))
        s_share = 0.3 * max(0.0, np.log10(0.1 / share))
        s_slow = 0.15 * max(0.0, -v)
        value.append(v)
        sigma.append(np.sqrt(s0 ** 2 + s_share ** 2 + s_slow ** 2))
        source.append(tag)
    TARGETS[P] = (np.array(value), np.array(sigma), source)

print("σ (decades) by temperature and pressure; * = trustworthy table value, others from the surface")
print("    T  " + "".join(f"{P:>8g}" for P in P_BAR) + "  bar")
for i, t in enumerate(T_GRID):
    print(f"{t:6.0f} " + "".join(f"{TARGETS[P][1][i]:7.2f}{'*' if TARGETS[P][2][i] == 'table' else ' '}"
                                for P in P_BAR))

# %% [markdown]
# ## Step 3: one modified Arrhenius per pressure, fitted together
#
# Each pressure gets a single k = A Tⁿ exp(−Ea/RT): a single positive term cannot go negative and
# extrapolates smoothly, and one term per pressure is enough here. The fit minimizes the weighted
# squared error in log₁₀ k at every pressure, plus a penalty wherever k at one pressure falls below k
# at the next lower pressure anywhere on a fine grid over 300–2500 K. Without the penalty, the
# high-pressure fits fall below the 1 bar fit under about 430 K (by up to 1.8 decades), because one
# modified Arrhenius cannot follow the tunnelling curvature there. The starting values come from
# separate (unpenalized) weighted linear fits at each pressure.
#
# The fitted parameters are then rounded as they would be written in Chemkin (A to 3 significant
# figures, n to 3 decimals, Ea to 1 cal/mol), and everything below uses the rounded values.

# %%
T_MONO = np.linspace(300.0, 2500.0, 120)


def log10_arrhenius(c, T):
    lnA, n, Ea = c
    return (lnA + n * np.log(T) - Ea / (R * T)) / LN10


initial = []
for P in P_BAR:
    y, s, _ = TARGETS[P]
    X = np.column_stack([np.ones_like(T_GRID), np.log(T_GRID), -1 / (R * T_GRID)])
    w = 1 / (s * LN10)
    c, *_ = np.linalg.lstsq(X * w[:, None], y * LN10 * w, rcond=None)
    initial.append(c)


def fit_residuals(x, w_monotonic=30.0):
    C = x.reshape(len(P_BAR), 3)
    r = [(log10_arrhenius(c, T_GRID) - TARGETS[P][0]) / TARGETS[P][1] for c, P in zip(C, P_BAR)]
    r += [w_monotonic * np.minimum(0.0, log10_arrhenius(b, T_MONO) - log10_arrhenius(a, T_MONO))
          for a, b in zip(C[:-1], C[1:])]
    return np.concatenate(r)


solution = least_squares(fit_residuals, np.ravel(initial), x_scale=np.tile([1.0, 0.5, 1000.0], len(P_BAR)))
REFIT = {}
for P, (lnA, n, Ea) in zip(P_BAR, solution.x.reshape(len(P_BAR), 3)):
    REFIT[P] = (float(f"{np.exp(lnA):.3g}"), round(n, 3), round(Ea))

T_dense = np.linspace(300.0, 2500.0, 2000)
L = {P: log10_arrhenius((np.log(A), n, Ea), T_dense) for P, (A, n, Ea) in REFIT.items()}
print("  P (bar)        A         n        Ea    worst error at table points   error at 300 K")
for P, (A, n, Ea) in REFIT.items():
    y, s, src = TARGETS[P]
    e = log10_arrhenius((np.log(A), n, Ea), T_GRID) - y
    tab = np.array([x == "table" for x in src])
    worst = f"{10 ** e[tab][np.argmax(np.abs(e[tab]))]:.2f}x" if tab.any() else "(none)"
    print(f"{P:9g}  {A:10.3e} {n:8.3f} {Ea:8d}    {worst:>12}                 {10 ** e[0]:.2g}x")
steps = [np.min(L[b] - L[a]) for a, b in zip(P_BAR[:-1], P_BAR[1:])]
print(f"Smallest log10 k(P_next) / k(P) over 300-2500 K: {min(steps):+.3f}")
print(f"Largest log10 k / k_inf over 300-2500 K: "
      f"{max(np.max(L[P] - surface_log10_kinf(P_SURF, T_dense)) for P in P_BAR):+.2f}")

# %% [markdown]
# The fits follow the trustworthy table values to within the errors printed above, and they are
# positive, below k∞ and monotonic in pressure (to within rounding) everywhere in 300–2500 K. At
# 300 K they are 1–2 decades below the surface at 0.01–100 bar, where k is at most about 10⁻⁸ s⁻¹:
# the error is on the slow side, and slow enough not to matter.
#
# ## The refit compared with the table
#
# Same layout as the figures above, with the refit (single modified Arrhenius per pressure, fitted
# over 300–2500 K) in place of the supplement's fits.

# %%
ATM = {P: P * ATM_PER_BAR for P in P_BAR}
refit_plog = {"terms": {ATM[P]: [REFIT[P]] for P in P_BAR},
              "fit": {ATM[P]: (300.0, 2500.0, np.nan, np.nan) for P in P_BAR}}
plot_reaction("CH3C(OH)CH=CH3C(O)CH2", "CH$_3$C(OH)CH ⇌ CH$_3$C(O)CH$_2$: refit", "ZM2015_CH3COHCH_CH3COCH2_refit.png",
              plog=refit_plog)

# %% [markdown]
# ## Proposed Chemkin entry
#
# Pressures as in ThInK (atm, 3 significant figures), except 100 Torr, which ThInK writes as
# 1.37E-01 and the supplement as 1.313E-01. The reaction line repeats the 1 atm (0.987 atm)
# expression, ThInK's convention for its single 1 atm expression.

# %%
lines = [f"CH3C(OH)CH=CH3C(O)CH2   {REFIT[1.0][0]:10.2E} {REFIT[1.0][1]:8.3f} {REFIT[1.0][2]:7d}"]
for P in P_BAR:
    A, n, Ea = REFIT[P]
    lines.append(f"  PLOG/ {ATM[P]:9.2E} {A:12.2E} {n:9.3f} {Ea:9d}/")
lines.append("! J Zador, JA Miller, PCI 35:181 (2015); refit to the paper's tabulated rates (mmc2.xlsx)")
lines.append("! with one modified Arrhenius per pressure, valid 300-2500 K (see plot_ZadorMiller2015_rates.ipynb).")
print("\n".join(lines))
