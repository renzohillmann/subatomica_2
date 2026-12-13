# Presentación de Super-Kamiokande

La exposición dura 19 minutos. La diapositiva 22 contiene el cierre. La [versión con anexos](../output/pdf/Aula_22_con_anexos.pdf) incluye un índice interactivo en la página 23 y 24 anexos para las preguntas.

| Expositor | Tiempo acumulado | Diapositivas | Tema |
|---|---|---|---|
| Renzo Hillmann | 00:00–06:20 | 1–8 | Oscilaciones, producción, corriente cargada, mezcla y fase |
| Eduardo Burbano L. | 06:20–12:40 | 9–15 | Trayecto, detector y evidencia cenital |
| Paula Burbano A. | 12:40–19:00 | 16–22 | Ajuste publicado, cálculo del grupo y cierre |

## Compilar los documentos

Usa pdfLaTeX desde esta carpeta. En Overleaf puedes importar el contenido de esta carpeta y elegir el archivo principal de la tabla. La versión de aula utiliza esquemas del grupo y enlaza a los registros del observatorio. Las figuras están en `figuras/` y la compilación funciona sin Python.

| Archivo principal | PDF de entrega |
|---|---|
| [charla.tex](charla.tex) | [Aula_22.pdf](../output/pdf/Aula_22.pdf) |
| [main.tex](main.tex) | [Aula_22_con_anexos.pdf](../output/pdf/Aula_22_con_anexos.pdf) |
| [guion.tex](guion.tex) | [Guion_19min.pdf](../output/pdf/Guion_19min.pdf) |
| [fichas.tex](fichas.tex) | [Fichas_19min.pdf](../output/pdf/Fichas_19min.pdf) |

Para generar la versión de 22 diapositivas, ejecuta dos pasadas. Repite si el registro pide otra pasada para estabilizar las posiciones de TikZ o los enlaces. El nombre del PDF local coincide con el archivo principal.

```sh
pdflatex -interaction=nonstopmode -halt-on-error charla.tex
pdflatex -interaction=nonstopmode -halt-on-error charla.tex
```

## Editar y comprobar

- `main.tex` define la plantilla 16:9 y las opciones de notas. `charla.tex` usa la misma presentación y omite los anexos y sus enlaces internos.
- `portada.tex`, `motivacion.tex`, `exposicion.tex`, `cenit.tex` y `estudio.tex` contienen la charla. `instrumentos.tex` y `esquemas.tex` contienen los dibujos y diagramas.
- `respaldo.tex`, `apoyo.tex` y `fuentes.tex` componen el índice y los anexos. Las fuentes se detallan en [FUENTES.md](FUENTES.md) y [referencias.bib](referencias.bib).
- `notas.tex` e `intervenciones.tex` reúnen tiempos, pistas y fuentes. `guion-cuerpo.tex` contiene el texto oral y `fichas-cuerpo.tex` organiza las hojas de apoyo.

Para comprobar las tablas y las 60 réplicas, usa el [entorno del proyecto](../README.md) y ejecuta `python SuperK_1998/calculo/verificar.py` desde la raíz del repositorio. El programa lee los mismos módulos, datos y CSV que el cuaderno.

Para regenerar las figuras propias, `python SuperK_1998/calculo/graficas.py` actualiza cinco gráficos PDF en `figuras/`. La [ejecución del cuaderno](../ESTUDIO.md) actualiza también los CSV y las imágenes `mc_*.png`. Estos pasos sobrescriben archivos de trabajo.
