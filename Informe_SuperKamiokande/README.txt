OSCILACIONES DE NEUTRINOS ATMOSFÉRICOS EN SUPER-KAMIOKANDE

Importación
-----------
Subir el ZIP con «New Project > Upload Project» en Overleaf.
El archivo principal es main.tex. Usar pdfLaTeX.
Overleaf ejecuta BibTeX para incorporar las entradas de biblio.bib.
Todas las figuras ya están incluidas. La compilación no requiere Python.
Para compilar localmente, ejecutar desde la carpeta de main.tex

    pdflatex main.tex
    bibtex main
    pdflatex main.tex
    pdflatex main.tex

Contenido
---------
Preamble/ contiene la portada y el formato institucional.
secciones/analisis-datos.tex desarrolla el análisis publicado en 1998.
secciones/simulacion.tex describe el cálculo del grupo y sus límites.
secciones/comparacion.tex compara las dos hipótesis a igual doble cociente
y presenta las pruebas de sensibilidad del modelo angular.
secciones/errores.tex explica los errores de Monte Carlo del apéndice A.
figuras/ e images/ contienen las figuras y el logotipo del informe.

Cómo comprobar los resultados
-----------------------------
En una copia local descomprimida, abrir una terminal en la carpeta de
main.tex y ejecutar uno de los dos comandos. El segundo incluye las
60 réplicas de la prueba de convergencia. Se verificó el cálculo con
Python 3.13.18 y NumPy 2.5.5.

    python calculo/verificar.py
    python calculo/verificar.py --replicas

El programa imprime la cuadratura, las asimetrías, los errores de
muestreo y las cinco variantes cinemáticas de las tablas 5 a 7.
El valor común de R se impone en la integral. En la muestra finita puede
haber una pequeña diferencia entre los valores de R de los dos canales.
Las semillas son 42 para la muestra de neutrinos, 129 para la cinemática
del leptón y 20261211 para generar las semillas de las réplicas.

El ZIP incluye mc_atmosferico.py, neutrino_model.py y las dos entradas
necesarias dentro de calculo/. En el repositorio, verificar.py utiliza
los mismos módulos y las tablas de la raíz del proyecto. Una vez
instalado NumPy, el programa funciona sin conexión.

Procedencia de los datos
------------------------
kam-ally-20-01-mtn-solmin.d.gz
Flujo HKKM2014 de Honda y colaboradores para Kamioka, con montaña y
mínimo solar, promedio anual y azimutal. Sección 2.1.b del catálogo.
https://doi.org/10.1103/PhysRevD.92.023004
http://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/index.html

secciones_eficaces_RFG_LS.csv
Digitalización del grupo de las curvas discontinuas RFG-LS de la
figura 3 de Zhou y Beacom (2024). Interpolamos en 401 energías y
sumamos O + 2H para el agua. La figura se publicó bajo CC BY 4.0.
https://doi.org/10.1103/PhysRevD.109.103003
https://creativecommons.org/licenses/by/4.0/
