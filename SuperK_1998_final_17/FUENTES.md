# Fuentes, créditos y comprobaciones

## Observación y ajuste publicados

Y. Fukuda et al. (Super-Kamiokande Collaboration), [Evidence for Oscillation of Atmospheric Neutrinos](https://doi.org/10.1103/PhysRevLett.81.1562), *Physical Review Letters* **81**, 1562–1567 (1998). [Versión del artículo en arXiv](https://arxiv.org/abs/hep-ex/9807003).

- **Diapositivas 2–5.** La cadena positiva, la geometría y la probabilidad ideal se representan con esquemas del grupo. El primer máximo de transición para la curva de referencia corresponde a π/(2 × 1.27 × 0.0022) ≈ 562 km/GeV. La probabilidad contiene el seno al cuadrado de la mitad de la fase relativa.
- **Diapositivas 6–8.** El análisis publicado empleó 22.5 kilotoneladas de masa fiducial dentro de un detector de 50 kilotoneladas. Para esa configuración se indican 11 146 tubos fotomultiplicadores interiores. La producción de luz, los anillos y las categorías de contención se ilustran con esquemas propios, sin escala.
- **Diapositiva 9.** Con la tabla I se obtiene (1158/1231)/(1573.6/1049.1) ≈ 0.63 para los FC sub-GeV y ((230+301)/290)/((295.7+371.6)/236.0) ≈ 0.65 para los multi-GeV FC y PC.
- **Diapositivas 10 y 11.** Figura 1 y texto. Para el valor central Aμ = −0.296, U/D = (1 + Aμ)/(1 − Aμ) = 0.5432. El ejemplo de 54 ascendentes por cada 100 descendentes representa esa razón y no un recuento literal de la muestra.
- **Diapositiva 12.** Figura 3 del artículo. El recorte se hace con `trim` en LaTeX y muestra los dos paneles muónicos multi-GeV de la fila inferior. Se conservan datos, escala y símbolos de los paneles.
- **Diapositiva 13.** Ecuación (2), tabla II y texto. La suma tiene 70 grupos. Los parámetros con incertidumbre previa contribuyen al término sistemático. La normalización global del flujo se ajusta libremente. Los valores de χ², los grados de libertad y las 3.4 desviaciones estándar proceden del artículo. La cifra 65.2/67 corresponde al mínimo físico.
- **Diapositiva 17.** La comparación con el canal electrónico favorecía la hipótesis muón–tau. La muestra de 1998 también admitía la oscilación hacia un neutrino estéril. La detección directa del sabor tau queda fuera de esa inferencia.

## Teoría

M. Thomson, *Modern Particle Physics*, Cambridge University Press (2013), secciones 13.3–13.6, en especial 13.4. Usamos su convención de mezcla de dos sabores. Los subíndices 1 y 2 designan los dos estados del modelo efectivo. Como lectura complementaria se incluye D. Griffiths, *Introduction to Elementary Particles*, 2.ª ed. (2008), capítulo 11.

## Créditos de las fotografías

Las dos fotografías completas, con el crédito original, pertenecen a **Kamioka Observatory, ICRR, The University of Tokyo**. Se conservan los términos de uso de la [galería de Super-Kamiokande](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/experience/gallery/).

- Portada. [Checking PMTs, fotografía 4](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/experience/gallery/img/photo/pr_photo_04.jpg).
- Diapositiva 6. [Water-filling, enero de 1996, fotografía 1](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/experience/gallery/img/photo/pr_photo_01.jpg).
- Diapositiva 7. [Descripción oficial del mecanismo de detección](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/about/detector/).

## Simulación del grupo

La fuente de los resultados numéricos es el cuaderno `subatomica_montecarlo.ipynb` del grupo. Los datos empleados en las diapositivas se conservan en `datos/` como extractos de las tablas del proyecto. Son archivos de consulta y el proyecto de LaTeX se compila sin ejecutar el cuaderno.

- [Honda et al. (2015)](https://doi.org/10.1103/PhysRevD.92.023004), flujo HKKM2014 de Kamioka, promedio en azimut y mínimo solar. El grupo utiliza la energía verdadera del neutrino entre 0.1 y 10 GeV, altura de producción de 15 km, un millón de sorteos y semilla 42.
- [Zhou y Beacom (2024)](https://doi.org/10.1103/PhysRevD.109.103003), figura 3, curvas RFG-LS para las secciones eficaces en agua. La publicación original se difunde con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- La predicción del grupo se calcula con dos sabores en vacío. Incluye ambas direcciones de conversión en el canal electrónico. Se separan neutrinos y antineutrinos y se usa la sección eficaz del sabor final. El análisis omite la contención, los anillos y la selección de energía visible. El ajuste experimental muón–electrón incluía efectos de materia.
- El modelo del leptón toma como referencia los ángulos medios de 55° a 0.4 GeV/c y 20° a 1.5 GeV/c citados por Fukuda et al. La interpolación, la fracción de energía del leptón y las distribuciones beta son aproximaciones elegidas por el grupo.

### Diapositiva 15

En `datos/igual_R.csv`, la cuadratura con Δm² fija en 2.2 × 10⁻³ eV² da R = 0.7003679933 para ambas hipótesis. El grupo fija la mezcla muón–tau en 1 y elige una amplitud de 0.7596692794 para muón–electrón. Se conserva la precisión completa durante los cálculos. Para la dirección del neutrino, la diferencia electrónica es 0.2336659 − 0.0619638 = 0.1717021.

### Diapositiva 16

En `datos/contrastes.csv`, la diferencia se calcula siempre en el orden muón–electrón menos muón–tau. Las incertidumbres son errores de integración de Monte Carlo estimados con los mismos sorteos en los dos canales.

| Comparación | Cálculo | Interpretación |
| --- | --- | --- |
| Cuadratura y Monte Carlo con la dirección del neutrino | (0.1752007 − 0.1717021)/0.0026833 ≈ 1.30 | Verificación numérica del contraste en el mismo modelo |
| De la dirección del neutrino a la del leptón en el Monte Carlo | 1 − 0.1046741/0.1752007 ≈ 40.25 % | Variación relativa en el modelo cinemático del grupo |

La igualdad exacta de R se establece por cuadratura. En la muestra aleatoria finita, R puede diferir ligeramente entre canales. Como prueba adicional se volvió a imponer la igualdad en el mismo millón de sorteos. Con amplitud de mezcla electrónica de 0.7514071, el contraste pasó de 0.1736839 a 0.1037742, una reducción del 40.25 %. Esta prueba de control se reserva para las preguntas.

Al multiplicar la escala angular por 0.75 y por 1.25, las reducciones son del 27.6 % y del 49.7 %. Son ensayos de sensibilidad a un supuesto del modelo. Estas variaciones carecen de interpretación como intervalo de confianza experimental.
