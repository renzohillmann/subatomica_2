# Oscilaciones atmosféricas en agua

El [cuaderno ejecutado](subatomica_montecarlo.ipynb) estudia si dos hipótesis con el mismo doble cociente predicen asimetrías distintas y cuánto cambia el contraste al usar la dirección del leptón. Las diapositivas 17 a 22 de la [presentación](output/pdf/Aula_22.pdf) resumen el estudio. Los [anexos](output/pdf/Aula_22_con_anexos.pdf) y el [informe](output/pdf/Informe_SuperKamiokande.pdf) detallan el método y sus límites.

## Cómo interpretar los resultados

- La semilla 42 recupera los conteos del cuaderno inicial. En el canal muón–tau da R = 0.7004 ± 0.0012 y Aμ = −0.2856 ± 0.0039 con la dirección verdadera. Las incertidumbres provienen de los pesos correlacionados de la muestra.
- El cálculo por cuadratura da R = 0.70037 y Aμ = −0.28950. La diferencia de Aμ corresponde a un error estándar MC. Variar la amplitud del canal muón–electrón hasta 0.75967 iguala R en la integral y deja predicciones distintas para ambas asimetrías.
- La diferencia Ae(μe) − Ae(μτ) en la misma muestra pasa de 0.1752 ± 0.0027 a 0.1047 ± 0.0028 al usar la dirección del leptón. La dispersión se estima con un modelo cinemático. Las incertidumbres de flujo, interacción y detector quedan fuera de esos errores.
- La comparación con [Fukuda et al. (1998)](https://arxiv.org/pdf/hep-ex/9807003) es cualitativa. La muestra del cálculo integra la energía verdadera del neutrino entre 0.1 y 10 GeV. No reproduce la selección por energía visible, la contención, los anillos ni los efectos de materia del ajuste electrónico publicado.

## Repetir el estudio

Para comprobar los resultados sin modificar las salidas guardadas, sigue las [instrucciones de verificación](README.md#reproducir-el-estudio). La ejecución completa que sigue sobrescribe el cuaderno, las tablas y las figuras generadas.

Abrir el cuaderno en un entorno Jupyter con la carpeta del proyecto como directorio de trabajo. Para trabajar en Windows con Python 3.13 y uv, los comandos siguientes preparan un entorno y ejecutan el estudio sin abrir la interfaz de Jupyter. Si ya existe el entorno, omitir el primer comando.

```powershell
uv venv --python 3.13 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements-notebook.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe ejecutar_cuaderno.py
```

El cuaderno utiliza [mc_atmosferico.py](mc_atmosferico.py), [figuras_atmosfericas.py](figuras_atmosfericas.py) y las funciones de dispersión angular de [neutrino_model.py](neutrino_model.py). Las tablas locales están documentadas en [data/README.md](data/README.md). Las semillas de alturas y cinemática son 601 y 129. Las 60 réplicas proceden de subsemillas independientes generadas desde 20261211. No hace falta cargar archivos en Colab.

## Tablas de resultados

Los archivos de [results/atmosfericos](results/atmosfericos/) guardan más cifras que las diapositivas para poder reproducir el redondeo. Los prefijos `se_` indican un error estándar Monte Carlo. Las columnas `delta_` restan la referencia del mismo canal.

| Archivo CSV | Contenido |
|---|---|
| [hipotesis](results/atmosfericos/hipotesis.csv) y [cenit](results/atmosfericos/cenit.csv) | Tres canales con parámetros comunes y distribuciones normalizadas por sabor |
| [tasas](results/atmosfericos/tasas.csv) e [integral](results/atmosfericos/integral.csv) | Control de la normalización de los pesos y cuadratura |
| [replicas](results/atmosfericos/replicas.csv) y [convergencia](results/atmosfericos/convergencia.csv) | Semillas, dispersión entre muestras, error MC medio y RMSE |
| [barrido](results/atmosfericos/barrido.csv) | 46 valores de Δm² por 41 amplitudes para cada canal |
| [igual_R](results/atmosfericos/igual_R.csv) | Igualdad de R por cuadratura antes de cambiar la dirección |
| [momento](results/atmosfericos/momento.csv) | Asimetría con eje del neutrino y del muón, en seis intervalos |
| [escenarios](results/atmosfericos/escenarios.csv) | Tres elecciones de canal y amplitud bajo 11 escenarios cada una |
| [contrastes](results/atmosfericos/contrastes.csv) | Diferencias pareadas entre el canal electrónico con amplitud ajustada y el tau |

Los cambios de supuestos son ensayos de sensibilidad. No se combinan como errores sistemáticos. Al ejecutar el cuaderno se actualizan las gráficas `mc_*.png` de Beamer si existe su directorio. Si se cambian los supuestos de referencia hay que revisar el texto y las tablas de la exposición contra los CSV nuevos.

