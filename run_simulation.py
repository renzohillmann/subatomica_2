"""Compare a seeded Monte Carlo with Figures 3 and 1 of Fukuda et al. (1998)."""

import argparse
import csv
from pathlib import Path

import numpy as np

from neutrino_model import (
    DEFAULT_DELTA_M2_EV2,
    DEFAULT_MIXING,
    DEFAULT_SPECTRAL_INDEX,
    MULTI_GEV_MOMENTUM_CUT,
    Events,
    asymmetry,
    simulate,
    statistical_error,
    up_down,
)
from plots import plot_momentum, plot_zenith


DATA_DIR = Path(__file__).resolve().parent / "data"
TABLE_I_NO_OSCILLATION_TOTAL = 295.7 + 371.6  # Multi-GeV FC mu-like and PC.


def zenith_comparison(events: Events, observed: np.ndarray) -> dict:
    """Select one multi-GeV proxy sample and apply a common event scale."""
    edges = np.r_[observed["cos_low"], observed["cos_high"][-1]]
    multi_gev = events.muon_momentum_gev_c >= MULTI_GEV_MOMENTUM_CUT
    event_count = np.count_nonzero(multi_gev)
    if event_count == 0:
        raise ValueError("No events passed the multi-GeV momentum cut. Increase --events.")

    cos_neutrino = events.neutrino_cos_zenith[multi_gev]
    cos_muon = events.muon_cos_zenith[multi_gev]
    survival = events.survival[multi_gev]
    scale = TABLE_I_NO_OSCILLATION_TOTAL / event_count
    return {
        "cos_low": observed["cos_low"],
        "cos_high": observed["cos_high"],
        "observed_mu_like": observed["fc_mu_like"] + observed["partially_contained"],
        "observed_e_like": observed["fc_e_like_below_2_5"] + observed["fc_e_like_above_2_5"],
        "no_oscillations": scale * np.histogram(cos_neutrino, bins=edges)[0],
        "oscillations_neutrino_direction": scale * np.histogram(
            cos_neutrino, bins=edges, weights=survival
        )[0],
        "oscillations_muon_direction": scale * np.histogram(
            cos_muon, bins=edges, weights=survival
        )[0],
    }


def momentum_comparison(events: Events, observed: np.ndarray) -> dict:
    """Apply both zenith definitions to the same weighted events in each p bin."""
    rows = []
    momentum = events.muon_momentum_gev_c
    for low, high in zip(observed["p_low_gev_c"], observed["p_high_gev_c"], strict=True):
        # Mirror pairs share momentum and therefore enter the same bin.
        selected = (low <= momentum) & (momentum < high)
        count = np.count_nonzero(selected)
        neutrino_direction = events.neutrino_cos_zenith[selected]
        muon_direction = events.muon_cos_zenith[selected]
        weights = events.survival[selected]
        rows.append((
            count,
            np.mean(events.neutrino_energy_gev[selected]) if count else np.nan,
            np.mean(events.deflection_deg[selected]) if count else np.nan,
            asymmetry(*up_down(muon_direction)),
            asymmetry(*up_down(neutrino_direction, weights)),
            asymmetry(*up_down(muon_direction, weights)),
        ))

    counts, energy, angle, no_osc, true_zenith, muon_zenith = np.asarray(rows).T
    return {
        "p_low_gev_c": observed["p_low_gev_c"],
        "p_high_gev_c": observed["p_high_gev_c"],
        "p_marker_gev_c": observed["p_marker_gev_c"],
        "observed_asymmetry": observed["asymmetry"],
        "observed_stat_error": observed["stat_error"],
        "simulated_events": counts.astype(int),
        "mean_parent_energy_gev": energy,
        "mean_deflection_deg": angle,
        "no_oscillations": no_osc,
        "oscillations_neutrino_direction": true_zenith,
        "oscillations_muon_direction": muon_zenith,
    }


def write_csv(path: Path, columns: dict) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        writer.writerows(zip(*columns.values(), strict=True))


def print_results(zenith: dict, momentum: dict) -> None:
    print("\nFigure 3 comparison | multi-GeV")
    for key, label in (
        ("observed_mu_like", "Super-K mu-like"),
        ("observed_e_like", "Super-K e-like"),
        ("no_oscillations", "Oscillations off"),
        ("oscillations_neutrino_direction", "Oscillations on, neutrino direction"),
        ("oscillations_muon_direction", "Oscillations on, muon direction"),
    ):
        counts = zenith[key]
        up, down = counts[:2].sum(), counts[-2:].sum()
        value = asymmetry(up, down)
        error = f" +/- {statistical_error(up, down):.3f} stat." if key.startswith("observed") else ""
        print(f"  {label:37} U={up:7.2f}  D={down:7.2f}  A={value:+.3f}{error}")
    print("  Paper benchmark: A = -0.296 +/- 0.048 stat. +/- 0.010 syst.")

    print("\nFigure 1 comparison | asymmetry by p_mu (GeV/c)")
    print("    low   high   <angle>   A(true)   A(muon)   A(Super-K)")
    for low, high, angle, true, muon, data in zip(
        momentum["p_low_gev_c"],
        momentum["p_high_gev_c"],
        momentum["mean_deflection_deg"],
        momentum["oscillations_neutrino_direction"],
        momentum["oscillations_muon_direction"],
        momentum["observed_asymmetry"],
        strict=True,
    ):
        print(f"  {low:5.2f}  {high:5.2f}   {angle:6.1f}    {true:+.3f}    {muon:+.3f}     {data:+.3f}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--events", type=int, default=400_000, help="even event count (default 400000)")
    parser.add_argument("--seed", type=int, default=2026, help="random seed (default 2026)")
    parser.add_argument("--delta-m2", type=float, default=DEFAULT_DELTA_M2_EV2,
                        help="mass splitting in eV^2 (default 0.0022)")
    parser.add_argument("--mixing", type=float, default=DEFAULT_MIXING,
                        help="sin^2(2 theta) (default 1)")
    parser.add_argument("--spectral-index", type=float, default=DEFAULT_SPECTRAL_INDEX,
                        help="gamma in E^(-gamma) (default 2)")
    parser.add_argument("--output-dir", type=Path, default=Path("results"),
                        help="output directory (default results)")
    args = parser.parse_args()

    figure3 = np.genfromtxt(DATA_DIR / "figure3_multi_gev.csv", delimiter=",", names=True,
                           dtype=None, encoding="utf-8")
    figure1 = np.genfromtxt(DATA_DIR / "figure1_fc_mu.csv", delimiter=",", names=True)
    try:
        events = simulate(args.events, args.seed, args.delta_m2, args.mixing, args.spectral_index)
        zenith = zenith_comparison(events, figure3)
    except ValueError as error:
        parser.error(str(error))
    momentum = momentum_comparison(events, figure1)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir / "zenith.csv", zenith)
    write_csv(args.output_dir / "momentum.csv", momentum)
    plot_zenith(args.output_dir / "zenith.png", zenith)
    plot_momentum(args.output_dir / "momentum.png", momentum)

    print(f"{args.events:,} simulated events | seed {args.seed} | delta m^2 = {args.delta_m2:g} eV^2")
    print(f"sin^2(2 theta) = {args.mixing:g} | event-spectrum index = {args.spectral_index:g}")
    print_results(zenith, momentum)
    print(f"\nPlots and CSV tables saved to {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
