"""Monte Carlo de flujo atmosférico y control por cuadratura.

Convención de columnas: νμ, anti-νμ, νe, anti-νe. Energía en GeV,
distancia en km, sección eficaz en unidades de 10⁻³⁸ cm² por molécula.
"""
from dataclasses import dataclass
from functools import lru_cache
import gzip
from pathlib import Path
import re

import numpy as np

from neutrino_model import MUON_MASS_GEV, mean_deflection_deg, muon_zenith_cosine

DATOS = Path(__file__).resolve().parent / "data"
ESPECIES = ("nu_mu", "nubar_mu", "nu_e", "nubar_e")
DM2 = 2.2e-3
CANALES = ("sin", "mutau", "mue")
METRICAS = ("R", "A_mu", "A_e", "Q_mu", "Q_e")


@dataclass(frozen=True)
class Flujo:
    energia: np.ndarray
    bordes: np.ndarray
    cenit: np.ndarray       # límites [inferior, superior] por banda
    phi: np.ndarray         # banda, energía, especie

    @property
    def masas(self):
        angulo = 2 * np.pi * (self.cenit[:, 1] - self.cenit[:, 0])
        return self.phi * angulo[:, None, None] * np.diff(self.bordes)[None, :, None]

    @property
    def probabilidades(self):
        m = self.masas
        return m / m.sum()


@lru_cache(None)
def leer_flujo(sol="min"):
    if sol not in ("min", "max"):
        raise ValueError("Se requiere mínimo o máximo solar.")
    bandas, bloques = [], []
    with gzip.open(DATOS / f"kam-ally-20-01-mtn-sol{sol}.d.gz", "rt") as archivo:
        for linea in archivo:
            if "average flux" in linea:
                z = re.search(r"cosZ\s*=\s*([-\d.]+)\s*--\s*([-\d.]+)", linea)
                bandas.append(tuple(map(float, z.groups())))
                bloques.append([])
            elif linea.strip() and "Enu" not in linea:
                bloques[-1].append(list(map(float, linea.split())))
    tabla = np.asarray(bloques)
    bandas = np.asarray(bandas)
    centros = tabla[0, :, 0]
    if (tabla.shape != (20, 101, 5) or not np.all(tabla[:, :, 0] == centros)
            or not np.allclose(bandas, np.stack((np.arange(9, -11, -1),
                                                 np.arange(10, -10, -1)), axis=1) / 10)
            or not np.all(np.diff(centros) > 0) or np.any(tabla[:, :, 1:] < 0)
            or not np.isfinite(tabla).all()):
        raise ValueError("Malla HKKM2014 inválida.")
    usar = (centros >= .1) & (centros <= 10)
    e = centros[usar]
    bordes = np.r_[.1, (e[:-1] + e[1:]) / 2, 10.]
    return Flujo(e, bordes, bandas, tabla[:, usar, 1:])


@lru_cache(None)
def secciones(modelo="RFG_LS"):
    if modelo not in ("RFG_LS", "LFG_NAV"):
        raise ValueError("Modelo de sección eficaz desconocido.")
    t = np.genfromtxt(DATOS / f"secciones_eficaces_{modelo}.csv", delimiter=",", names=True)
    e = t["E_GeV"]
    agua = np.stack([t[k+"_H2O_cm2"] for k in ESPECIES]) / 1e-38
    suma = np.stack([t[k+"_O_cm2"] + 2*t[k+"_H_cm2"] for k in ESPECIES]) / 1e-38
    if (e[0] != .1 or e[-1] != 10 or not np.all(np.diff(e) > 0)
            or not np.isfinite(agua).all() or (agua < 0).any()
            or not np.allclose(agua, suma, rtol=1e-10, atol=0)):
        raise ValueError("Revisar la malla o la composición del agua.")
    return e, agua


def distancia(z, h=15.):
    proyeccion = 6371. * np.asarray(z)
    return np.sqrt(proyeccion**2 + h * (2*6371. + h)) - proyeccion


def transicion(le, dm2=DM2, mezcla=1.):
    if not (0 <= mezcla <= 1 and np.isfinite(dm2) and dm2 >= 0):
        raise ValueError("Parámetros de oscilación inválidos.")
    return mezcla * np.sin(1.27 * dm2 * le)**2


@dataclass(frozen=True)
class Muestra:
    E: np.ndarray
    z: np.ndarray
    tipo: np.ndarray
    banda: np.ndarray
    celda_e: np.ndarray


def generar(n=10**6, semilla=42, flujo=None):
    """Conserva el orden de sorteos de Colab sin cambiar el estado global."""
    if n < 1:
        raise ValueError("El tamaño debe ser positivo.")
    f = leer_flujo() if flujo is None else flujo
    rng = np.random.RandomState(semilla)
    p = f.masas.sum(axis=2).ravel()
    i = rng.choice(p.size, size=n, p=p/p.sum())
    b, k = np.divmod(i, len(f.energia))
    e = rng.uniform(f.bordes[k], f.bordes[k+1])
    z = rng.uniform(f.cenit[b, 0], f.cenit[b, 1])
    u = rng.random_sample(n)
    limites = np.cumsum(f.phi / f.phi.sum(axis=2, keepdims=True), axis=2)
    tipo = sum((u >= limites[b, k, j]).astype(np.int8) for j in range(3))
    return Muestra(e, z, tipo, b, k)


def sigma_final(m, modelo="RFG_LS"):
    """Sección eficaz de cada posible sabor final, conservando ν o anti-ν."""
    e, sigma = secciones(modelo)
    if m.E.min() < e[0] or m.E.max() > e[-1]:
        raise ValueError("Fuera del intervalo de secciones eficaces.")
    mu, el = np.empty_like(m.E), np.empty_like(m.E)
    for signo in (0, 1):
        usar = m.tipo % 2 == signo
        energia = m.E[usar]
        mu[usar] = np.interp(energia, e, sigma[signo])
        el[usar] = np.interp(energia, e, sigma[signo+2])
    return mu, el


def pesos(tipo, sigma, t, canal):
    """Contribuciones esperadas a las dos clases de corriente cargada."""
    mu, el = sigma
    inicial_mu = tipo < 2
    if canal == "sin":
        return mu * inicial_mu, el * ~inicial_mu
    if canal == "mutau":
        return mu * inicial_mu * (1-t), el * ~inicial_mu
    if canal == "mue":
        return mu * np.where(inicial_mu, 1-t, t), el * np.where(inicial_mu, t, 1-t)
    raise ValueError("Canal desconocido.")


def ud(w, z):
    return w * (z < -.2), w * (z > .2)


def asimetria(w, z):
    u, d = ud(w, z)
    total = u.sum() + d.sum()
    if total <= 0:
        raise ValueError("No hay eventos fuera de la región horizontal.")
    a = (u.sum() - d.sum()) / total
    # Contribución lineal de cada sorteo al estimador, con suma cero.
    return a, ((1-a)*u - (1+a)*d) / total


def cociente(w, w0):
    den = w0.sum()
    if den <= 0:
        raise ValueError("La predicción de referencia está vacía.")
    q = w.sum() / den
    return q, (w - q*w0) / den


def error_mc(influencia):
    n = influencia.size
    return np.sqrt(n/(n-1) * np.sum(influencia**2))


def estimar(base, osc, z_mu, z_e=None, *, influencias=False):
    """Método delta conjunto. Cada fila conserva los pesos correlacionados."""
    if z_e is None:
        z_e = z_mu
    qm, im = cociente(osc[0], base[0])
    qe, ie = cociente(osc[1], base[1])
    if qe <= 0:
        raise ValueError("Predicción electrónica vacía.")
    r = qm/qe
    am, iam = asimetria(osc[0], z_mu)
    ae, iae = asimetria(osc[1], z_e)
    vals = dict(zip(METRICAS, (r, am, ae, qm, qe)))
    inf = dict(zip(METRICAS, ((im - r*ie)/qe, iam, iae, im, ie)))
    vals.update({"se_"+k: error_mc(v) for k, v in inf.items()})
    return (vals, inf) if influencias else vals


def validar_muestreo(m, flujo):
    """Residuos marginales binomiales. Las categorías no son independientes."""
    p = flujo.probabilidades
    n = len(m.E)
    salida = {}
    for nombre, x, prob in (("especie", m.tipo, p.sum(axis=(0, 1))),
                            ("energía", m.celda_e, p.sum(axis=(0, 2))),
                            ("cenit", m.banda, p.sum(axis=(1, 2)))):
        freq = np.bincount(x, minlength=len(prob))/n
        salida[nombre] = (prob, freq, (freq-prob)/np.sqrt(prob*(1-prob)/n))
    return salida


@lru_cache(None)
def _tabla_alturas():
    tablas = []
    for s, clave in enumerate(("numu", "numubar", "nue", "nuebar")):
        with gzip.open(DATOS / f"kam-ally-aa-{clave}.d.gz", "rt") as archivo:
            lineas = archivo.readlines()
        datos = []
        for b in range(20):
            inicio = 102*b
            cab = np.fromstring(lineas[inicio], sep=" ")
            filas = np.loadtxt(lineas[inicio+1:inicio+102])
            if b == s == 0:
                e, p = filas[:, 0], cab[4:]
            if (tuple(cab[:3]) != (1, s+1, b+1) or not np.array_equal(cab[4:], p)
                    or not np.array_equal(filas[:, 0], e)):
                raise ValueError("Tabla de cuantiles inconsistente.")
            datos.append(filas[:, 1:] / 1000)  # metros a km
        tablas.append(datos)
    return np.log(e), p, np.asarray(tablas)


def alturas_honda(m, semilla=601):
    """Interpolación bilineal en log(E) y cuantil, extremos constantes."""
    x, p, tabla = _tabla_alturas()
    loge = np.clip(np.log(m.E), x[0], x[-1])
    u = np.clip(np.random.default_rng(semilla).random(len(loge)), p[0], p[-1])
    k = np.searchsorted(x, loge).clip(1, len(x)-1)
    j = np.searchsorted(p, u).clip(1, len(p)-1)
    a = (loge - x[k-1])/(x[k]-x[k-1])
    b = (u - p[j-1])/(p[j]-p[j-1])

    def interpolar(ind):
        return (1-b)*tabla[m.tipo, m.banda, ind, j-1] + b*tabla[m.tipo, m.banda, ind, j]

    return (1-a)*interpolar(k-1) + a*interpolar(k)


def respuesta(m, semilla=129, escala=1.):
    """Modelo cinemático ilustrativo. Se reutilizan los sorteos entre hipótesis."""
    rng = np.random.default_rng(semilla)
    y = rng.beta(3, 2, len(m.E))
    apertura = rng.beta(2, 2, len(m.E))
    azimut = rng.uniform(0, 2*np.pi, len(m.E))
    for masa in (MUON_MASS_GEV, .000511):
        t = y*np.maximum(m.E-masa, 0.)
        p = np.sqrt(t*(t + 2*masa))
        alfa = 2*apertura*np.minimum(90., escala*mean_deflection_deg(p))
        yield p, muon_zenith_cosine(m.z, np.deg2rad(alfa), azimut), alfa


def _nodos(intervalos, orden):
    x, w = np.polynomial.legendre.leggauss(orden)
    radio = (intervalos[:, 1] - intervalos[:, 0])[:, None] / 2
    return intervalos[:, :1] + radio*(x+1), radio*w


def integrar(flujo=None, modelo="RFG_LS", dm2=DM2, h=15., orden=(6, 64)):
    """Cuadratura independiente sin sorteos. Devuelve tasas por banda y sabor.

    Las columnas representan μ y e. La dependencia de las tasas en la
    amplitud es lineal. La fase se integra antes de formar los cocientes.
    """
    f = leer_flujo() if flujo is None else flujo
    grid, sigma = secciones(modelo)
    # Cortes de flujo constante y nudos de interpolación de las secciones.
    cortes = np.union1d(f.bordes, grid)
    e, de = _nodos(np.column_stack((cortes[:-1], cortes[1:])), orden[0])
    e, de = e.ravel(), de.ravel()
    k = np.searchsorted(f.bordes, e) - 1
    z, dz = _nodos(f.cenit, orden[1])
    # Integramos ν y anti-ν por separado antes de sumar las contribuciones.
    s = np.column_stack([np.interp(e, grid, col) for col in sigma])
    mu, el = s[:, :2], s[:, 2:]
    resultados = {c: np.zeros((len(z), 2)) for c in CANALES}
    norma = 0.
    for b in range(len(z)):
        phi = f.phi[b, k]
        a, b_e = phi[:, :2], phi[:, 2:]
        jac = 2*np.pi*de*dz[b].sum()
        norma += np.sum(jac*phi.sum(axis=1))
        fase = 1.27*dm2*distancia(z[b], h)[None, :]/e[:, None]
        t = (np.sin(fase)**2 * dz[b]).sum(axis=1)[:, None]/dz[b].sum()
        def tasas(fm, fe):
            return [np.sum(jac * (fm*mu).sum(axis=1)), np.sum(jac * (fe*el).sum(axis=1))]
        resultados["sin"][b] = tasas(a, b_e)
        resultados["mutau"][b] = tasas(a*(1-t), b_e)
        resultados["mue"][b] = tasas(a*(1-t) + b_e*t, b_e*(1-t) + a*t)
    # Los cortes ±0.2 son bordes de las bandas HKKM, nunca las dividen.
    eje = f.cenit.mean(axis=1)
    return {c: np.array([v.sum(axis=0), v[eje < -.2].sum(axis=0),
                         v[eje > .2].sum(axis=0)]) / norma for c, v in resultados.items()}


def prediccion(tasas, canal, mezcla=1.):
    """A partir de tasas integradas [total, U, D] × [μ, e] para mezcla máxima."""
    if np.any((np.asarray(mezcla) < 0) | (np.asarray(mezcla) > 1)):
        raise ValueError("Amplitud fuera de rango.")
    ref = tasas["sin"]
    w = ref + np.asarray(mezcla)[..., None, None] * (tasas[canal]-ref)
    q = w[..., 0, :] / ref[0]
    a = (w[..., 1, :] - w[..., 2, :]) / (w[..., 1, :] + w[..., 2, :])
    return dict(R=q[..., 0]/q[..., 1], A_mu=a[..., 0], A_e=a[..., 1],
                Q_mu=q[..., 0], Q_e=q[..., 1])


def igualar_r(tasas):
    """Amplitud de μ↔e que iguala el R de μ↔τ a mezcla máxima, a Δm² común."""
    objetivo = prediccion(tasas, "mutau")["R"]
    e = prediccion(tasas, "mue")
    mezcla = (1-objetivo) / (1-e["Q_mu"] + objetivo*(e["Q_e"]-1))
    if not 0 <= mezcla <= 1:
        raise ValueError("No existe una mezcla física que iguale R.")
    return mezcla


def barrido(masas, amplitudes):
    mapas = {canal: {k: [] for k in METRICAS} for canal in ("mutau", "mue")}
    for dm in masas:
        tasas = integrar(dm2=dm, orden=(4, 96))
        for canal, mapa in mapas.items():
            for k, v in prediccion(tasas, canal, amplitudes).items():
                mapa[k].append(v)
    return {canal: {k: np.array(v).T for k, v in mapa.items()}
            for canal, mapa in mapas.items()}


def convergencia(referencia, tamanos=(10_000, 100_000, 1_000_000), replicas=20,
                 *, dm2=DM2, h=15., mezcla=1.):
    """Cada fila procede de una simulación independiente, sin prefijos compartidos."""
    filas, resumen = [], []
    semillas = np.random.SeedSequence(20261211).spawn(len(tamanos)*replicas)
    for n in tamanos:
        for _ in range(replicas):
            semilla = int(semillas[len(filas)].generate_state(1)[0])
            m = generar(n, semilla)
            # Para μ↔τ el factor electrónico se cancela exactamente en R.
            mu = sigma_final(m)[0] * (m.tipo < 2)
            w = mu*(1-transicion(distancia(m.z, h)/m.E, dm2, mezcla))
            r, dr = cociente(w, mu)
            a, da = asimetria(w, m.z)
            filas.append(dict(N=n, semilla=semilla, R=r, A_mu=a,
                              se_R=error_mc(dr), se_A_mu=error_mc(da)))
        grupo = filas[-replicas:]
        for k in ("R", "A_mu"):
            v = np.array([item[k] for item in grupo])
            resumen.append(dict(N=n, observable=k, media=v.mean(), sd=v.std(ddof=1),
                                se_medio=np.mean([item["se_"+k] for item in grupo]),
                                rmse=np.sqrt(np.mean((v - referencia[k])**2))))
    return filas, resumen


def comparar_supuestos(m, sigma, t, h, leptones, mezcla_e, *, dm2=DM2, semilla_angulo=129):
    """Variaciones sobre la misma muestra. Errores pareados para los cambios."""
    (pm, zm, _), (pe, ze, _) = leptones
    fmin, fmax = leer_flujo(), leer_flujo("max")
    idx = (m.banda, m.celda_e, m.tipo)
    solar = (fmax.phi / fmin.phi)[idx]
    alturas = transicion(distancia(m.z, h)/m.E, dm2)
    # Cada par de máscaras actúa en el sabor FINAL. La razón del flujo se
    # evalúa en el inicial. Las máscaras de impulso son selecciones de prueba.
    casos = [
        ("Referencia", sigma, t, (1, 1), (m.z, m.z)),
        ("Máximo solar", sigma, t, (solar, solar), (m.z, m.z)),
        ("LFG-NAV", sigma_final(m, "LFG_NAV"), t, (1, 1), (m.z, m.z)),
        ("Altura HKKM", sigma, alturas, (1, 1), (m.z, m.z)),
        ("E >= 0.5 GeV", sigma, t, (m.E >= .5,)*2, (m.z, m.z)),
        ("E <= 5 GeV", sigma, t, (m.E <= 5.,)*2, (m.z, m.z)),
        ("Dirección del leptón", sigma, t, (1, 1), (zm, ze)),
        ("Leptón y umbrales", sigma, t, (pm >= .2, pe >= .1), (zm, ze)),
        ("Leptón de alto p", sigma, t, (pm >= 1.4, pe >= 1.33), (zm, ze)),
    ]
    for escala in (.75, 1.25):
        (_, cm, _), (_, ce, _) = respuesta(m, semilla_angulo, escala=escala)
        casos.append((f"Ángulo x {escala}", sigma, t, (1, 1), (cm, ce)))
    salida, contrastes = [], []
    canales = [("mutau", 1.), ("mue", 1.), ("mue", mezcla_e)]
    for canal, amplitud in canales:
        for nombre, sig, prob, factores, direcciones in casos:
            ponderada = tuple(s*f for s, f in zip(sig, factores))
            base = pesos(m.tipo, ponderada, 0., "sin")
            osc = pesos(m.tipo, ponderada, prob*amplitud, canal)
            v, inf = estimar(base, osc, *direcciones, influencias=True)
            if nombre == "Referencia":
                v0, inf0 = v.copy(), inf
            for k in ("R", "A_mu", "A_e"):
                v["delta_"+k] = v[k]-v0[k]
                v["se_delta_"+k] = error_mc(inf[k]-inf0[k])
            salida.append(dict(canal=canal, mezcla=amplitud, caso=nombre, **v))
            if canal == "mue" and amplitud == mezcla_e:
                # Formar la diferencia dentro de cada sorteo evita sumar en
                # cuadratura dos estimaciones que usan los mismos neutrinos.
                tau = pesos(m.tipo, ponderada, prob, "mutau")
                vt, it = estimar(base, tau, *direcciones, influencias=True)
                datos = {"caso": nombre}
                for k in ("R", "A_mu", "A_e"):
                    datos[k] = v[k]-vt[k]
                    datos["se_"+k] = error_mc(inf[k]-it[k])
                contrastes.append(datos)
    return salida, contrastes


def por_momento(m, muon, w_mu):
    """En cada bin se mantienen pesos y eventos al cambiar de dirección."""
    p, z, alfa = muon
    mediciones = np.genfromtxt(DATOS / "figure1_fc_mu.csv", delimiter=",", names=True)
    filas = []
    for lo, hi, centro, observado, stat in mediciones:
        sel = (p >= lo) & (p < hi)
        w = w_mu[sel]
        a, di = asimetria(w, m.z[sel])
        b, dj = asimetria(w, z[sel])
        filas.append(dict(p_min=lo, p_max=hi, p=centro, A_nu=a, A_mu=b,
                          se_nu=error_mc(di), se_mu=error_mc(dj), delta=b-a,
                          se_delta=error_mc(dj-di), angulo_deg=np.average(alfa[sel], weights=w),
                          A_FC_fig1=observado, stat_FC_fig1=stat))
    return filas



