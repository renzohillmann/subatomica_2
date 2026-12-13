"""Two-flavor atmospheric oscillations and a model of the outgoing muon."""

from dataclasses import dataclass
from math import isfinite, log

import numpy as np
from numpy.typing import ArrayLike, NDArray


EARTH_RADIUS_KM = 6371.0
PRODUCTION_HEIGHT_KM = 15.0
DEFAULT_DELTA_M2_EV2 = 2.2e-3
DEFAULT_MIXING = 1.0
DEFAULT_SPECTRAL_INDEX = 2.0
ENERGY_MIN_GEV, ENERGY_MAX_GEV = 0.25, 100.0
MUON_MASS_GEV = 0.105658
MULTI_GEV_MOMENTUM_CUT = 1.4  # GeV/c, proxy for the paper's visible-energy cut
HORIZON_CUT = 0.2


@dataclass(frozen=True)
class Events:
    neutrino_energy_gev: NDArray[np.float64]
    neutrino_cos_zenith: NDArray[np.float64]
    muon_momentum_gev_c: NDArray[np.float64]
    muon_cos_zenith: NDArray[np.float64]
    deflection_deg: NDArray[np.float64]
    survival: NDArray[np.float64]


def baseline_km(cos_zenith: ArrayLike) -> NDArray[np.float64]:
    """Trace from a surface detector to the production shell. Upgoing means c < 0."""
    vertical_projection = EARTH_RADIUS_KM * np.asarray(cos_zenith, dtype=float)
    shell_term = PRODUCTION_HEIGHT_KM * (2 * EARTH_RADIUS_KM + PRODUCTION_HEIGHT_KM)
    return np.sqrt(vertical_projection**2 + shell_term) - vertical_projection


def survival_probability(
    distance_km: ArrayLike,
    energy_gev: ArrayLike,
    delta_m2_ev2: float = DEFAULT_DELTA_M2_EV2,
    mixing: float = DEFAULT_MIXING,
) -> NDArray[np.float64]:
    """Return P(nu_mu -> nu_mu). Mixing is sin²(2 theta)."""
    with np.errstate(over="ignore"):
        phase = (1.267 * np.asarray(distance_km) / np.asarray(energy_gev)) * delta_m2_ev2
    if not np.all(np.isfinite(phase)):
        raise ValueError("The oscillation phase must be finite.")
    return 1.0 - mixing * np.sin(phase) ** 2


def mean_deflection_deg(momentum_gev_c: ArrayLike) -> NDArray[np.float64]:
    """Power law through the paper's two angle anchors, capped at 90 degrees."""
    slope = log(20.0 / 55.0) / log(1.5 / 0.4)
    momentum = np.asarray(momentum_gev_c, dtype=float)
    # Apply the cap in momentum space, including at zero momentum.
    cap_momentum = 0.4 * (90.0 / 55.0) ** (1.0 / slope)
    return 55.0 * (np.maximum(momentum, cap_momentum) / 0.4) ** slope


def muon_zenith_cosine(
    neutrino_cos_zenith: ArrayLike, deflection_rad: ArrayLike, azimuth_rad: ArrayLike
) -> NDArray[np.float64]:
    """Project the scattered direction onto the same vertical zenith axis."""
    c = np.asarray(neutrino_cos_zenith, dtype=float)
    transverse = np.sqrt(np.maximum(0.0, 1.0 - c**2))
    scattered = c * np.cos(deflection_rad) + transverse * np.sin(deflection_rad) * np.cos(azimuth_rad)
    return np.clip(scattered, -1.0, 1.0)


def simulate(
    event_count: int,
    seed: int,
    delta_m2_ev2: float = DEFAULT_DELTA_M2_EV2,
    mixing: float = DEFAULT_MIXING,
    spectral_index: float = DEFAULT_SPECTRAL_INDEX,
) -> Events:
    """Sample pairs of antipodal, unoscillated muon-neutrino interactions."""
    if event_count < 2 or event_count % 2:
        raise ValueError("--events must be a positive even integer.")
    if seed < 0:
        raise ValueError("--seed must be nonnegative.")
    if not isfinite(delta_m2_ev2) or delta_m2_ev2 < 0:
        raise ValueError("--delta-m2 must be finite and nonnegative.")
    if not 0 <= mixing <= 1:
        raise ValueError("--mixing must be between 0 and 1.")
    if not isfinite(spectral_index) or spectral_index <= 0:
        raise ValueError("--spectral-index must be finite and positive.")

    rng = np.random.default_rng(seed)
    pair_count = event_count // 2
    quantile = rng.random(pair_count)
    log_range = log(ENERGY_MAX_GEV / ENERGY_MIN_GEV)
    power = 1.0 - spectral_index
    if power == 0:
        log_energy_ratio = quantile * log_range
    else:
        log_energy_ratio = np.log1p(quantile * np.expm1(power * log_range)) / power
    energy = ENERGY_MIN_GEV * np.exp(log_energy_ratio)
    cos_zenith = rng.random(pair_count)

    # The muon takes a random fraction of the energy available above its rest mass.
    kinetic_energy = rng.beta(3.0, 2.0, pair_count) * (energy - MUON_MASS_GEV)
    momentum = np.sqrt(kinetic_energy * (kinetic_energy + 2 * MUON_MASS_GEV))
    deflection = 2.0 * mean_deflection_deg(momentum) * rng.beta(2.0, 2.0, pair_count)
    azimuth = rng.uniform(0.0, 2 * np.pi, pair_count)
    muon_cos = muon_zenith_cosine(cos_zenith, np.deg2rad(deflection), azimuth)

    # Reflect each direction together with its muon so both no-oscillation controls
    # are symmetric even at finite sample size and after applying momentum cuts.
    neutrino_cos = np.concatenate((cos_zenith, -cos_zenith))
    energy = np.tile(energy, 2)
    survival = survival_probability(baseline_km(neutrino_cos), energy, delta_m2_ev2, mixing)
    return Events(
        neutrino_energy_gev=energy,
        neutrino_cos_zenith=neutrino_cos,
        muon_momentum_gev_c=np.tile(momentum, 2),
        muon_cos_zenith=np.concatenate((muon_cos, -muon_cos)),
        deflection_deg=np.tile(deflection, 2),
        survival=survival,
    )


def up_down(cos_zenith: ArrayLike, weights: ArrayLike | None = None) -> tuple[float, float]:
    """Count events beyond the paper's horizon cut, with optional weights."""
    cos_zenith = np.asarray(cos_zenith)
    upgoing = (-1.0 < cos_zenith) & (cos_zenith < -HORIZON_CUT)
    downgoing = (HORIZON_CUT < cos_zenith) & (cos_zenith < 1.0)
    if weights is None:
        return float(np.count_nonzero(upgoing)), float(np.count_nonzero(downgoing))
    weights = np.asarray(weights)
    return float(weights[upgoing].sum()), float(weights[downgoing].sum())


def asymmetry(up: float, down: float) -> float:
    """Return (U-D)/(U+D), or NaN when no events pass the cuts."""
    total = up + down
    return (up - down) / total if total else float("nan")


def statistical_error(up: float, down: float) -> float:
    """Propagate independent Poisson count errors for the measured asymmetry."""
    total = up + down
    return float(np.sqrt((1 - asymmetry(up, down) ** 2) / total)) if total else float("nan")
