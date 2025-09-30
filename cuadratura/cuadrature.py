#!/usr/bin/env python3
"""
Este módulo permite utilizar el método de cuadratura gaussiana (usando los polinomios de Legendre) para aproximar el valor de integrales definidas dentro de cualquier intervalo.

El módulo contiene las siguientes funciones:

- `funcInt(x)` - Devuelve la función a integrar evaluada en el valor o array dado.
- `gaussxw(N)` - Calcula los puntos de muestreo y pesos y los devuelve como una tupla.
- `gaussxwab(a, b, x, w)` - Escala los puntos de muestreo y pesos del intervalo [-1,1] al indicadopor el usuario. También los devuelve como tupla.
- `main()` - Implementa el método con distintos valores crecientes de N hasta obtener una aproximación lo suficientemente cercana.
"""


import numpy as np
from scipy.special import legendre


def gaussxw(N):
    """
    Cálculo de los puntos de muestreo y pesos.

    Args:
        N (int): El grado de polinomios de Legendre que se usarán en la aproximación.

    Returns:
        (tuple of numpy.ndarray):
            x: Puntos de muestreo en el intervalo [-1, 1].
            w: Pesos correspondientes a los puntos de muestreo.

    Examples:
        >>> x, w = gaussxw(3)
    """
    x, w = np.polynomial.legendre.leggauss(N)
    return x, w


def gaussxwab(a, b, x, w):
    """
    Escalamiento de puntos y pesos al intervalo [a, b].

    Args:
        a (float): Límite inferior del nuevo intervalo.
        b (float): Límite superior del nuevo intervalo.
        x (numpy.ndarray): Puntos de muestreo en el intervalo [-1, 1].
        w (numpy.ndarray): Pesos correspondientes a los puntos de muestreo.

    Returns:
        (tuple of numpy.ndarray):
            xEscal: Puntos de muestreo escalados al intervalo [a, b].
            wEscal: Pesos correspondientes a los puntos de muestre escalados.

    Examples:
        >>> x, w = gaussxw(3)
        >>> xEscal, wEscal = gaussxwab(1, 3, x, w)
    """
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def funcInt(x):
    """
    Función a integrar mediante cuadratura gaussiana.

    Args:
        x (float or numpy.ndarray): Punto(s) en los que se evaluará la función.

    Returns:
        (float or numpy.ndarray): Valor evaluado de la función en x.

    Examples:
        >>> funcInt(2.0)
        >>> funcInt(xEscal)
    """
    return x**6 - x**2 * np.sin(2 * x)


def main():
    """
    Aproximación iterativa de la integral mediante cuadratura gaussiana. 
    Se incremeta N hasta alcanzar un error aceptable.

    Examples:
        >>> main()
    """
    valorTeo = 317.3442467
    errorAcept = 1e-6
    N = 2

    while True:
        x, w = gaussxw(N)
        xEscal, wEscal = gaussxwab(1, 3, x, w)
        resultado = np.sum(funcInt(xEscal) * wEscal)
        error = abs((resultado - valorTeo) / valorTeo)

        print(f"Con N = {N}, la integral da {resultado:.10f}, con un error de {error:.2e}")

        if error < errorAcept:
            break

        N += 1

if __name__ == "__main__":
    main()

