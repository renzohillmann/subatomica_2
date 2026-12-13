"""Digitaliza la figura 3 del PDF publicado. Uso opcional, las tablas ya se incluyen.

python data/digitalizar_secciones.py ruta/al/articulo.pdf
Fuente CC BY 4.0: https://scoap3-prod-backend.s3.cern.ch/media/files/85096/10.1103/PhysRevD.109.103003.pdf
La transformación logarítmica usa los marcos de los dos paneles. La mesa de
trabajo del PDF tiene segmentos que continúan más allá de los ejes.
"""
from pathlib import Path
import hashlib
import argparse

import numpy as np
import pymupdf


def vertices(trazo):
    """Convierte las pocas curvas cúbicas del modelo LFG en segmentos cortos."""
    puntos = [trazo[0][1]]
    for tipo, *p in trazo:
        if tipo == "l":
            puntos.append(p[-1])
        elif tipo == "c":
            t = np.linspace(0, 1, 33)[1:, None]
            b = np.hstack(((1-t)**3, 3*t*(1-t)**2, 3*t**2*(1-t), t**3))
            puntos.extend(b @ np.array(p))
        else:
            raise ValueError(f"Trazo inesperado {tipo}")
    return np.array(puntos).T


def digitalizar(pdf, destino):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != (
        "14ddb72d94e18b8836871f34078f2f6328d7750890a5b8bd3c337d301916a466"
    ):
        raise ValueError("Se requiere la versión publicada por APS que aloja SCOAP³.")
    with pymupdf.open(pdf) as articulo:
        dibujo = articulo[6].get_drawings()
    log_e = np.linspace(-1., 1., 401)
    # Negro y rojo: O para neutrino y antineutrino. Azul y verde: H.
    # Se excluye el trazo punteado 664, el subcanal cuasielástico.
    trazos = {
        "RFG_LS": ((668, 667, 670, 669), (960, 959, 962, 961)),
        "LFG_NAV": ((663, 662, 666, 665), (956, 955, 958, 957)),
    }
    for modelo, paneles in trazos.items():
        tabla = {"E_GeV": 10**log_e}
        for sabor, ids, marco, inicio in zip(("mu", "e"), paneles, (671, 963), (-1, -2)):
            izq = dibujo[marco]["rect"]
            base = dibujo[marco+2]["rect"]
            for idx, blanco, signo in zip(ids, ("O","O","H","H"), ("nu","nubar")*2):
                linea = dibujo[idx]
                if ("2.862" in linea["dashes"]) != (modelo == "RFG_LS"):
                    raise ValueError("El estilo de la curva no corresponde al modelo.")
                x, y = vertices(linea["items"])
                lx = inicio + (1-inicio) * (x-base.x0) / base.width
                ly = -41 + 5 * (base.y0-y) / izq.height
                if np.any(np.diff(lx) < 0) or lx[-1] < 1:
                    raise ValueError("Rango o dirección de curva inesperado.")
                tabla[f"{signo}_{sabor}_{blanco}_cm2"] = 10**np.interp(log_e, lx, ly, left=-np.inf)
            for signo in ("nu", "nubar"):
                k = f"{signo}_{sabor}_"
                tabla[k+"H2O_cm2"] = tabla[k+"O_cm2"] + 2*tabla[k+"H_cm2"]
        np.savetxt(destino / f"secciones_eficaces_{modelo}.csv",
                   np.column_stack(list(tabla.values())), delimiter=",", fmt="%.14g",
                   header=",".join(tabla), comments="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    digitalizar(parser.parse_args().pdf, Path(__file__).parent)

