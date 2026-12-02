---
id: descenso-gradiente
title: "Descenso de Gradiente"
sidebar_label: "📄 Descenso de Gradiente"
hide_title: false
hide_table_of_contents: true
slug: /metricas/descenso_gradiente
---

:::info[🖥️ Código]
[![](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1p12gyy4DM_s1UYftHwh6AWf8iHVjuPu7)
:::

Imagina que te encuentras en la ladera de una montaña cubierta por una densa niebla, con los ojos vendados, y tu objetivo es llegar al punto más bajo del valle. Como no puedes ver el paisaje completo, utilizas tus pies para sentir la inclinación del terreno justo donde estás parado y das un paso en la dirección en la que el suelo desciende con mayor pendiente. Si la pendiente es muy pronunciada, das pasos largos porque sabes que aún estás lejos del fondo; a medida que el terreno se vuelve más plano, das pasos más cortos para no pasarte de largo hacia la ladera opuesta. Repites este proceso hasta que el suelo bajo tus pies es completamente plano y ya no puedes seguir bajando: has llegado al fondo del valle.


En Ciencia de Datos y Aprendizaje Automático (*Machine Learning*), el **Descenso de Gradiente** (*Gradient Descent*) es un algoritmo de optimización iterativo de primer orden utilizado para encontrar los valores de los parámetros (pesos o coeficientes) de un modelo que minimizan una **función de coste** (*cost* o *loss function*) diferenciable.

Cuando entrenamos modelos con decenas de miles de variables predictoras o arquitecturas no lineales complejas (como las redes neuronales), calcular los parámetros óptimos de forma analítica —por ejemplo, invirtiendo matrices mediante la Ecuación Normal, cuya complejidad computacional es casi cúbica, $\mathcal{O}(n^3)$— resulta computacionalmente prohibitivo o matemáticamente imposible. El descenso de gradiente resuelve este problema partiendo de parámetros inicializados aleatoriamente (o en cero) y refinándolos paso a paso en dirección opuesta al gradiente de la función de error.

Para que el algoritmo opere con eficiencia, es fundamental considerar tres propiedades geométricas del espacio de optimización:

* **Superficies convexas frente a no convexas:** En modelos como la regresión lineal con Error Cuadrático Medio (MSE), la función de coste tiene forma de "cuenco" (es estrictamente convexa), lo que garantiza la existencia de un único **mínimo global**. En contraste, las redes neuronales profundas generan superficies no convexas llenas de picos, mesetas y múltiples valles, donde el algoritmo puede converger hacia un **mínimo local** en lugar del óptimo absoluto.


* **Escalamiento de características (*Feature Scaling*):** Si las variables de entrada tienen escalas numéricas muy dispares, la superficie de coste adopta la forma de un cuenco sumamente alargado, provocando que el algoritmo oscile en zigzag y tarde mucho en converger. Estandarizar los datos ($\mu = 0, \sigma = 1$) redondea los contornos de la función y acelera drásticamente el descenso.

### Simulación

<iframe
  src="/ciencia-de-datos/files/descenso_gradiente_matematico.html"
  title="Demo interactiva de Gradiente"
  width="100%"
  height="720"
  style={{ border: 1 }}
  allowFullScreen
/>



### Formulación matemática

En cada iteración $t$, el algoritmo actualiza simultáneamente el vector de parámetros $\boldsymbol{\theta}$ desplazándose en sentido contrario al vector gradiente de la función de coste $J(\boldsymbol{\theta})$:

$$\boldsymbol{\theta}^{(t+1)} = \boldsymbol{\theta}^{(t)} - \eta \, \nabla_{\boldsymbol{\theta}} J\left(\boldsymbol{\theta}^{(t)}\right)$$

Donde cada componente cumple una función específica en el proceso de optimización:

* **$\boldsymbol{\theta}^{(t)}$:** Vector que contiene los valores actuales de todos los parámetros o pesos sinápticos del modelo en la iteración $t$.


* **$\nabla_{\boldsymbol{\theta}} J(\boldsymbol{\theta}^{(t)})$:** **Vector gradiente** de la función de coste; agrupa las derivadas parciales de $J$ respecto a cada parámetro ($\frac{\partial J}{\partial \theta_j}$) y apunta geométricamente en la dirección de máximo ascenso (pendiente más empinada hacia arriba), razón por la cual se resta para descender.


* **$\eta$ (*eta*):** **Tasa de aprendizaje (*learning rate*)**, un hiperparámetro escalar positivo que determina el tamaño del paso en cada actualización. Si $\eta$ es demasiado pequeño, la convergencia será excesivamente lenta; si es demasiado grande, el algoritmo saltará de un lado a otro del valle y puede divergir.


* **$\boldsymbol{\theta}^{(t+1)}$:** Nuevo vector de parámetros actualizado para la siguiente iteración.



### Variantes principales

Dependiendo de la cantidad de muestras del conjunto de datos utilizadas para calcular el gradiente en cada paso de actualización, existen tres variantes fundamentales:

| Variante | Datos usados por iteración | Ventajas Técnicas | Limitaciones |
| :---- | :---- | :---- | :---- |
| **Batch Gradient Descent** (Por lotes completos) | Todo el conjunto de entrenamiento (\$N\$ muestras). | Trayectoria suave, estable y determinista hacia el mínimo. | Muy lento y costoso en memoria cuando \$N\$ es masivo. |
| **Stochastic Gradient Descent (SGD)** (Estocástico) | Una sola muestra seleccionada al azar (\$1\$ muestra). | Iteraciones extremadamente rápidas; las fluctuaciones ayudan a escapar de mínimos locales. | Trayectoria ruidosa; oscila alrededor del mínimo sin estabilizarse por completo. |
| **Mini-Batch Gradient Descent** (Por mini-lotes) | Un subconjunto pequeño de datos (ej. \$32, 64, 128\$ muestras). | Equilibra estabilidad y velocidad; aprovecha la vectorización en GPU. | Introduce un hiperparámetro adicional (*batch size*) por calibrar. |


### Ejemplo en Python

El siguiente código implementa el Descenso de Gradiente desde cero para minimizar una función de coste cuadrática $J(\theta) = (\theta - 3)^2 + 1$, comparando visualmente el comportamiento de tres tasas de aprendizaje ($\eta$) distintas sobre un lienzo blanco y plano:

<details>
<summary>🖥️ Descenso de gradiente</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt

# 1. Definición de la función de coste convexa y su derivada (gradiente)
def funcion_coste(theta):
    return (theta - 3.0)**2 + 1.0

def gradiente(theta):
    return 2.0 * (theta - 3.0)

# 2. Algoritmo de Descenso de Gradiente
def ejecutar_descenso_gradiente(theta_inicial, learning_rate, n_iteraciones=12):
    historial_theta = [theta_inicial]
    historial_coste = [funcion_coste(theta_inicial)]
    theta = theta_inicial
    
    for _ in range(n_iteraciones):
        grad = gradiente(theta)
        theta = theta - learning_rate * grad  # Regla de actualización
        historial_theta.append(theta)
        historial_coste.append(funcion_coste(theta))
        
    return np.array(historial_theta), np.array(historial_coste)

# 3. Simulación con tres tasas de aprendizaje distintas
tasas = [
    (0.08, "Tasa muy baja (η = 0.08): Convergencia lenta", "#1f77b4"),
    (0.25, "Tasa adecuada (η = 0.25): Convergencia rápida", "#2ca02c"),
    (0.92, "Tasa muy alta (η = 0.92): Oscilación excesiva", "#d62728")
]

theta_rango = np.linspace(-1.5, 7.5, 300)
coste_rango = funcion_coste(theta_rango)

# 4. Visualización gráfica sobre fondo blanco y plano
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), facecolor="white")

for ax, (eta, titulo, color) in zip(axes, tasas):
    ax.set_facecolor("white")
    t_hist, c_hist = ejecutar_descenso_gradiente(theta_inicial=-1.0, learning_rate=eta)
    
    # Curva de la función de coste
    ax.plot(theta_rango, coste_rango, color="#333333", linewidth=2, label="Función de coste J(θ)")
    # Trayectoria de los pasos
    ax.plot(t_hist, c_hist, color=color, marker="o", markersize=6, linestyle="--", linewidth=1.5, label="Pasos GD")
    # Punto óptimo
    ax.scatter([3.0], [1.0], color="black", s=80, zorder=5, label="Mínimo global (θ* = 3)")
    
    ax.set_title(titulo, fontsize=10.5, fontweight="bold", pad=10)
    ax.set_xlabel("Parámetro (θ)", fontsize=10)
    ax.set_ylabel("Coste J(θ)", fontsize=10)
    ax.set_ylim(0, 22)
    ax.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
    ax.legend(loc="upper right", fontsize=8.5, frameon=True, facecolor="white")

plt.tight_layout()
plt.show()

```
</details>

![](img/descenso_gradiente.png)

En los tres paneles generados se observa el impacto crítico de $\eta$: en el panel izquierdo ($\eta = 0.08$) los pasos son demasiado cautelosos y tras $12$ iteraciones aún no alcanza el fondo; en el panel central ($\eta = 0.25$) el algoritmo desciende de manera fluida y converge con precisión al mínimo global $\theta^* = 3$; mientras que en el panel derecho ($\eta = 0.92$) cada paso salta de un extremo al otro de la parábola, desperdiciando iteraciones en oscilaciones.

¿Te gustaría que revisemos cómo se aplica este algoritmo paso a paso para ajustar una **Regresión Lineal** desde cero o cómo los optimizadores modernos como **Momentum** y **Adam** aceleran el descenso en redes neuronales?