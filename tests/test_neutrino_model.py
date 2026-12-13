import unittest

import numpy as np

from neutrino_model import (
    DEFAULT_DELTA_M2_EV2,
    asymmetry,
    baseline_km,
    mean_deflection_deg,
    muon_zenith_cosine,
    simulate,
    survival_probability,
    up_down,
)


class NeutrinoModelTest(unittest.TestCase):
    def test_vertical_and_horizontal_baselines(self):
        np.testing.assert_allclose(baseline_km([-1, 0, 1]), [12_757, 437.4414, 15], atol=1e-4)

    def test_first_disappearance_maximum(self):
        distance = np.pi / (2 * 1.267 * DEFAULT_DELTA_M2_EV2)
        self.assertAlmostEqual(survival_probability(distance, 1), 0.0)
        self.assertAlmostEqual(survival_probability(distance, 1, mixing=0), 1.0)

    def test_scattering_uses_the_same_zenith_axis(self):
        np.testing.assert_allclose(mean_deflection_deg([0.4, 1.5]), [55, 20])
        np.testing.assert_allclose(muon_zenith_cosine([-1, 0, 1], 0, np.pi), [-1, 0, 1])
        np.testing.assert_allclose(muon_zenith_cosine(0, np.pi / 2, [0, np.pi]), [1, -1])

    def test_zenith_cuts_are_strict(self):
        directions = [-1.0, -0.8, -0.2, 0.2, 0.8, 1.0]
        self.assertEqual(up_down(directions, [100, 2, 100, 100, 3, 100]), (2.0, 3.0))

    def test_mirroring_survives_momentum_selection_and_scattering(self):
        events = simulate(20_000, 12, mixing=0)
        selected = (0.2 <= events.muon_momentum_gev_c) & (events.muon_momentum_gev_c < 0.4)
        weights = events.survival[selected]
        for cos_zenith in (events.neutrino_cos_zenith, events.muon_cos_zenith):
            self.assertEqual(asymmetry(*up_down(cos_zenith[selected], weights)), 0.0)


if __name__ == "__main__":
    unittest.main()
