# Explicación del Método

La **cuadratura Gaussiana** es un método numérico para aproximar integrales definidas que se basa en tres puntos principales:

 - Escoger un conjunto de **puntos de muestreo** $x_k$ y **pesos** $w_k$.  
   Aquí, los puntos $x_k$ no son equidistantes, sino que corresponden a las $N$ raíces de los polinomios de Legendre $P_N(x_k)$.  
   Los pesos $w_k$ se pueden calcular de la siguiente forma:

$$
w_k \;=\; \left[\frac{2}{1-x^2}\left(\frac{dP_N}{dx}\right)^{-2}\right]_{x=x_k},
\qquad \text{donde } P_N(x_k)=0
$$

 - Evaluar la función a aproximar en los puntos $x_k$.

 - Calcular la suma ponderada:

$$
\int_a^b f(x)\, dx \;\approx\; \sum_{k=1}^{N} w_k\, f(x_k)
$$

---

De forma estándar, los polinomios de Legendre se definen en el intervalo [-1,1]. Si queremos evaluar una inegral en un intervalo distinto, basta con escalar los puntos de muestreo y los pesos obtenidos anteriormente.

Otro punto a considerar es que, para un $N$ dado, este método es exacto cuando se trabaja con polinomios de hasta grado $2N-1$. Si, por ejemplo, calculamos las raíces de los polinomios de Legendre de grado 3, podremos obtener el valor exacto de una integral donde el integrando es un polinomio de hasta grado 5. Es importante aclarar esto ya que, como se vio en la introducción, **no** se está trabajando un polinomio, por lo que el resultado obtenido siempre será una aproximación. Se mencionará más sobre esto más adelante.
