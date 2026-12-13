# Super-Kamiokande 1998 y simulación de neutrinos atmosféricos

## Importar a Overleaf

1. En Overleaf, elegir **New Project > Upload Project** y seleccionar el ZIP.
2. Abrir `main.tex` como documento principal.
3. Elegir **pdfLaTeX** como compilador y pulsar **Recompile**.

La presentación contiene **36 diapositivas** en formato panorámico 16:9. Los archivos de la carpeta bastan para compilarla sin conexión, sin ejecutar Python ni BibTeX y sin activar shell-escape. En local, compilar con pdfLaTeX hasta que se estabilicen las referencias y las posiciones de TikZ.

## Estructura

| Diapositivas | Contenido |
|---|---|
| 1–6 | Fundamentos de la oscilación |
| 7–12 | Detector, trayectorias y reconstrucción |
| 13–24 | Datos de 1998 y ajuste de hipótesis |
| 25–30 | Simulación del grupo, flujo, secciones eficaces y observables |
| 31–33 | Validación, mapas y dos canales con el mismo R |
| 34–36 | Dispersión angular, sensibilidad y límites experimentales |

El PDF normal oculta las notas. Para ensayar, cambiar en el preámbulo de main.tex la opción `\setbeameroption{hide notes}` por `\setbeameroption{show notes on second screen=right}`. Volver a ocultarlas para proyectar.

## Contenido editable

- `simulacion.tex`: tablas, ecuaciones y notas de exposición del bloque del grupo.
- `main.tex`: texto, ecuaciones, geometría terrestre, cadena de desintegraciones
  y esquema de anillos en LaTeX/TikZ.
- `figuras/fig1_asimetria.pdf` a `figuras/fig4_LE.pdf`: recortes vectoriales
  de las cuatro figuras del PDF del artículo proporcionado.
- `figuras/superk_pmts.jpg` y `figuras/superk_1996.jpg`: fotografías oficiales.
- `figuras/supervivencia.pdf`: gráfica analítica de dos sabores.
- `calculos/generar_grafica.py`: código opcional para regenerar la gráfica
  y verificar el doble cociente R de la tabla I.
- `calculos/resultados.json`: valores numéricos calculados.
- `FUENTES.md` y `referencias.bib`: procedencia de los resultados y las imágenes.

Las figuras con prefijo mc_ proceden del cuaderno subatomica_montecarlo.ipynb del proyecto de física. Las tablas y el texto de la exposición corresponden a la ejecución de referencia. La carpeta de Overleaf contiene las gráficas para que compile por sí sola. El paquete de estudio incluye las entradas, el código y las salidas numéricas.

El programa calculos/generar_grafica.py calcula el doble cociente de la tabla I y dibuja una probabilidad ideal. El análisis de las diapositivas 25–36 se ejecuta desde el cuaderno del grupo.

Las fotografías conservan su crédito original. Los derechos de los recursos
de terceros permanecen con sus titulares. Véase `FUENTES.md`.
