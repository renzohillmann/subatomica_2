# Fuentes, trazabilidad y criterios de interpretación

## Figura introductoria de tres sabores

La diapositiva 2 reproduce la [figura original](https://neutrinos.ific.uv.es/wp-content/uploads/2025/05/imagen-51-1024x561.png) del Experimental Neutrino Physics Group del IFIC (Valencia), en [Neutrino oscillations](https://neutrinos.ific.uv.es/index.php/neutrino-oscillations/). Tanto la gráfica como su crédito enlazan a la página del grupo. La copia local en `figuras/oscilacion_tres_sabores.png` coincide byte por byte con el PNG publicado. Su huella SHA-256 es `8ead9aa39b8bde4b4483d3fb7d2cad5d4f88cbdcf38ac3857b5aac768c218e03`.

El eje horizontal es L/E en km/GeV y tiene escala logarítmica. El eje vertical muestra probabilidades para un estado inicial muónico. El azul indica supervivencia muónica, el verde aparición tauónica y el rojo aparición electrónica. Para un haz inicialmente muónico, a energía fija y sin pérdidas, se pueden interpretar como fracciones del flujo total. El flujo atmosférico tiene varios sabores en la fuente y las tasas de detección dependen también de las secciones eficaces.

El primer mínimo muónico cercano a 500 km/GeV en esta ilustración corresponde a la predicción de tres sabores. En la diapositiva 8 el grupo usa la fórmula de dos sabores de 1998 con Δm² = 2.2 × 10⁻³ eV². El primer máximo de transición resulta en π/(2 × 1.27 × Δm²) ≈ 562 km/GeV. Las dos figuras ilustran modelos teóricos. La evidencia de Super-Kamiokande se discute en las diapositivas 13–16.

## Producción, detección y oscilaciones

Las diapositivas 3–8 y A1–A3 siguen a M. Thomson, [Modern Particle Physics](https://assets.cambridge.org/97811070/34266/frontmatter/9781107034266_frontmatter.pdf) (2013), caps. 12–14, especialmente los apartados 13.3 a 13.5. D. Griffiths, *Introduction to Elementary Particles* (2.ª ed., 2008), cap. 11, complementa la interacción débil. Para la convención de los estados y la evolución en vacío se consultó la [revisión del Particle Data Group, cap. 14](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-neutrino-mixing.pdf). La [revisión electrodébil del PDG](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf) recoge las corrientes y el acoplamiento.

Los tres diagramas de `instrumentos.tex` son del grupo. El tiempo avanza a la derecha. El asterisco sobre el W indica virtualidad. En el decaimiento del antimuón, el antineutrino muónico sale con flecha hacia el vértice. En la detección el neutrino se convierte en un muón negativo y el quark d absorbe una unidad positiva de carga. El esquema del neutrón es un ejemplo de CC cuasielástica. Las tasas del estudio usan la sección inclusiva.

La relación de campos emplea U. El estado inicial producido con sabor α lleva U* y la proyección final lleva U. La forma efectiva presupone coherencia y la aproximación de vacío. Con θ₁₃ nulo y fases 1 y 2 indistinguibles, la combinación ortogonal al sabor electrónico es −s₁₂|ν₁⟩ + c₁₂|ν₂⟩. La rotación restante se expresa en esa combinación y |ν₃⟩. Esta reducción no describe con exactitud todos los valores de L/E de la muestra. El canal μ↔e del ejercicio es una hipótesis alternativa, no el resultado de ese límite.

## Experimento y figuras

Y. Fukuda et al., [Phys. Rev. Lett. 81, 1562 (1998)](https://doi.org/10.1103/PhysRevLett.81.1562). El archivo de partida del repositorio, [PDF de Fukuda et al.](../data/fukuda_evidence_for_atmospheric_neutrinos.pdf), corresponde a [hep-ex/9807003v2](https://arxiv.org/pdf/hep-ex/9807003v2). Su SHA-256 es `0e61aa39779a69b433229f58a9a1f350baa25258d9cdb9ed2e14c2572ac2bf9b`. Las coordenadas de los recortes usan la paginación del preprint de 9 páginas. El código conserva las curvas vectoriales y retira el texto circundante. Para que los símbolos griegos de los ejes y las leyendas aparezcan en distintos lectores de PDF, se incrustó la fuente de símbolos en los recortes.

| Diapositivas | Evidencia y lectura |
|---|---|
| 9–12 | Descripción instrumental en pp. 2–3. Tanque de 50 kt, 11 146 PMT internos y 1 885 externos en 1998. El sitio actual da un recuento interior posterior. El corte es a más de 2 m de la pared de PMT interiores, no de la pared externa del tanque. La exposición publicada es 33.0 kt·año en 535 días. |
| 13 | Tabla I, p. 3. Para sub-GeV, (1158/1231)/(1573.6/1049.1) ≈ 0.63. Para multi-GeV, ((230+301)/290)/((295.7+371.6)/236.0) ≈ 0.65. El MC es el de la colaboración. |
| 14 | Figura 1, p. 7, y discusión en pp. 4–5. Los cortes en coseno excluyen el horizonte. El valor −0.296 da U/D = (1+A)/(1−A) ≈ 0.543. La expresión «54 por 100» traduce una razón y no reproduce los conteos brutos. |
| 15 y A5 | Figura 3, p. 8. Ampliación de los dos paneles muónicos multi-GeV y reproducción de los ocho paneles. |
| 16 y A8–A10 | Ecs. (2) a (4), tabla II y figura 2 en p. 7. Para cada punto de la malla se minimiza respecto de α libre y los siete parámetros restringidos βs, βm, δ, ρ, λ, ηs y ηm. σᵢ incluye la estadística de datos y del MC ponderado. El mínimo físico 65.2/67 difiere del mínimo extrapolado a amplitud 1.05. Los contornos usan incrementos 2.6, 5.0 y 9.6 respecto al mínimo físico. |
| A11 | Figura 4, p. 9. Verificación con FC de momento superior a 400 MeV/c, distancia y energía estimadas. No equivale a trazar la probabilidad ideal con variables verdaderas. |
| 22 | La observación fue de desaparición. La colaboración consideraba viable la conversión en un estado estéril. La preferencia en 1998 compara los canales activos analizados. |

## Fotografías, eventos e instrumentación

La [galería oficial y sus condiciones de uso](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/experience/gallery/) y la [descripción del detector](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/about/detector/) pertenecen a **Kamioka Observatory, ICRR, The University of Tokyo**. La presentación utiliza esquemas del grupo. Las fotografías y los registros originales se consultan en los enlaces del observatorio.

- Portada. [Inspección de PMT, fotografía 4](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/experience/gallery/img/photo/pr_photo_04.jpg).
- Diapositiva 10. [Llenado en enero de 1996, fotografía 1](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/experience/gallery/img/photo/pr_photo_01.jpg). El corte axial del grupo indica el diámetro y la altura, con el tamaño y número de símbolos de sensores esquemáticos.
- Diapositiva 11. [Principio del fotomultiplicador, Hamamatsu](https://www.hamamatsu.com/us/en/product/optical-sensors/pmt/about_pmts.html) y [manual, cap. 2](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/etd/PMT_handbook_v4E.pdf). El dibujo funcional reduce el número de dinodos y no representa el diseño interno exacto del modelo comercial. Con n ≈ 1.33 y β ≈ 1 se obtiene θC ≈ 41.2°, habitualmente redondeado a unos 42° al considerar la dependencia del índice con la longitud de onda.
- Diapositiva 12. Registros oficiales de Super-K I [muónico](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/about/detector/img/neutrinoEvent01.jpg) y [electrónico](https://www-sk.icrr.u-tokyo.ac.jp/en/sk/assets/about/detector/img/neutrinoEvent02.jpg). La banda central despliega la pared y los discos representan las tapas. Son ejemplos de morfología. La página describe el segundo como dispersión sobre un electrón. No se atribuye a ambos el mismo proceso microscópico ni se presupone su inclusión en la tabla I.

## Flujo de entrada

Para 17, 19, A12 y A22 se usó M. Honda et al., [Phys. Rev. D 92, 023004 (2015)](https://doi.org/10.1103/PhysRevD.92.023004). El [catálogo HKKM2014, sección 2.1.b](http://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/index.html) identifica la tabla para Kamioka con montaña, promediada en azimut. El [archivo de mínimo solar](http://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/kam-ally-20-01-mtn-solmin.d.gz) y [la copia del repositorio](../data/kam-ally-20-01-mtn-solmin.d.gz) tienen la misma huella SHA-256, `f165c9d9a3a6d91e0e17498a27f88ec897c4e0a51d2f718a005f17fa2ed52dd6`.

La columna de energía en GeV va seguida por νμ, anti-νμ, νe y anti-νe en m⁻² s⁻¹ sr⁻¹ GeV⁻¹. El gráfico de la diapositiva 17 usa la primera banda del coseno cenital, de 0.9 a 1. El cálculo usa las 20 bandas de −1 a 1, con ancho 0.1. A partir de las 101 energías entre 0.1 y 10 000 GeV, `leer_flujo` conserva 41 entre 0.1 y 10 GeV. El flujo es constante por celda, delimitada por los puntos medios de las energías adyacentes y los extremos de integración. El azimut integrado aporta 2π. Las tablas de máximo solar y alturas son controles de sensibilidad. Los insumos modernos corresponden al ejercicio del grupo.

## Secciones eficaces

Para 18 y A13 se usó B. Zhou y J. F. Beacom, [Phys. Rev. D 109, 103003 (2024)](https://doi.org/10.1103/PhysRevD.109.103003), [PDF de SCOAP³](https://scoap3-prod-backend.s3.cern.ch/media/files/85096/10.1103/PhysRevD.109.103003.pdf), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). El gráfico de la diapositiva es el recorte de la figura 3 publicada. Las tablas y el gráfico A13 son transformaciones del grupo. La huella SHA-256 que verifica el digitalizador es `14ddb72d94e18b8836871f34078f2f6328d7750890a5b8bd3c337d301916a466`.

Los autores ejecutaron GENIE 3.02.02. La ecuación (1) suma sobre los blancos T con su número de blancos NT. La figura distingue explícitamente O y H y la discusión de la p. 6 explica el peso del oxígeno por su número de nucleones. Se usan secciones por blanco. En cada molécula hay un núcleo de O y dos de H. La fórmula es σagua = σO + 2σH, sin otro factor de 16. El canal cuasielástico punteado pertenece al total inclusivo.

El grupo extrajo las trayectorias vectoriales del PDF de la revista. El programa [digitalizar_secciones.py](../data/digitalizar_secciones.py) calibra los ejes logarítmicos de cada panel por separado. Reconstruye RFG-LS (trazos discontinuos, `G18_02a_00_000`) y LFG-NAV (continuos, `G18_10a_02_11b`). Las curvas quedan en 401 nodos de 0.1 a 10 GeV. Antes del inicio de cada trazo se usa cero. La interpolación posterior en el cálculo es lineal en energía. Las cifras que conservan los CSV evitan redondear antes de integrar. No son una declaración de precisión física. Al repetir la extracción se obtuvieron los dos CSV originales byte por byte.

Para regenerar los recortes, guarda el PDF de Zhou y Beacom en `tmp/zhou.pdf` y ejecuta los comandos desde la raíz del repositorio con el entorno activado. La segunda orden reemplaza los recortes y la tercera reemplaza los CSV de secciones.

```sh
python -m pip install PyMuPDF==2.2
python SuperK_1998/calculo/extraer_figuras.py data/fukuda_evidence_for_atmospheric_neutrinos.pdf tmp/zhou.pdf
python data/digitalizar_secciones.py tmp/zhou.pdf
```

## Reproducción del cálculo del grupo

Las tablas de referencia se encuentran en [results/atmosfericos/](../results/atmosfericos/). Los datos de entrada y sus fuentes se describen en [data/README.md](../data/README.md).

| Diapositivas | Archivo y decisión |
|---|---|
| 19, A12 y A14 | `mc_atmosferico.py`, funciones `generar`, `sigma_final` y `pesos`. La probabilidad conjunta ya es proporcional a Φ ΔE 2π Δz. El peso para cada sabor final multiplica probabilidad por sección en unidades de 10⁻³⁸ cm². Los factores comunes de normalización se cancelan en los cocientes. |
| 20 y A16 | `hipotesis.csv`, `integral.csv`, `tasas.csv`, `replicas.csv` y `convergencia.csv`. Un millón de sorteos, semilla 42. Para las réplicas hay 20 subsemillas por tamaño desde 20261211. El error estándar se estima con contribuciones linealizadas por sorteo y conserva las correlaciones. La cuadratura Gauss–Legendre subdivide en bordes del flujo y nodos de la sección eficaz. Se comparan 6 × 64 y 8 × 96 nodos por subintervalo energético y banda angular. |
| 21 y A23 | En `igual_R.csv` el canal μτ usa amplitud 1. Para μe se eligió 0.7596692794 y en ambos casos R = 0.7003679933. En la etiqueta de las barras, los cambios son 100 × (Qβ − 1). Los dos canales se evalúan a Δm² = 2.2 × 10⁻³ eV² y con el eje del neutrino. |
| A4, A19 y A21 | `momento.csv` y `contrastes.csv`. Semilla 129. El grupo eligió las distribuciones beta y una potencia que interpola los dos ángulos del artículo. El contraste Ae(μe) − Ae(μτ) es 0.171702 por cuadratura. En la muestra finita pasa de 0.175201 ± 0.002683 a 0.104674 ± 0.002807. El descenso del 40.25 % compara únicamente las dos filas MC emparejadas. |
| A15, A17 y A18 | `cenit.csv` y `barrido.csv`. Los mapas representan niveles de observables del modelo. Las regiones de confianza experimentales aparecen en A10. |
| A20 | `escenarios.csv`. Cada escenario modifica un supuesto. La semilla de altura variable es 601. Las diferencias frente a la referencia incorporan covarianza entre sorteos comunes y no se suman como incertidumbres sistemáticas. |

El intervalo verdadero del ejercicio, la aproximación de dos sabores en vacío, la altura fija de 15 km, la integración sobre el cielo y la respuesta angular ilustrativa impiden identificar las tasas calculadas con la selección del artículo. La comprobación numérica verifica la integración del modelo elegido. No estima parámetros de oscilación a partir de los datos de Super-Kamiokande.
