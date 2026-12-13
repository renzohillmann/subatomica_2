# Fuentes y créditos

## Artículo principal

Y. Fukuda et al. (Super-Kamiokande Collaboration), “Evidence for Oscillation of
Atmospheric Neutrinos”, Physical Review Letters **81**, 1562–1567 (1998).

- DOI: https://doi.org/10.1103/PhysRevLett.81.1562
- Preprint: https://arxiv.org/abs/hep-ex/9807003
- Fuente de las figuras: `fukuda_evidence_for_atmospheric_neutrinos.pdf` proporcionado en el proyecto.
- Figura 1: asimetría según el momento, p.1564, diapositivas 18 y 19.
- Figura 2: regiones permitidas, p.1566, referencia del ajuste.
- Figura 3: distribuciones cenitales, p.1566, diapositiva 23.
- Figura 4: cociente datos/MC frente a L/E reconstruido, p.1567, diapositiva 24.

Las figuras conservan sus ejes y símbolos originales. Se ha separado únicamente
el área de la figura del resto de la página, sin redibujar o modificar los datos.
No se incluye el artículo completo en el proyecto.

## Referencias para la teoría

- Mark Thomson, *Modern Particle Physics*, Cambridge University Press (2013),
  §§13.3–13.6. Para la derivación de dos sabores: §13.4, pp.338–341.
  Se utiliza su convención de matriz de rotación, adaptando los sabores al canal
  efectivo muón–tau. Los índices 1 y 2 del modelo efectivo no identifican
  específicamente la pareja solar del modelo de tres sabores.
- David Griffiths, *Introduction to Elementary Particles*, segunda edición,
  Wiley-VCH (2008), capítulo 11, como lectura complementaria sobre oscilaciones.

## Fotografías del detector

Titular y crédito: **Kamioka Observatory, ICRR (Institute for Cosmic Ray Research),
The University of Tokyo**.

Galería oficial:
https://www-sk.icrr.u-tokyo.ac.jp/en/sk/experience/gallery/

1. `superk_pmts.jpg`, portada: No.4, “Checking PMTs”, serie de construcción
   de Super-Kamiokande 1993–1996.
   https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/experience/gallery/img/photo/pr_photo_04.jpg
2. `superk_1996.jpg`, diapositiva 7: No.1, “Water-filling (Jan. 1996)”.
   https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/experience/gallery/img/photo/pr_photo_01.jpg

Se incluyen las fotografías completas, sin eliminar su crédito original.
Corresponden a **Super-Kamiokande**, el experimento de este artículo, y no al
precursor Kamiokande. No se atribuyen a 1998 fotografías de reformas recientes.
Las condiciones de reutilización del observatorio figuran al final de la galería
oficial, en “Terms of Use”. Las imágenes no se redistribuyen bajo una licencia
libre propia del proyecto.

Descripción oficial del mecanismo de detección:
https://www-sk.icrr.u-tokyo.ac.jp/en/sk/about/detector/

Las cifras de masa de agua, volumen fiducial y fotomultiplicadores de las
diapositivas proceden del artículo de 1998. La web moderna describe otras
configuraciones y no se utilizó para reemplazar los valores históricos.

## Elaboraciones propias

- Ecuaciones y derivación: reproducción pedagógica de la teoría de dos sabores.
- Cadena atmosférica, anillos y geometría de la Tierra: esquemas en TikZ.
- La fórmula geométrica de L usa una altura fija y un detector en la superficie.
  El MC original utiliza distribuciones de alturas y reconstrucción del detector.
- Gráfica de supervivencia: evaluación analítica de la fórmula con factor 1.27,
  consistente con la ecuación (1) del artículo.
- R sub-GeV = (1158/1231)/(1573.6/1049.1) = 0.6271523394.
- R multi-GeV FC+PC = ((230+301)/290)/((295.7+371.6)/236.0) = 0.6475710144.
- A = −0.296 ± 0.048 ± 0.010 es el valor publicado para muónicos multi-GeV
  FC+PC. No se presenta como una reconstrucción propia de conteos U y D.

La figura 4 de 1998 muestra el déficit a L/E grande y su suavizado experimental.
No se afirma que ese artículo resolviera el primer mínimo de oscilación.
La conclusión sobre masas es condicional a la interpretación de oscilaciones.
La muestra no distinguía la conversión a tau de la conversión a estéril.

## Simulación del grupo, diapositivas 25–36

- [Honda et al. (2015)](https://doi.org/10.1103/PhysRevD.92.023004). HKKM2014 para Kamioka, promedio anual y azimutal. [Tablas de flujo](http://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/index.html) y [alturas de producción](http://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/index-height.html).
- [B. Zhou y J. F. Beacom (2024)](https://doi.org/10.1103/PhysRevD.109.103003), figura 3 en la diapositiva 27. Artículo y figura bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). El grupo extrajo los trazos RFG-LS y LFG-NAV de la [página 7](https://scoap3-prod-backend.s3.cern.ch/media/files/85096/10.1103/PhysRevD.109.103003.pdf#page=7) y sumó las contribuciones de un O y dos H.
- [Fukuda et al. (1998)](https://arxiv.org/pdf/hep-ex/9807003), tabla I, figuras 1 y 4 y pp. 4–5. Los ángulos medios de 55° y 20° proceden del texto. El grupo eligió la distribución de ángulos y la fracción de energía del leptón como aproximaciones cinemáticas.
- Cálculo propio en subatomica_montecarlo.ipynb. La referencia usa semilla 42, un millón de sorteos y la dirección del neutrino. Las tablas de validación y los escenarios están en results/atmosfericos del paquete de estudio. Los errores de las diferencias son pareados. Los valores históricos de χ² y las incertidumbres experimentales proceden del artículo.
