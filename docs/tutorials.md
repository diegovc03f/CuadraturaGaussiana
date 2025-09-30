# Tutorial de Uso

A continuación se muestra un ejemplo de cómo utilizar las funciones implementadas en `cuadrature.py` para aproximar el valor de una integral cualquiera mediante cuadratura Gaussiana:

```python
from cuadrature import gaussxw, gaussxwab, funcInt

# Número de puntos de muestreo
N = 3

# Obtener puntos y pesos en [-1, 1]. Para esto se usa la función np.polynomial.legendre.leggauss(N).
x, w = gaussxw(N)

# Escalar al intervalo [1, 3]
xEsc, wEsc = gaussxwab(1, 3, x, w)

# Evaluar la integral
resultado = sum(funcInt(xEsc) * wEsc)

print(f"Resultado aproximado de la integral: {resultado}")
```
Con respecto a la integral concreta mostrada al inicio, se calcula su valor aproximado por medio de un ciclo iterativo que va aumentando el valor de N, y, por ende, la cantidad de puntos de muestreo que se toman. Este ciclo se termina cuando se alcanza un cierto error tolerable. En la sección de referencias se ven concretamente todas las funciones que se usan para este cálculo y cómo se implementaron para ese caso concreto. La salida esperada es la siguiente:

Con N = 2, la integral da 306.8199344959, con un error de 3.32e-02

Con N = 3, la integral da 317.2641517338, con un error de 2.52e-04

Con N = 4, la integral da 317.3453903342, con un error de 3.60e-06

Con N = 5, la integral da 317.3442267220, con un error de 6.30e-08



