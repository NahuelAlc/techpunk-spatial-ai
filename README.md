# TechPunk Spatial AI

**Investigación en visión por computador y percepción 3D**

¿Cómo pasar de una imagen y un mapa de profundidad a planos y cajas que describan una escena? Antes de reconstruir una habitación, necesitamos saber qué distancia asignar a un objeto cuando su máscara incluye parte del fondo.

## E01 · Estimar la distancia de un plano frontal

En este experimento sintético, al incluir un 15 % de píxeles de fondo, **la mediana dio un error medio de 3,447 mm y la media de 120,009 mm**. Al invertir la proporción hasta que el fondo ocupa el 60 %, la mediana sigue al fondo y pierde su ventaja.

| Píxeles de fondo | Error de la media (mm) | Error de la mediana (mm) |
| ---: | ---: | ---: |
| 0 % | 1,217 | 1,499 |
| 5 % | 39,874 | 1,737 |
| 15 % | 120,009 | 3,447 |
| 30 % | 240,012 | 8,527 |
| 50 % | 399,984 | 388,570 |
| 60 % | 479,720 | 775,162 |

Valores obtenidos en **600 escenas simuladas**. [Datos en CSV](resultados/E01.csv) · [Código del experimento](experimentos/profundidad.py) · [Pruebas](pruebas/test_profundidad.py)

## Reproducir el experimento

Usa Python 3.12 y su biblioteca estándar. Ejecuta desde la raíz del repositorio.

```sh
python experimentos/profundidad.py
python -m unittest discover -s pruebas
```

El primer comando imprime el CSV sin sobrescribir los resultados de referencia. El segundo comprueba la composición de una máscara, la repetibilidad y el comportamiento en tres condiciones de control.

## Método

**Hipótesis.** Para el modelo descrito a continuación, con un 15 % de fondo la mediana reduce el error absoluto medio frente a la media aritmética. El 0 % sirve de control. Con un 60 % de fondo se examina el límite del método.

Simulamos 100 escenas por condición con semilla 42. En cada escena elegimos la distancia real $z_i$ uniformemente entre 0,5 y 3 metros. Generamos una máscara de 100 píxeles con una fracción fija $p$ de fondo. Situamos el fondo 0,8 m por detrás del objeto. Añadimos ruido gaussiano independiente de media cero, con desviación típica de 15 mm en el objeto y de 25 mm en el fondo.

Ambos estimadores reciben las mismas observaciones $D_i$ en metros. Para cada estimador $g$ calculamos el error absoluto medio en milímetros.

$$
\operatorname{MAE}(g) = \frac{1000}{N}\sum_{i=1}^{N}|g(D_i)-z_i|
$$

**Comprobación analítica.** En este modelo, el sesgo esperado de la media es $0{,}8p$ metros. Para $p=0{,}15$ equivale a 120 mm. El sesgo y el error absoluto medio son magnitudes distintas. Aquí quedan muy cerca porque, con ese nivel de contaminación, la desviación tiene casi siempre el mismo signo.

## Qué queda por contrastar

Las máscaras son sintéticas y las profundidades se generan directamente. Estos datos no miden el rendimiento de una cámara, de un algoritmo de segmentación ni de un visor. En particular, los píxeles de una cámara real pueden tener errores correlacionados.

El [protocolo del siguiente experimento](experimentos/E02.md) propone variar la geometría, repetir con varias semillas y comparar después con mediciones físicas.
