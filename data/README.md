# Datos del estudio atmosférico

## Flujo y alturas de producción

[Honda et al., Phys. Rev. D 92, 023004 (2015)](https://doi.org/10.1103/PhysRevD.92.023004). Tablas HKKM2014, promedio anual y azimutal en Kamioka. Los enlaces del catálogo ICRR usan HTTP. Los archivos locales permiten ejecutar los análisis sin red.

- [Flujo con montaña, sección 2.1.b](http://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/index.html). Los archivos `kam-ally-20-01-mtn-solmin.d.gz` y `kam-ally-20-01-mtn-solmax.d.gz` dan el flujo en m⁻² s⁻¹ sr⁻¹ GeV⁻¹ para las cuatro especies. El estudio conserva las 41 energías entre 0.1 y 10 GeV de las 101 disponibles. Las bandas del coseno van de las llegadas descendentes a las ascendentes.
- [Distribuciones de altura, sección 2.1](http://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/index-height.html). Los cuatro archivos `kam-ally-aa-*.d.gz` corresponden a numu, numubar, nue y nuebar. El [formato de origen](readme-height.txt) define cuantiles condicionales por banda y energía. Convertimos metros a km y limitamos las colas a los cuantiles 0.01 y 0.99.

Los valores del primer intervalo y los conteos por especie con la semilla 42 comprueban la correspondencia con las salidas guardadas del cuaderno original. El mínimo solar fija el muestreo. Para explorar el máximo solar reponderamos cada evento por la razón entre los flujos de la misma especie y celda.

## Secciones eficaces

B. Zhou y J. F. Beacom, [Phys. Rev. D 109, 103003 (2024)](https://doi.org/10.1103/PhysRevD.109.103003), pp. 4 y 7, figura 3. Curvas publicadas bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Los CSV son digitalizaciones propias de las curvas de GENIE 3.02.02. El archivo cargado en Colab no acompañaba al cuaderno.

| Tabla | Configuración | Trazo |
|---|---|---|
| `secciones_eficaces_RFG_LS.csv` | G18_02a_00_000 | Discontinuo |
| `secciones_eficaces_LFG_NAV.csv` | G18_10a_02_11b | Continuo |

Distinguimos ν y anti-ν y los blancos O y H. La columna H2O vale O + 2H, en cm² por molécula. La curva punteada de dispersión cuasielástica es parte de la inclusiva y no se suma de nuevo. Calibramos los dos paneles de forma independiente. El muónico cubre 0.1–10 GeV y el electrónico 0.01–10 GeV, ambos con eje vertical de 10⁻⁴¹ a 10⁻³⁶ cm². Usamos las coordenadas vectoriales de las trayectorias, incluidos los segmentos de los trazos que cruzan el marco. Antes del primer punto de un trazo la sección se toma nula. Los 401 nodos comunes tienen separación de 0.005 en log₁₀(E/GeV). Las cifras guardadas evitan el redondeo intermedio y no reflejan la precisión física de la figura.

Para regenerar solo los CSV, guardar el [PDF de SCOAP³](https://scoap3-prod-backend.s3.cern.ch/media/files/85096/10.1103/PhysRevD.109.103003.pdf) e instalar PyMuPDF en el entorno de Python. Se verificó con la versión 2.2. El script comprueba el SHA-256 del PDF antes de interpretar las rutas de dibujo.

```powershell
.\.venv\Scripts\python.exe data\digitalizar_secciones.py ruta\al\articulo.pdf
```

## Mediciones

El [artículo de Fukuda et al.](fukuda_evidence_for_atmospheric_neutrinos.pdf) es la versión de nueve páginas usada para extraer las figuras de la presentación. Los recortes se pueden regenerar siguiendo la [guía de fuentes](../SuperK_1998/FUENTES.md).

Las dos tablas `figure*.csv` del proyecto digitalizan las figuras 1 y 3 de [Fukuda et al. (1998)](https://arxiv.org/pdf/hep-ex/9807003). El cuaderno utiliza los bordes aproximados de momento de la figura 1 y guarda los puntos FC en columnas separadas. No usa las mediciones para ajustar las predicciones. La tabla de la figura 3 corresponde al ejercicio auxiliar de la raíz del proyecto.

