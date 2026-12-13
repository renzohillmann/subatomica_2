"""Gráfica analítica y comprobación de R a partir de la tabla I de Fukuda (1998).

Ejecutar desde cualquier directorio: python calculos/generar_grafica.py
Dependencias: numpy y matplotlib. No se necesitan para compilar en Overleaf.
Esta gráfica NO es una simulación del detector ni un ajuste a sus datos.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans"],
    "font.size": 14, "axes.labelsize": 15, "legend.fontsize": 11.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#667681", "axes.labelcolor": "#142D40",
    "xtick.color": "#485E6C", "ytick.color": "#485E6C",
    "pdf.fonttype": 42,
})

def survival(x, amplitude=1., dm2=2.2e-3):
    return 1. - amplitude * np.sin(1.27 * dm2 * np.asarray(x))**2

x = np.linspace(0, 1600, 2001)
fig, ax = plt.subplots(figsize=(7.6, 3.50), layout="constrained")
ax.plot(x, survival(x), color="#007F83", lw=2.7,
        label=r"$\sin^2(2\theta)=1$, $\Delta m^2=2.2\times10^{-3}$ eV$^2$")
ax.plot(x, survival(x, .6), color="#CA742E", lw=2.0, ls="--",
        label=r"$\sin^2(2\theta)=0.6$, mismo $\Delta m^2$")
ax.plot(x, survival(x, 1., 4.4e-3), color="#738799", lw=1.7, ls=":",
        label=r"$\sin^2(2\theta)=1$, doble $\Delta m^2$")
ax.set(xlim=(0,1600), ylim=(-.04,1.06), xlabel=r"$L/E_\nu$ (km/GeV)",
       ylabel=r"$P_{\mu\mu}$", xticks=[0,400,800,1200,1600], yticks=[0,.5,1])
ax.grid(alpha=.15)
ax.legend(loc="upper center", bbox_to_anchor=(.5,1.43), frameon=False)
fig.savefig(ROOT / "figuras" / "supervivencia.pdf", bbox_inches="tight")
fig.savefig(ROOT / "figuras" / "supervivencia.png", dpi=180, bbox_inches="tight")

R_sub = (1158/1231)/(1573.6/1049.1)
R_multi = ((230+301)/290)/((295.7+371.6)/236.0)
first_min = np.pi/(2*1.27*2.2e-3)
assert np.all((survival(x) >= -1e-12) & (survival(x) <= 1+1e-12))
assert np.isclose(survival(0), 1)
assert abs(survival(first_min)) < 1e-12
assert round(R_sub,2) == .63 and round(R_multi,2) == .65
results = {"R_sub_GeV":R_sub,"R_multi_GeV_FC_PC":R_multi,
           "primer_minimo_km_por_GeV":first_min,
           "A_mu_multi_GeV_publicado":-.296,
           "A_error_estadistico_publicado":.048,
           "A_error_sistematico_publicado":.01,
           "nota":"R recalculado con tabla I. A transcrito del artículo, no recalculado sin conteos U,D."}
(ROOT/"calculos"/"resultados.json").write_text(json.dumps(results,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(results,ensure_ascii=False,indent=2))
