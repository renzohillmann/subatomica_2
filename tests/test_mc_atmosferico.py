"""Controles físicos y numéricos del estudio de Honda, independientes del modelo de pares."""
import unittest

import numpy as np

import mc_atmosferico as mc


class TestAtmosfericos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f = mc.leer_flujo()
        cls.m = mc.generar(100_000, 42)
        cls.s = mc.sigma_final(cls.m)
        cls.t = mc.transicion(mc.distancia(cls.m.z)/cls.m.E)
        cls.tasas = mc.integrar()

    def test_flujo_y_volumen(self):
        for sol in ("min", "max"):
            f = mc.leer_flujo(sol)
            self.assertEqual(f.phi.shape, (20, 41, 4))
            self.assertAlmostEqual(f.probabilidades.sum(), 1)
            self.assertAlmostEqual(2*np.pi*np.diff(f.cenit).sum(), 4*np.pi)
            self.assertAlmostEqual(np.diff(f.bordes).sum(), 9.9)
        np.testing.assert_allclose(self.f.probabilidades.sum(axis=(0, 1)),
                                   [.33969, .33790, .16882, .15359], atol=5.1e-6)
        for _, _, res in mc.validar_muestreo(self.m, self.f).values():
            self.assertLess(np.abs(res).max(), 5.)

    def test_geometria_y_probabilidad(self):
        np.testing.assert_allclose(mc.distancia([-1,0,1]), [12757, np.sqrt(15*12757), 15])
        self.assertAlmostEqual(mc.transicion(np.pi/(2*1.27*mc.DM2)), 1.)
        self.assertTrue(np.all(mc.transicion(self.m.E, mezcla=0) == 0))
        with self.assertRaises(ValueError):
            mc.transicion(1., mezcla=1.1)
        self.assertTrue(np.all((self.t >= 0) & (self.t <= 1)))

    def test_intercambio_conserva_signo_y_usa_seccion_final(self):
        # Conversión completa: μ→e toma σ_e y e→μ toma σ_μ, para ambas cargas.
        tipo = np.arange(4)
        s = np.array([[10., 11., 10., 11.], [20., 21., 20., 21.]])
        np.testing.assert_array_equal(mc.pesos(tipo, s, 1., "mue"),
                                      [[0,0,10,11], [20,21,0,0]])
        np.testing.assert_array_equal(mc.pesos(tipo, s, 1., "mutau"),
                                      [[0,0,0,0], [0,0,20,21]])
        u, v = mc.pesos(tipo, np.ones((2,4)), .73, "mue")
        np.testing.assert_allclose(u+v, 1)
        for c in mc.CANALES:
            np.testing.assert_array_equal(mc.pesos(tipo, s, 0., c), mc.pesos(tipo, s, 0., "sin"))

    def test_reproducibilidad_original(self):
        m = mc.generar()
        np.testing.assert_array_equal(np.bincount(m.tipo), [339589, 337876, 168479, 154056])
        s = mc.sigma_final(m)
        sin = mc.pesos(m.tipo, s, 0., "sin")
        tau = mc.pesos(m.tipo, s, mc.transicion(mc.distancia(m.z)/m.E), "mutau")
        r = mc.estimar(sin, tau, m.z)
        # Tolerancia de redigitalización frente a las salidas de Colab.
        self.assertAlmostEqual(r["R"], .70042326826, delta=1e-6)
        self.assertAlmostEqual(r["A_mu"], -.2856, delta=5e-5)
        self.assertEqual(r["Q_e"], 1.)
        self.assertEqual(r["se_Q_e"], 0.)
        self.assertEqual(r["R"], r["Q_mu"])

    def test_pesos_y_referencia_directa(self):
        m = self.m
        for modelo in ("RFG_LS", "LFG_NAV"):
            tasas = mc.integrar(modelo=modelo)
            s = mc.sigma_final(m, modelo)
            ref = mc.pesos(m.tipo, s, 0, "sin")
            for c in mc.CANALES:
                w = mc.pesos(m.tipo, s, self.t, c)
                estimado = mc.estimar(ref, w, m.z)
                integral = mc.prediccion(tasas, c)
                for k in mc.METRICAS:
                    self.assertLessEqual(abs(estimado[k]-integral[k]), 5*estimado["se_"+k]+1e-12)
                for j in (0,1):
                    self.assertLess(abs(w[j].mean()-tasas[c][0,j]), 5*w[j].std()/np.sqrt(len(m.E)))

    def test_covarianza_y_escala(self):
        m = self.m
        w = mc.pesos(m.tipo, self.s, self.t, "mue")
        ref = mc.pesos(m.tipo, self.s, self.t, "sin")
        val, inf = mc.estimar(ref, w, m.z, influencias=True)
        otro = mc.estimar(np.array(ref)*31, np.array(w)*31, m.z)
        for k in mc.METRICAS:
            self.assertAlmostEqual(inf[k].sum(), 0)
            self.assertAlmostEqual(val[k], otro[k])
            self.assertAlmostEqual(val["se_"+k], otro["se_"+k])
        self.assertEqual(mc.estimar(ref, ref, m.z)["se_R"], 0.)
        np.testing.assert_equal(mc.ud(np.ones(4), np.array([-.3, -.2, .2, .3])),
                                (np.array([1., 0., 0., 0.]), np.array([0., 0., 0., 1.])))

    def test_integral_estable_y_degeneracion(self):
        fina = mc.integrar(orden=(8,96))
        for c in mc.CANALES:
            np.testing.assert_allclose(self.tasas[c], fina[c], atol=1e-9, rtol=0)
        tau = mc.prediccion(self.tasas, "mutau")
        e = mc.prediccion(self.tasas, "mue", mc.igualar_r(self.tasas))
        self.assertAlmostEqual(tau["R"], e["R"])
        self.assertGreater(e["A_e"]-tau["A_e"], .15)

    def test_alturas_y_respuesta(self):
        m = self.m
        h = mc.alturas_honda(m)
        self.assertTrue(np.all((h>0) & (h<100)))
        np.testing.assert_array_equal(h, mc.alturas_honda(m))
        for p, z, a in mc.respuesta(m, escala=0.):
            np.testing.assert_allclose(z, m.z)
            self.assertTrue(np.all((a==0) & (p>=0)))
        for _, z, a in mc.respuesta(m):
            self.assertTrue(np.all((abs(z)<=1) & (a>=0) & (a<=180)))


if __name__ == "__main__":
    unittest.main()

