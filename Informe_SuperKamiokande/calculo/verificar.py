"""Reproduce los resultados de la comparación de canales del informe.

Utiliza sólo NumPy, el código de la simulación y las tablas locales.
La opción --replicas repite las 60 muestras de control. No escribe archivos.
"""
import argparse
from pathlib import Path
import sys

import numpy as np

CARPETA = Path(__file__).resolve().parent
# En el ZIP los módulos están junto a este archivo. En el repositorio
# se usa la misma implementación que importa el cuaderno de la raíz.
if not (CARPETA / "mc_atmosferico.py").is_file():
    sys.path.insert(0, str(CARPETA.parents[1]))
import mc_atmosferico as mc
from neutrino_model import mean_deflection_deg, muon_zenith_cosine


def invertir_cdf(u, cdf):
    """Invierte una función de distribución y verifica los cuantiles."""
    x = np.linspace(0, 1, 200_001)
    f = np.maximum.accumulate(np.clip(cdf(x), 0, 1))
    conservar = np.r_[True, np.diff(f) > 0]
    q = np.interp(u, f[conservar], x[conservar])
    np.testing.assert_allclose(cdf(q), u, rtol=0, atol=1e-9)
    return q


def variantes(m):
    """Cambia la dispersión conservando los cuantiles, el azimut y las medias."""
    rng = np.random.default_rng(129)
    y = rng.beta(3, 2, m.E.size)
    b = rng.beta(2, 2, m.E.size)
    phi = rng.uniform(0, 2*np.pi, m.E.size)
    # CDF de las distribuciones de partida Beta(3,2) y Beta(2,2).
    uy, ub = y**3 * (4 - 3*y), b**2 * (3 - 2*b)
    # Beta(3/2,1) y Beta(1,1) tienen inversas elementales.
    ya, ba = uy**(2/3), ub
    # Inversas de las CDF de Beta(6,4) y Beta(4,4).
    ye = invertir_cdf(uy, lambda x: x**6 * (84 + x*(-216 + x*(189 - 56*x))))
    be = invertir_cdf(ub, lambda x: x**4 * (35 + x*(-84 + x*(70 - 20*x))))

    for caso, fraccion, apertura, escala in [
        ("Referencia", y, b, 1.0),
        ("Mayor dispersion", ya, ba, 1.0),
        ("Menor dispersion", ye, be, 1.0),
        ("Escala x 0.75", y, b, 0.75),
        ("Escala x 1.25", y, b, 1.25),
    ]:
        masa = 0.000511  # GeV, sólo el electrón interviene en Delta A_e.
        energia = fraccion * np.maximum(m.E-masa, 0)
        p = np.sqrt(energia * (energia + 2*masa))
        media = np.minimum(90., escala * mean_deflection_deg(p))
        alfa = np.deg2rad(2 * apertura * media)
        yield caso, muon_zenith_cosine(m.z, alfa, phi)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replicas", action="store_true", help="Repetir la prueba de convergencia")
    args = parser.parse_args()
    integral = mc.integrar(orden=(6, 64))
    fina = mc.integrar(orden=(8, 96))
    s = mc.igualar_r(integral)
    hipotesis = (("mutau", 1.), ("mue", s))
    ref = mc.prediccion(integral, "mutau")
    print("Cuadratura      s        Q_mu       Q_e       R        A_mu       A_e")
    for canal, amplitud in hipotesis:
        v = mc.prediccion(integral, canal, amplitud)
        u = mc.prediccion(fina, canal, amplitud)
        np.testing.assert_allclose(v["R"], ref["R"], atol=1e-13, rtol=0)
        for k in mc.METRICAS:
            np.testing.assert_allclose(v[k], u[k], atol=2e-12, rtol=0)
        print(f"{canal:11} {amplitud:9.6f}", *(f"{v[k]:9.6f}" for k in ("Q_mu", "Q_e", "R", "A_mu", "A_e")))
    maxima = mc.prediccion(integral, "mue", 1.)
    print(f"mu-e con s=1: Q_mu={maxima['Q_mu']:.6f}, Q_e={maxima['Q_e']:.6f}")
    # Filas de la cuadratura: total, ascendentes y descendentes. Columna 1: e.
    aumento = s*(integral["mue"][1:, 1]/integral["sin"][1:, 1] - 1)
    print(f"Aumento electronico mu-e: U={aumento[0]:.3%}, D={aumento[1]:.3%}")
    u0, d0 = integral["sin"][1:, 0]
    u, d = integral["mutau"][1:, 0]
    razon = (u0/d0) * (u/u0) / (d/d0)
    np.testing.assert_allclose((razon-1)/(razon+1), ref["A_mu"], rtol=1e-12)
    print(f"Hemisferios mu-tau: U0/D0={u0/d0:.5f}, U/U0={u/u0:.5f}, "
          f"D/D0={d/d0:.5f}, U/D={razon:.5f}")
    if args.replicas:
        _, resumen = mc.convergencia(ref)
        for fila in resumen:
            print(f"N={fila['N']:7d}   {fila['observable']:5}  error MC medio = {fila['se_medio']:.6f}")

    m = mc.generar(1_000_000, 42)
    sigma = mc.sigma_final(m)
    t = mc.transicion(mc.distancia(m.z)/m.E)
    base = mc.pesos(m.tipo, sigma, 0., "sin")
    pesos = [mc.pesos(m.tipo, sigma, a*t, c) for c, a in hipotesis]
    leptones = tuple(mc.respuesta(m, 129))
    (_, zm, _), (_, ze, _) = leptones
    contrastes, influencias = [], []
    for nombre, zmu, zel in [("Neutrino", m.z, m.z), ("Lepton", zm, ze)]:
        (vt, it), (ve, ie) = [mc.estimar(base, w, zmu, zel, influencias=True) for w in pesos]
        if nombre == "Neutrino":
            print(f"Errores MC mu-tau: R={vt['se_R']:.6f}, A_mu={vt['se_A_mu']:.6f}")
        print(nombre, "   mu-tau      mu-e       diferencia   error MC pareado")
        for k in ("R", "A_mu", "A_e"):
            # La resta por sorteo conserva la covarianza entre hipótesis.
            error = mc.error_mc(ie[k]-it[k])
            print(f"{k:10} {vt[k]:10.6f} {ve[k]:10.6f} {ve[k]-vt[k]:11.6f} {error:13.6f}")
        contrastes.append(ve["A_e"]-vt["A_e"])
        influencias.append(ie["A_e"]-it["A_e"])
    np.testing.assert_allclose(contrastes, [0.1752006850949, 0.1046741382130], rtol=0, atol=1e-11)
    # La misma muestra también correlaciona los dos ejes del apéndice A.
    c_nu, c_lep = contrastes
    g_nu, g_lep = influencias
    error_d = mc.error_mc(((c_lep/c_nu)*g_nu - g_lep)/c_nu)
    print(f"Reduccion: {1-c_lep/c_nu:.6f} +/- {error_d:.6f} (MC)")

    print("Cinematica         Delta A_e   Reduccion")
    for caso, z in variantes(m):
        if caso == "Referencia":
            np.testing.assert_allclose(z, ze, atol=2e-14, rtol=0)
        at, ae = [mc.asimetria(w[1], z)[0] for w in pesos]
        print(f"{caso:18} {ae-at:9.6f} {1-(ae-at)/contrastes[0]:11.3%}")

    escenarios, _ = mc.comparar_supuestos(m, sigma, t, mc.alturas_honda(m, 601), leptones, s)
    tabla = {v["caso"]: v for v in escenarios if v["canal"] == "mutau"}
    print("Variaciones mu-tau     cambio R   error MC  cambio A_mu   error MC")
    for caso in ("Máximo solar", "LFG-NAV", "Altura HKKM", "E >= 0.5 GeV",
                 "E <= 5 GeV", "Dirección del leptón"):
        v = tabla[caso]
        print(f"{caso:21} {v['delta_R']:+9.5f} {v['se_delta_R']:10.5f}"
              f" {v['delta_A_mu']:+12.5f} {v['se_delta_A_mu']:10.5f}")


if __name__ == "__main__":
    main()
