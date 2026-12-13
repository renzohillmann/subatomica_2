"""Presentation figures for the zenith and momentum comparisons."""

from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from neutrino_model import HORIZON_CUT, asymmetry, statistical_error


INK = "#16283a"
MUTED = "#516477"
GRID = "#dce5ed"
HORIZON_FILL = "#eaf1f7"
NEUTRINO = "#355cb3"
MUON = "#007e71"


def style_axis(axis: plt.Axes) -> None:
    axis.set_axisbelow(True)
    axis.grid(axis="y", color=GRID, linewidth=0.85)
    axis.spines[["top", "right"]].set_visible(False)
    axis.spines[["left", "bottom"]].set_color(GRID)
    axis.tick_params(axis="both", colors=MUTED, labelsize=11, length=0, pad=7)
    axis.xaxis.label.set(color=INK, fontsize=12)
    axis.yaxis.label.set(color=INK, fontsize=12)


def plot_zenith(path: Path, data: dict) -> None:
    edges = np.r_[data["cos_low"], data["cos_high"][-1]]
    centers = (edges[:-1] + edges[1:]) / 2
    mu_like = data["observed_mu_like"]
    e_like = data["observed_e_like"]
    no_osc = data["no_oscillations"]
    oscillated = data["oscillations_neutrino_direction"]

    fig, (mu_axis, e_axis) = plt.subplots(1, 2, figsize=(11.5, 6.1), width_ratios=[1.55, 1])
    fig.subplots_adjust(left=0.09, bottom=0.19, right=0.97, top=0.76, wspace=0.22)
    fig.text(0.09, 0.925, "Fewer muon-like events come from below", fontsize=23, weight="bold", color=INK)
    fig.text(0.09, 0.867, "Multi-GeV atmospheric events · Super-Kamiokande, 535 days", fontsize=12.5, color=MUTED)

    for axis, counts in ((mu_axis, mu_like), (e_axis, e_like)):
        style_axis(axis)
        axis.axvspan(-HORIZON_CUT, HORIZON_CUT, color=HORIZON_FILL, zorder=0)
        axis.set(xlim=(-1, 1), xticks=edges)
        axis.set_xlabel(r"Upward   ←   $\cos\Theta$   →   Downward", labelpad=10)
        up, down = counts[:2].sum(), counts[-2:].sum()
        axis.text(0.04, 0.93, f"Measured A = {asymmetry(up, down):+.3f} ± {statistical_error(up, down):.3f}",
                  transform=axis.transAxes, fontsize=11, color=MUTED, va="top")

    mu_axis.set_title("Muon-like · fully + partially contained", loc="left", pad=12, color=INK, weight="bold", fontsize=13)
    mu_axis.set_ylabel("Events per bin", labelpad=10)
    mu_axis.set_ylim(0, 1.15 * max(no_osc.max(), (mu_like + np.sqrt(mu_like)).max()))
    mu_axis.stairs(no_osc, edges, baseline=None, color=MUTED, linewidth=1.9,
                   linestyle="--", zorder=2.2, label="Oscillations off")
    mu_axis.stairs(oscillated, edges, baseline=None, color=NEUTRINO, linewidth=2.5, label="Oscillations on · neutrino direction")
    mu_axis.errorbar(centers, mu_like, yerr=np.sqrt(mu_like), fmt="o", color=INK,
                     markersize=6, capsize=3, zorder=3, label="Super-K data")
    mu_axis.legend(loc="lower right", fontsize=10, frameon=False, labelcolor=INK)

    e_axis.set_title("Electron-like · fully contained", loc="left", pad=12, color=INK, weight="bold", fontsize=13)
    e_axis.set_ylim(0, 1.38 * (e_like + np.sqrt(e_like)).max())
    e_axis.errorbar(centers, e_like, yerr=np.sqrt(e_like), fmt="o", color=INK, markersize=6, capsize=3, zorder=3)
    fig.text(0.09, 0.065, "Fukuda et al. (1998), Fig. 3 and Table I. Model scaled to 667.3 events before oscillations.",
             fontsize=10, color=MUTED)
    fig.text(0.09, 0.034, "Bars show counting uncertainty. The shaded horizon bin is excluded from the up–down asymmetry A.",
             fontsize=10, color=MUTED)
    fig.savefig(path, dpi=180, facecolor="white")
    plt.close(fig)


def plot_momentum(path: Path, data: dict) -> None:
    low, high, center = (data[name] for name in ("p_low_gev_c", "p_high_gev_c", "p_marker_gev_c"))
    edges = np.r_[low, high[-1]]
    observed, error = data["observed_asymmetry"], data["observed_stat_error"]
    neutrino_osc = data["oscillations_neutrino_direction"]
    muon_osc = data["oscillations_muon_direction"]

    fig, axis = plt.subplots(figsize=(10.5, 6.1))
    fig.subplots_adjust(left=0.105, bottom=0.19, right=0.96, top=0.79)
    fig.text(0.105, 0.925, "How muon scattering changes the asymmetry", fontsize=23, weight="bold", color=INK)
    fig.text(0.105, 0.867, "One simulated event sample, binned by outgoing muon momentum", fontsize=12.5, color=MUTED)

    style_axis(axis)
    axis.set_xscale("log")
    axis.set_xticks([0.2, 0.4, 1, 2.5, 10], labels=["0.2", "0.4", "1", "2.5", "10"])
    axis.tick_params(axis="x", which="minor", length=0)
    lower = np.nanmin(np.r_[observed - error, neutrino_osc, muon_osc])
    upper = np.nanmax(np.r_[observed + error, neutrino_osc, muon_osc])
    axis.set(xlim=(0.19, 11), ylim=(min(-0.56, lower - 0.05), max(0.2, upper + 0.05)))
    axis.set_xlabel(r"Outgoing muon momentum $p_\mu$ (GeV/$c$)", labelpad=10)
    axis.set_ylabel(r"Up–down asymmetry $A = (U-D)/(U+D)$", labelpad=10)
    axis.stairs(data["no_oscillations"], edges, baseline=None, color=MUTED, linewidth=1.5,
                linestyle=":", label="Oscillations off")
    axis.stairs(neutrino_osc, edges, baseline=None, color=NEUTRINO, linewidth=2,
                linestyle="--", label="Oscillations on · neutrino direction")
    axis.stairs(muon_osc, edges, baseline=None, color=MUON, linewidth=2.5,
                label="Oscillations on · muon direction")
    axis.errorbar(center, observed, xerr=[center - low, high - center], yerr=error, fmt="o",
                  color=INK, markersize=6, linewidth=1.2, capsize=3, zorder=3,
                  label="Super-K data · fully contained")
    axis.legend(loc="upper right", ncols=2, fontsize=10, frameon=False, labelcolor=INK)

    fig.text(0.105, 0.065, "Data and bars digitized from Fukuda et al. (1998), Fig. 1.", fontsize=10, color=MUTED)
    fig.text(0.105, 0.034, "The scattering model uses published mean angles of 55° at 0.4 GeV/c and 20° at 1.5 GeV/c.",
             fontsize=10, color=MUTED)
    fig.savefig(path, dpi=180, facecolor="white")
    plt.close(fig)
