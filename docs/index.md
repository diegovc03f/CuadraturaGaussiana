# Introducción

En este proyecto se implementa el **método de cuadratura Gaussiana**, el cual sirve para aproximar integrales definidas de funciones polinómicas y no polinómicas (Aproximaremos una no polinómica en este caso).

El objetivo es resolver una integral concreta, en el intervalo [1, 3], utilizando puntos de  muestreo y pesos calculados a partir de los polinomios de Legendre. Concretamente, la integral a aproximar es:
$$
\int_1^3 [x^6-x^2\sin (2x)]\, dx \
$$

aunque se mostarán funciones que permiten calcular cualquier integral (de funciones "bien portadas") en cualquier intervalo.

Se documenta tanto el método numérico utilizado como ejemplos de uso y referencias acerca de las funciones utilizadas.

