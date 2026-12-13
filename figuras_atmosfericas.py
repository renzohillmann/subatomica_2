"""Figuras del cuaderno y exportación de las series utilizadas en Beamer."""
from pathlib import Path
import csv

import numpy as np
import matplotlib.pyplot as plt

from mc_atmosferico import DATOS, DM2, secciones

CARPETA = DATOS.parent / "results" / "atmosfericos"
FIGURAS = DATOS.parent / "SuperK_1998" / "figuras"
TINTA, VERDE, COBRE, GRIS = "#142D40", "#007F83", "#B14E1B", "#506C82"
ETIQ = (r"$\nu_\mu$", r"$\bar\nu_\mu$", r"$\nu_e$", r"$\bar\nu_e$")
MARCAS = {"sin": ("Sin oscilación", GRIS, "--"),
          "mutau": (r"$\nu_\mu\leftrightarrow\nu_\tau$", VERDE, "-"),
          "mue": (r"$\nu_\mu\leftrightarrow\nu_e$", COBRE, "-.")}


def guardar(nombre, filas):
    CARPETA.mkdir(parents=True, exist_ok=True)
    with (CARPETA / f"{nombre}.csv").open("w", encoding="utf-8", newline="") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        writer.writeheader()
        writer.writerows(filas)


def estilo():
    plt.rcParams.update({"figure.dpi": 105, "font.size": 12, "text.color": TINTA,
                         "axes.labelcolor": TINTA, "axes.edgecolor": GRIS,
                         "axes.titleweight": "bold", "axes.titlesize": 13,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "xtick.color": TINTA, "ytick.color": TINTA, "legend.frameon": False,
                         "grid.color": "#D7E2E6", "axes.axisbelow": True,
                         "lines.linewidth": 2.3})


def mostrar(fig, nombre, beamer=False):
    CARPETA.mkdir(parents=True, exist_ok=True)
    fig.savefig(CARPETA / f"{nombre}.png", dpi=165, bbox_inches="tight")
    if beamer and FIGURAS.is_dir():
        fig.savefig(FIGURAS / f"mc_{nombre}.png", dpi=250, bbox_inches="tight", pad_inches=.04)
    plt.show()
    plt.close(fig)


def muestreo(m, f, base):
    fig, ax = plt.subplots(1, 3, figsize=(12.4, 3.55), layout="constrained")
    for w, nombre, c in [(np.ones_like(m.E), "Incidentes", GRIS),
                         (base[0]+base[1], "Interacciones", VERDE)]:
        y = np.histogram(m.E, f.bordes, weights=w)[0]
        ax[0].stairs(100*y/y.sum(), f.bordes, label=nombre, color=c, lw=2.2)
    ax[0].set(xscale="log", xlabel=r"$E_\nu$ (GeV)", ylabel="Fracción por intervalo (%)",
              xlim=(.1, 10))
    ax[0].legend(fontsize=10)
    bins = np.linspace(-1, 1, 21)
    ax[1].stairs(100*np.histogram(m.z, bins)[0]/len(m.E), bins, color=VERDE, lw=2.5)
    ax[1].plot((bins[1:]+bins[:-1])/2, 100*f.probabilidades.sum(axis=(1, 2))[::-1],
               "o", color=COBRE, ms=3.8, label="Honda")
    ax[1].set(xlabel=r"$z_\nu=\cos\Theta_\nu$", ylim=(0, 9), xlim=(-1, 1), ylabel="Incidentes (%)")
    ax[1].legend(loc="lower right")
    alturas = 100*np.bincount(m.tipo)/len(m.E)
    ax[2].bar(ETIQ, alturas, color=[VERDE, VERDE, GRIS, GRIS], width=.68)
    for i, a in enumerate(alturas):
        ax[2].text(i, a+.8, f"{a:.2f}%", ha="center", fontsize=11)
    ax[2].set(ylim=(0, 40), ylabel="Incidentes (%)", xlabel="Especie inicial")
    for a in ax:
        a.grid(axis="y")
    mostrar(fig, "muestreo", True)


def geometria_secciones(m, h, distancia):
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 3.8), layout="constrained")
    z = np.linspace(-1, 1, 1001)
    ax[0].scatter(m.z[::60], distancia(m.z[::60], h[::60]), s=.6, color=VERDE,
                  alpha=.25, rasterized=True)
    ax[0].plot(z, distancia(z), color=COBRE, label="15 km")
    ax[0].set(yscale="log", xlabel=r"$\cos\Theta_\nu$", ylabel="Trayectoria (km)",
              title="Alturas HKKM y altura fija")
    ax[0].legend()
    for modelo, estilo_linea in [("RFG_LS", "-"), ("LFG_NAV", "--")]:
        e, s = secciones(modelo)
        for k, c in [(0, VERDE), (1, COBRE)]:
            ax[1].plot(e, s[k], ls=estilo_linea, color=c, lw=2,
                       label=ETIQ[k]+"  "+modelo.replace("_", "-"))
    ax[1].set(xlabel=r"$E_\nu$ (GeV)", ylabel=r"$\sigma_{\mathrm{H_2O}}$ ($10^{-38}$ cm$^2$)",
              title="Corriente cargada en agua", xscale="log", yscale="log", ylim=(.04, 200))
    ax[1].legend(fontsize=10)
    for a in ax:
        a.grid()
    mostrar(fig, "geometria_secciones")


def formas(m, le, pesos):
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 3.8), sharey=True, layout="constrained")
    bins = np.linspace(-1, 1, 6)
    filas = []
    for j, a in enumerate(ax):
        for canal, (label, c, ls) in MARCAS.items():
            w = pesos[canal][j]
            y = np.histogram(m.z, bins, weights=w)[0] / pesos["sin"][j].sum()
            a.stairs(100*y, bins, color=c, ls=ls, label=label, lw=2.6, baseline=None)
            for lo, hi, val in zip(bins[:-1], bins[1:], y):
                filas.append(dict(sabor=("mu", "e")[j], canal=canal, z_min=lo, z_max=hi,
                                  fraccion_del_total_sin_osc=val))
        a.set(title=("Muónicos", "Electrónicos")[j], xlabel=r"$\cos\Theta_\nu$",
              ylim=(0, 43), xlim=(-1, 1), xticks=bins)
        a.grid(axis="y")
    ax[0].legend(ncol=3, fontsize=10.5, loc="upper center")
    ax[0].set_ylabel("Fracción del total sin osc. (%)")
    guardar("cenit", filas)
    mostrar(fig, "cenit", True)

    fig, a = plt.subplots(figsize=(7.4, 3.8), layout="constrained")
    bins = np.logspace(0, 5.25, 22)
    x = np.sqrt(bins[1:]*bins[:-1])
    for j, nombre, c in [(0, "Muónicos", VERDE), (1, "Electrónicos", COBRE)]:
        den = np.histogram(le, bins, weights=pesos["sin"][j])[0]
        num = np.histogram(le, bins, weights=pesos["mutau"][j])[0]
        q = np.divide(num, den, out=np.full_like(num, np.nan), where=den > 0)
        a.plot(x, q, "o-", color=c, ms=4, label=nombre)
    a.axhline(.5, ls=":", color=GRIS, lw=1.5)
    a.set(xscale="log", xlabel=r"$L/E_\nu$ verdadero (km/GeV)", ylabel=r"$Q_\alpha$ por intervalo",
          ylim=(0, 1.17))
    a.grid()
    a.legend(ncol=2, loc="lower left", fontsize=10)
    mostrar(fig, "trayectoria", True)


def precision(resumen):
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
    for a, k, nombre in zip(ax, ("R", "A_mu"), (r"$R$", r"$A_\mu$")):
        grupo = [r for r in resumen if r["observable"] == k]
        n, sd, se = (np.array([r[key] for r in grupo]) for key in ("N", "sd", "se_medio"))
        a.loglog(n, se[0]*np.sqrt(n[0]/n), "--", color=GRIS, label=r"$1/\sqrt{N}$")
        a.loglog(n, sd, "o-", ms=7, color=VERDE, label="Dispersión entre semillas")
        a.loglog(n, se, "s", ms=6, color=COBRE, label="Error MC medio")
        a.set(xlabel="Neutrinos por réplica", title=nombre)
        a.grid()
    ax[0].set_ylabel("Desviación estándar")
    ax[1].legend(fontsize=9.5)
    mostrar(fig, "convergencia", True)


def mapas(dm, amp, grid, canal):
    fig, ax = plt.subplots(1, 2, figsize=(11.3, 4), layout="constrained")
    for a, k, nombre in zip(ax, ("R", "A_mu"), (r"$R$", r"$A_\mu$")):
        v = grid[k]
        escala = a.pcolormesh(dm*1e3, amp, v, shading="nearest", cmap="viridis",
                              rasterized=True)
        cs = a.contour(dm*1e3, amp, v, colors="white", linewidths=.85, alpha=.9,
                       levels=np.linspace(v.min(), v.max(), 6)[1:-1])
        a.clabel(cs, inline=True, fontsize=10, fmt="%.2f")
        a.scatter([1e3*DM2], [1.], marker="*", c="white", edgecolor=TINTA, s=180,
                  clip_on=False, zorder=4)
        a.set(xlabel=r"$\Delta m^2$ ($10^{-3}$ eV$^2$)", ylabel=r"$\sin^2(2\theta)$",
              title=nombre, ylim=(0, 1), xlim=(dm.min()*1e3, dm.max()*1e3))
        fig.colorbar(escala, ax=a, pad=.02)
    mostrar(fig, f"mapas_{canal}", canal=="mutau")


def angular(filas):
    fig, a = plt.subplots(figsize=(7.6, 4.25), layout="constrained")
    x = np.arange(len(filas))
    for k, se, etiqueta, color, marker, desplazamiento in (
            ("A_nu", "se_nu", "Dirección del neutrino", GRIS, "s", -.065),
            ("A_mu", "se_mu", "Dirección del muón", VERDE, "o", .065)):
        a.errorbar(x+desplazamiento, [r[k] for r in filas], yerr=[r[se] for r in filas],
                   marker=marker, color=color, label=etiqueta, capsize=4, lw=2, ms=7)
    a.axhline(0, lw=1, color=GRIS)
    a.grid(axis="y")
    a.set(xticks=x, xticklabels=[f"{r['p_min']:g}–{r['p_max']:g}" for r in filas],
          xlabel=r"Intervalo de $p_\mu$ (GeV/$c$)", ylabel=r"$A_\mu$ simulado",
          ylim=(-.41, .035))
    a.tick_params(axis="x", labelsize=10)
    a.legend(loc="upper right", fontsize=10.5, frameon=True, framealpha=1.,
             edgecolor="none", facecolor="white")
    mostrar(fig, "angular", True)

