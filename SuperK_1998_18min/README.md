# Super-Kamiokande 1998 · Exposición de 18 minutos

La exposición termina en la diapositiva **17/17**. Su enlace de la esquina superior derecha abre el índice de respaldo, en la página 18 del PDF. Desde allí se puede elegir cualquiera de los 21 temas o volver al cierre. Cada página A1–A21 tiene un enlace de regreso al índice.

## Ensayo

El cronómetro empieza en la portada. Los cambios de persona están incluidos en el tiempo de cada bloque.

| Expositor | Reloj acumulado | Diapositivas | Tema |
| --- | --- | --- | --- |
| Eduardo Burbano L. | 00:00–06:00 | 1–5 | Producción, distancia, mezcla y probabilidad |
| Paula Burbano A. | 06:00–12:00 | 6–11 | Detector, muestras, doble cociente y asimetría |
| Renzo Hillmann | 12:00–18:00 | 12–17 | Distribuciones cenitales, ajuste, simulación y conclusión |

La parte propia del grupo ocupa las diapositivas 14–16, de 14:00 a 17:15. Se reservan 45 segundos para cerrar y dos minutos de margen respecto al límite de veinte. El guion propone ideas y transiciones para desarrollar al hablar. Los tiempos se comprueban en el ensayo.

## Compilación y edición

El proyecto contiene sus propias figuras y se compila con **pdfLaTeX**. En Overleaf se puede subir el ZIP directamente. Para generar la presentación elige `main.tex` como documento principal. Para obtener las tres hojas de ensayo elige `guion.tex`. En local, repite la compilación hasta estabilizar las referencias internas.

```sh
pdflatex main.tex
pdflatex main.tex
pdflatex main.tex
pdflatex guion.tex
pdflatex guion.tex
```

- `main.tex` define la tipografía, los colores, la numeración y las opciones de Beamer.
- `exposicion.tex` contiene las 17 diapositivas principales. La gráfica de la 16 es editable en TikZ.
- `notas.tex` reúne nombres, tiempos, indicaciones orales y fuentes. Lo usan tanto la presentación como el guion. Las notas están ocultas al proyectar.
- `esquemas.tex` contiene los dibujos editables de la cascada, los trayectos, los anillos, los hemisferios y las celdas del ajuste.
- `respaldo.tex` contiene el índice y las páginas de consulta.
- `figuras/`, `FUENTES.md` y `referencias.bib` reúnen los recursos y créditos.

## Lectura de los resultados

Las diapositivas 9–13 presentan resultados publicados por Super-Kamiokande. La 15 compara hipótesis con la misma mezcla en un Monte Carlo de un millón de sorteos. La 16 usa integración directa y ajusta la mezcla del canal electrónico para igualar el doble cociente. Las dos operaciones son distintas. Las tasas del grupo se calculan con la dirección del neutrino y omiten la reconstrucción completa del detector. Los valores experimentales y los simulados corresponden a muestras diferentes.
