# Ecuación diferencial separable y método de Euler

**Autor:** Oscar Gabriel De Ávila Sánchez

## Problema

Una sustancia se descompone a una tasa proporcional a la cantidad presente.
Su cantidad inicial normalizada es 1 y su constante de decaimiento es 2 por
unidad de tiempo. Se desea calcular la cantidad restante en el intervalo
**t ∈ [0, 1]**, tanto de forma exacta como mediante Euler con **h = 0.2**.

El problema de valor inicial es:

$$\frac{dy}{dt}=-2y,\qquad y(0)=1.$$

Es una ecuación diferencial ordinaria de primer orden, lineal y separable.

## Solución analítica por separación de variables

Para una solución no nula, separamos las variables:

$$\frac{dy}{y}=-2\,dt.$$

Integramos ambos lados:

$$\int\frac{1}{y}\,dy=\int-2\,dt,$$

$$\ln|y|=-2t+C.$$

Al aplicar la función exponencial y absorber la constante y el signo:

$$y(t)=K e^{-2t}.$$

La condición inicial determina la constante:

$$1=K e^0\quad\Rightarrow\quad K=1.$$

Por tanto, la solución exacta es:

$$\boxed{y(t)=e^{-2t}}.$$

La solución de equilibrio y = 0, que se pierde al dividir por y, también
resuelve la ecuación, pero no cumple y(0) = 1. La solución obtenida permanece
positiva en todo el intervalo, por lo que la separación es válida.

**Verificación:** y'(t) = -2e^(-2t) = -2y(t), y y(0) = e^0 = 1.

## Aproximación con Euler

Euler explícito utiliza la pendiente al inicio de cada paso:

$$t_n=0+nh,\qquad y_{n+1}=y_n+h f(t_n,y_n).$$

Como f(t, y) = -2y y h = 0.2:

$$y_{n+1}=y_n+0.2(-2y_n)=0.6y_n.$$

Partimos de y₀ = 1 y realizamos **5 pasos**, obteniendo **6 puntos**, incluidos
los extremos 0 y 1. El primer paso es y₁ = 1 + 0.2(-2) = 0.6.

| t | Euler | Solución exacta | Error absoluto |
|---:|---:|---:|---:|
| 0.0 | 1.000000 | 1.000000 | 0.000000 |
| 0.2 | 0.600000 | 0.670320 | 0.070320 |
| 0.4 | 0.360000 | 0.449329 | 0.089329 |
| 0.6 | 0.216000 | 0.301194 | 0.085194 |
| 0.8 | 0.129600 | 0.201897 | 0.072297 |
| 1.0 | 0.077760 | 0.135335 | 0.057575 |

El error absoluto se calcula como |y_exacta(t_n) − y_n|.

## Código y ejecución

Requiere **Python 3.8 o posterior**, sin instalar bibliotecas externas.
Descarga o clona el repositorio, abre una terminal en su carpeta y ejecuta:

    python euler_separable.py

En Windows también puedes utilizar **py euler_separable.py** si el lanzador
de Python está disponible.

El programa muestra la tabla completa y guarda **resultados.csv** junto al
archivo de código. Al volver a ejecutarlo, actualiza ese archivo.

### Organización

- **euler_separable.py**: funciones del modelo, solución exacta, Euler y salida.
- **resultados.csv**: tabla generada al ejecutar el programa.
- **README.md**: planteamiento, desarrollo analítico, método y conclusiones.

## Conclusión

La separación de variables proporciona la solución exacta y(t) = e^(-2t).
Euler reproduce el decaimiento, aunque con h = 0.2 subestima la solución en
los puntos posteriores a t = 0. Al final del intervalo, y(1) ≈ 0.077760,
frente al valor exacto 0.135335, con error absoluto aproximado de 0.057575.
Reducir el paso permite mejorar la precisión del método.
