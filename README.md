# Oscilaciones de neutrinos atmosféricos en Super-Kamiokande

Trabajo de Introducción a la Física Subatómica, Universidad Nacional de Colombia, diciembre de 2026.

A partir del [artículo de Fukuda et al. (1998)](data/fukuda_evidence_for_atmospheric_neutrinos.pdf) estudiamos una pregunta. **Si dos hipótesis de oscilación dan el mismo doble cociente, ¿predicen las mismas asimetrías entre eventos ascendentes y descendentes?** La simulación compara los canales μ↔τ y μ↔e en vacío. El ajuste experimental corresponde a la colaboración Super-Kamiokande.

## Entrega final

| Documento | Contenido | Fuente editable |
|---|---|---|
| [Diapositivas para proyectar](output/pdf/Aula_22.pdf) | 22 diapositivas para 19 minutos | [charla.tex](SuperK_1998/charla.tex) |
| [Presentación con anexos](output/pdf/Aula_22_con_anexos.pdf) | Las 22 diapositivas, un índice interactivo y 24 anexos | [main.tex](SuperK_1998/main.tex) |
| [Guion oral](output/pdf/Guion_19min.pdf) | 6 páginas, dos por integrante | [guion.tex](SuperK_1998/guion.tex) |
| [Fichas de apoyo](output/pdf/Fichas_19min.pdf) | 3 páginas con tiempos y recordatorios | [fichas.tex](SuperK_1998/fichas.tex) |
| [Trabajo escrito](output/pdf/Informe_SuperKamiokande.pdf) | 18 páginas con fundamentos físicos, resultados de 1998, simulación y pruebas de sensibilidad | [main.tex](Informe_SuperKamiokande/main.tex) |

Las instrucciones para compilar la [presentación](SuperK_1998/README.md) y el [informe](Informe_SuperKamiokande/README.txt) incluyen los archivos principales y las dependencias. Las figuras ya están incluidas.

## Reproducir el estudio

El [cuaderno ejecutado](subatomica_montecarlo.ipynb) contiene el análisis. La [guía del estudio](ESTUDIO.md) explica las semillas, las pruebas y los [CSV de referencia](results/atmosfericos/). Los [datos de entrada](data/README.md) y las [fuentes de las figuras](SuperK_1998/FUENTES.md) están documentados por separado.

Para verificar los resultados desde la raíz en PowerShell con Python 3.13 y `uv`, ejecuta los siguientes comandos. Si ya tienes el entorno preparado, empieza por las pruebas.

```powershell
uv venv --python 3.13 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements-notebook.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe SuperK_1998/calculo/verificar.py
.\.venv\Scripts\python.exe Informe_SuperKamiokande/calculo/verificar.py --replicas
```

Los verificadores leen los datos locales y dejan intactos el cuaderno, los CSV y los PDF. El [ejercicio auxiliar](AUXILIAR.md) usa otro espectro y un muestreo por pares para explorar la dispersión del muón.

## Qué se guarda en Git

Se conservan los cinco PDF de la entrega, las fuentes LaTeX, sus figuras, el artículo de referencia, el código, el cuaderno, las pruebas, los datos y las tablas de control. Los ZIP de Overleaf, respaldos, cachés, archivos de compilación y gráficas intermedias quedan fuera de Git. Al actualizar la entrega, copia los PDF revisados a [output/pdf/](output/pdf/) con los nombres de la tabla.
