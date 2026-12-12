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
# line continues it over 300–2500 K. Where a PLOG sum is not positive, log₁₀ k is undefined and the
# line has a gap. + markers are the tabulated master-equation rates. The legend gives, for each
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


def plot_reaction(name, title, filename):
    plog = PLOGS[name]
    table = TABLES[table_key(name)]
    bimolecular = "+" in name.split("=")[0]
    to_mol = NA if bimolecular else 1.0  # table is per molecule
    units = "cm$^3$ mol$^{-1}$ s$^{-1}$" if bimolecular else "s$^{-1}$"
    x = 1000.0 / T

    fig, (ax, axp) = plt.subplots(2, 1, figsize=(10, 10.5), height_ratios=[1, 0.85])
    handles = []
    for P_atm, color in zip(sorted(plog["terms"]), PRESSURE_COLORS):
        k = k_sum(plog["terms"][P_atm], T)
        Tmin, Tmax, mae, maxe = plog["fit"].get(P_atm, (300.0, 2500.0, np.nan, np.nan))
        inside = (T >= Tmin) & (T <= Tmax)
        ax.plot(x, log10_positive(np.where(inside, k, np.nan)), color=color, linewidth=2)
        ax.plot(x, log10_positive(np.where(inside, np.nan, k)), color=color, linewidth=1, linestyle=":")
        P_bar = min(table, key=lambda p: abs(np.log(p / (P_atm / ATM_PER_BAR))))
        Ts = np.array(sorted(table[P_bar]))
        ks = np.array([table[P_bar][t] for t in Ts]) * to_mol
        Ts, ks = Ts[ks > 0], ks[ks > 0]
        ax.plot(1000.0 / Ts, np.log10(ks), "+", color=color, markersize=9, markeredgewidth=1.6)
        repeated = len(plog["terms"][P_atm]) == 2 and plog["terms"][P_atm][0] == plog["terms"][P_atm][1]
        handles.append(Line2D([], [], color=color, linewidth=2, marker="+", markersize=9,
                              label=f"{P_bar:g} bar: {Tmin:.0f}–{Tmax:.0f} K, {mae:g}% / {maxe:g}%"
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
