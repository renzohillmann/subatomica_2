"""Reproduce los controles de las diapositivas sin modificar el cuaderno ni sus CSV."""
from pathlib import Path
import csv
import hashlib
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import mc_atmosferico as mc

TAB = ROOT / "results" / "atmosfericos"

def tabla(nombre):
    with (TAB / (nombre + ".csv")).open(encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))

def comparar(valores, fila):
    for k,v in valores.items():
        if k in fila and not isinstance(v, str):
            np.testing.assert_allclose(v,float(fila[k]),atol=2e-12,rtol=2e-11,err_msg=k)

def main():
    archivo = ROOT / "data" / "kam-ally-20-01-mtn-solmin.d.gz"
    assert hashlib.sha256(archivo.read_bytes()).hexdigest() == (
        "f165c9d9a3a6d91e0e17498a27f88ec897c4e0a51d2f718a005f17fa2ed52dd6")
    f=mc.leer_flujo()
    assert f.phi.shape==(20,41,4)
    np.testing.assert_allclose(f.phi[0,0],[4232.3,4255.9,2022.3,2080.7])
    for modelo in ["RFG_LS","LFG_NAV"]:
        e, sigma = mc.secciones(modelo)
        assert sigma.shape==(4,401)
    d=mc.integrar(orden=(6,64))
    refinada=mc.integrar(orden=(8,96))
    for fila in tabla("integral"):
        c=fila["canal"]
        comparar(mc.prediccion(d,c),fila)
        comparar(mc.prediccion(refinada,c),fila)
    s=mc.igualar_r(d)
    for fila in tabla("igual_R"):
        a=1 if fila["canal"]=="mutau" else s
        comparar(dict(mezcla=a,**mc.prediccion(d,fila["canal"],a)),fila)
    print(f"Amplitud mu-e = {s:.8f}, R = {mc.prediccion(d,'mue',s)['R']:.8f}")
    m=mc.generar(1_000_000,42)
    secciones=mc.sigma_final(m)
    t=mc.transicion(mc.distancia(m.z)/m.E)
    base=mc.pesos(m.tipo,secciones,0,"sin")
    for fila in tabla("hipotesis"):
        pesos=mc.pesos(m.tipo,secciones,t,fila["canal"])
        comparar(mc.estimar(base,pesos,m.z),fila)
    leptones=tuple(mc.respuesta(m,129))
    w=mc.pesos(m.tipo,secciones,t,"mutau")
    for nuevo,viejo in zip(mc.por_momento(m,leptones[0],w[0]),tabla("momento"),strict=True):
        comparar(nuevo,viejo)
    variaciones, contrastes = mc.comparar_supuestos(m,secciones,t,mc.alturas_honda(m,601),leptones,s)
    for grupo,nombre in [(variaciones,"escenarios"),(contrastes,"contrastes")]:
        for nuevo,viejo in zip(grupo,tabla(nombre),strict=True):
            assert nuevo["caso"]==viejo["caso"]
            comparar(nuevo,viejo)
    print("Contraste electrónico por dirección (neutrino, leptón):",
          contrastes[0]["A_e"],contrastes[6]["A_e"])
    replicas,resumen=mc.convergencia(mc.prediccion(d,'mutau'))
    for datos,nombre in [(replicas,'replicas'),(resumen,'convergencia')]:
        for nuevo,viejo in zip(datos,tabla(nombre),strict=True):
            comparar(nuevo,viejo)
    print("Coinciden los datos de partida, las integrales, la muestra, los escenarios y las 60 réplicas.")

if __name__=="__main__":
    main()
