# Super-Kamiokande 1998 · Versión final de 17 diapositivas

La presentación acaba en las conclusiones, en la página 17. Esta carpeta contiene la versión completa de la charla de 18 minutos y se puede usar independientemente de las versiones anteriores.

## Reparto y ensayo

| Expositor | Reloj de la charla | Diapositivas | Guion oral | Ficha |
| --- | --- | --- | --- | --- |
| Eduardo Burbano L. | 00:00–06:00 | 1–5 | Páginas 1 y 2 | 1 |
| Paula Burbano A. | 06:00–12:00 | 6–11 | Páginas 3 y 4 | 2 |
| Renzo Hillmann | 12:00–18:00 | 12–17 | Páginas 5 y 6 | 3 |

El cronómetro empieza en la portada. Los pases de palabra están dentro de los seis minutos de cada expositor. Los textos en cursiva del guion indican qué señalar. La sección «Para preguntas» de cada página se consulta después de la charla. Las fichas tienen los mismos tiempos y sirven de recordatorio durante la presentación.

Las diapositivas 14–16 corresponden a la simulación del grupo, de 14:00 a 17:15. El cierre ocupa los últimos 45 segundos. Quedan dos minutos de margen sobre un límite de veinte. Los intervalos son objetivos de ensayo y dependen del ritmo oral.

## Edición

El paquete para Overleaf se compila con **pdfLaTeX**. Se puede elegir cualquiera de los tres documentos principales según el PDF que se necesite.

| Documento principal | Resultado |
| --- | --- |
| `main.tex` | Presentación 16:9 de 17 páginas con notas ocultas |
| `guion.tex` | Guion oral en A4, dos páginas por persona |
| `fichas.tex` | Fichas de exposición en A4, una página por persona |

Los nombres, minutos y títulos breves se definen una sola vez en `notas.tex`. La misma información alimenta Beamer, el guion y las fichas. Los parlamentos completos están en `guion.tex`. Los contenidos y los gráficos de resultados editables están en `exposicion.tex`, y los dibujos de física en `esquemas.tex`. Las figuras de `figuras/` se incluyen con rutas relativas.

Para compilar localmente, ejecuta pdfLaTeX sobre el archivo elegido y repite hasta que las referencias estén estables. La composición con TikZ puede requerir tres pasadas. Las fuentes y los cálculos se documentan en `FUENTES.md` y `referencias.bib`.

## Cómo explicar las dos comparaciones

1. En la diapositiva 15 se iguala el doble cociente **por integración directa** a Δm² fija y se obtienen dos asimetrías electrónicas distintas. La igualdad de los cocientes se impone para estudiar la información adicional de la dirección.
2. En la 16 se comparan las filas 1 y 2 con la dirección del neutrino. La cuadratura y el Monte Carlo estiman la misma diferencia de asimetrías bajo los mismos supuestos físicos.
3. Para obtener la reducción del 40 % se comparan las filas 2 y 3, que usan los mismos sorteos de Monte Carlo. Solo cambia la dirección empleada al clasificar los eventos. El porcentaje es una predicción de este modelo cinemático aproximado.
