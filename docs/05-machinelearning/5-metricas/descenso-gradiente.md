---
id: descenso-gradiente
title: "Descenso de Gradiente"
sidebar_label: "📄 Descenso de Gradiente"
hide_title: true
hide_table_of_contents: false
slug: /metricas/descenso_gradiente
---

## **Descenso de Gradiente**
:::info[🖥️ Código]
[![](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1p12gyy4DM_s1UYftHwh6AWf8iHVjuPu7)
:::

Imagina que te encuentras en la ladera de una montaña cubierta por una densa niebla, con los ojos vendados, y tu objetivo es llegar al punto más bajo del valle. Como no puedes ver el paisaje completo, utilizas tus pies para sentir la inclinación del terreno justo donde estás parado y das un paso en la dirección en la que el suelo desciende con mayor pendiente. Si la pendiente es muy pronunciada, das pasos largos porque sabes que aún estás lejos del fondo; a medida que el terreno se vuelve más plano, das pasos más cortos para no pasarte de largo hacia la ladera opuesta. Repites este proceso hasta que el suelo bajo tus pies es completamente plano y ya no puedes seguir bajando: has llegado al fondo del valle.


En Aprendizaje Automático, el **Descenso de Gradiente** (*Gradient Descent*) es un algoritmo de optimización iterativo de primer orden utilizado para encontrar los valores de los parámetros (pesos o coeficientes) de un modelo que minimizan una **función de coste** (*cost* o *loss function*) diferenciable.

Cuando entrenamos modelos con decenas de miles de variables predictoras o arquitecturas no lineales complejas (como las redes neuronales), calcular los parámetros óptimos de forma analítica —por ejemplo, invirtiendo matrices mediante la Ecuación Normal, cuya complejidad computacional es casi cúbica, $\mathcal{O}(n^3)$— resulta computacionalmente prohibitivo o matemáticamente imposible. El descenso de gradiente resuelve este problema partiendo de parámetros inicializados aleatoriamente (o en cero) y refinándolos paso a paso en dirección opuesta al gradiente de la función de error.

Para que el algoritmo opere con eficiencia, es fundamental considerar tres propiedades geométricas del espacio de optimización:

* **Superficies convexas frente a no convexas:** En modelos como la regresión lineal con Error Cuadrático Medio (MSE), la función de coste tiene forma de "cuenco" (es estrictamente convexa), lo que garantiza la existencia de un único **mínimo global**. En contraste, las redes neuronales profundas generan superficies no convexas llenas de picos, mesetas y múltiples valles, donde el algoritmo puede converger hacia un **mínimo local** en lugar del óptimo absoluto.


* **Escalamiento de características (*Feature Scaling*):** Si las variables de entrada tienen escalas numéricas muy dispares, la superficie de coste adopta la forma de un cuenco sumamente alargado, provocando que el algoritmo oscile en zigzag y tarde mucho en converger. Estandarizar los datos ($\mu = 0, \sigma = 1$) redondea los contornos de la función y acelera drásticamente el descenso.


### Funcionamiento
1.  **Inicialización:** El proceso comienza con valores iniciales para los coeficientes, que pueden ser cero o valores aleatorios pequeños.

2.  **Evaluación del costo:** Se calcula el error o "coste" de los valores actuales mediante una función de pérdida, que mide qué tan alejadas están las predicciones del modelo respecto a los valores reales.

3.  **Cálculo del gradiente:** Se calcula la **derivada** de la función de costo, la cual representa la pendiente de la función en ese punto específico. El gradiente indica la dirección del ascenso más pronunciado; por lo tanto, el algoritmo se mueve en la **dirección opuesta (negativa)** para descender hacia el mínimo.

4.  **Actualización de parámetros:** Los coeficientes se actualizan restando una fracción del gradiente. Esta fracción está determinada por un hiperparámetro crucial llamado **tasa de aprendizaje** (*learning rate*), que controla el tamaño del paso en cada iteración.

5.  **Repetición:** El proceso se repite hasta que el costo llega a cero o ya no se pueden lograr mejoras significativas.

### Tipos de Descenso de Gradiente
*   **Batch Gradient Descent (Por lotes):** Utiliza **todo el conjunto de datos** de entrenamiento para calcular el gradiente antes de realizar una sola actualización de los parámetros. Es preciso pero puede ser muy lento en conjuntos de datos masivos.

*   **Stochastic Gradient Descent (Estocástico - SGD):** Actualiza los parámetros inmediatamente después de procesar **cada instancia** de entrenamiento individual. Es mucho más rápido y puede ayudar a evitar mínimos locales mediocres gracias al "ruido" en sus actualizaciones, aunque su convergencia es más oscilatoria.

*   **Mini-batch Gradient Descent:** Un punto intermedio que actualiza los parámetros basándose en **pequeños subgrupos** de datos, combinando la eficiencia del SGD con la estabilidad del método por lotes.

### Consideraciones Clave
*   **Tasa de aprendizaje:** Si es demasiado pequeña, el algoritmo será extremadamente lento; si es demasiado grande, puede oscilar o incluso divergir, saltándose el mínimo.

*   **Mínimos locales y puntos de silla:** En funciones no convexas (comunes en redes neuronales profundas), el algoritmo puede quedar atrapado en un **mínimo local** (un valle que no es el más profundo) o ralentizarse en **puntos de silla**.

*   **Escalado de características:** El algoritmo converge más rápido si todas las variables de entrada están en una escala similar (por ejemplo, entre 0 y 1), evitando que la función de costo se deforme o alargue.





En la **práctica real**, el **descenso de gradiente** se utiliza como **mecanismo general de optimización** para **ajustar modelos paramétricos** cuando **no existe solución analítica cerrada** o cuando dicha solución es **computacionalmente inviable**. Su rol es transversal en *Machine Learning*, *Deep Learning* y *optimización aplicada*.

En términos prácticos, casi todo problema de modelamiento se reduce a:

> **Encontrar los parámetros que minimizan una función de error o pérdida.**

Formalmente:

$$
\min_{\boldsymbol{\theta}} J(\boldsymbol{\theta})
$$

Cuando:

* $J(\boldsymbol{\theta})$ es compleja
* el número de parámetros es grande
* los datos son masivos


#### Usos

Se usa para entrenar:

* Regresión lineal (datasets grandes)
* Regresión logística
* SVM (versión primal)
* Elastic Net / Ridge / Lasso
* PCA optimizado

#### Variantes usadas en producción

En la práctica **no se usa el descenso de gradiente “puro”**, sino versiones optimizadas:

| Método        | Cuándo se usa         |
| ------------- | --------------------- |
| SGD           | Datos masivos         |
| Mini-batch GD | Deep learning         |
| Momentum      | Convergencia lenta    |
| RMSProp       | Gradientes inestables |
| Adam          | Estándar industrial   |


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

$$
\boldsymbol{\theta}^{(t+1)} = \boldsymbol{\theta}^{(t)} - \eta \, \nabla_{\boldsymbol{\theta}} J\left(\boldsymbol{\theta}^{(t)}\right)
$$

Donde cada componente cumple una función específica en el proceso de optimización:

* **$\boldsymbol{\theta}^{(t)}$:** Vector que contiene los valores actuales de todos los parámetros o pesos sinápticos del modelo en la iteración $t$.


* **$\nabla_{\boldsymbol{\theta}} J(\boldsymbol{\theta}^{(t)})$:** **Vector gradiente** de la función de coste; agrupa las derivadas parciales de $J$ respecto a cada parámetro ($\frac{\partial J}{\partial \theta_j}$) y apunta geométricamente en la dirección de máximo ascenso (pendiente más empinada hacia arriba), razón por la cual se resta para descender.


* **$\eta$ (*eta*):** **Tasa de aprendizaje (*learning rate*)**, un hiperparámetro escalar positivo que determina el tamaño del paso en cada actualización. Si $\eta$ es demasiado pequeño, la convergencia será excesivamente lenta; si es demasiado grande, el algoritmo saltará de un lado a otro del valle y puede divergir.


* **$\boldsymbol{\theta}^{(t+1)}$:** Nuevo vector de parámetros actualizado para la siguiente iteración.



### Variantes principales

Dependiendo de la cantidad de muestras del conjunto de datos utilizadas para calcular el gradiente en cada paso de actualización, existen tres variantes fundamentales del descenso de gradiente:

| Variante | Datos usados por iteración | Ventajas Técnicas | Limitaciones |
| :---- | :---- | :---- | :---- |
| **Batch Gradient Descent** (Por lotes completos) | Todo el conjunto de entrenamiento (N muestras). | Trayectoria suave, estable y determinista hacia el mínimo. | Muy lento y costoso en memoria cuando N es masivo. |
| **Stochastic Gradient Descent (SGD)** (Estocástico) | Una sola muestra seleccionada al azar (1 muestra). | Iteraciones extremadamente rápidas; las fluctuaciones ayudan a escapar de mínimos locales. | Trayectoria ruidosa; oscila alrededor del mínimo sin estabilizarse por completo. |
| **Mini-Batch Gradient Descent** (Por mini-lotes) | Un subconjunto pequeño de datos (ej. 32, 64, 128 muestras). | Equilibra estabilidad y velocidad; aprovecha la vectorización en GPU. | Introduce un hiperparámetro adicional (*batch size*) por calibrar. |



## **Tasa de aprendizaje**


En el descenso de gradiente, el optimizador calcula hacia dónde apunta la pendiente para saber en qué dirección moverse. El ***learning rate*** (o **tasa de aprendizaje**) es el hiperparámetro que determina **qué tan grande es el paso** que da el modelo en esa dirección en cada actualización.

* Si avanzas con **pasos demasiado cortos**, el recorrido será muy seguro y suave, pero tardarás muchísimo tiempo en llegar al fondo del valle e incluso podrías quedarte atascado en un pequeño hoyo del camino.

* Si avanzas con **pasos demasiado largos**, corres el riesgo de pasarte de largo, saltar al otro lado del valle y terminar oscilando o alejándote cada vez más de la solución.

La tasa de aprendizaje controla la velocidad y estabilidad del entrenamiento.

- Demasiado alta → inestabilidad
- Demasiado baja → ineficiencia
- Bien elegida → aprendizaje eficiente

En sistemas de aprendizaje en línea (*online learning*), también regula **qué tan rápido se adapta el modelo a datos nuevos** frente a cuánta inercia conserva de los datos antiguos.


### Definición

Desde el punto de vista técnico, el *learning rate* (denotado habitualmente como **$\eta$** o **$\alpha$**) es un hiperparámetro escalar positivo que actúa como **factor de escala sobre el gradiente** al actualizar los pesos o parámetros del modelo.

> **Nota en ensambles de árboles (Gradient Boosting):** En algoritmos como GBRT o XGBoost, el hiperparámetro `learning_rate` cumple una función análoga llamada *shrinkage* (contracción): escala la contribución de cada árbol individual para controlar con qué fuerza corrige los errores de los árboles anteriores; valores bajos (ej. `0.05`) requieren más árboles pero suelen generalizar mejor.



### Efecto del *Learning Rate*

| Régimen de $\eta$ | Comportamiento de la Optimización | Riesgo Principal |
| :--- | :--- | :--- |
| **Demasiado bajo** | Curvas de pérdida muy suaves, pero el progreso por época es mínimo. | Convergencia extremadamente lenta y riesgo de quedar atrapado en mínimos locales o mesetas. |
| **Adecuado** | Descenso rápido en las primeras iteraciones y estabilización progresiva hacia el mínimo. | Equilibrio óptimo entre velocidad de entrenamiento y precisión final. |
| **Alto (sin divergir)** | Avance muy rápido al principio, pero no logra asentarse con precisión al final. | Rebote constante (*dancing*) alrededor del óptimo. En *online learning* provoca **olvido catastrófico** de patrones previos. |
| **Demasiado alto** | Los pasos sobrepasan el valle hacia paredes cada vez más altas. | Oscilación violenta y **divergencia** numérica (el error crece en cada época). |

**Regla práctica de calibración:** En redes neuronales, un criterio empírico consiste en entrenar brevemente aumentando $\eta$ de forma exponencial (por ejemplo, de $10^{-5}$ a $10$) y observar en qué punto la pérdida se dispara; el *learning rate* óptimo suele situarse alrededor de un orden de magnitud (10 veces) por debajo de ese punto de quiebre, o aproximadamente a la mitad del valor máximo antes de divergir.



### Ajuste Dinámico 
***Learning Rate Scheduling***

Mantener un *learning rate* fijo impone un compromiso difícil entre velocidad inicial y precisión final. Para resolverlo, en redes neuronales profundas se utilizan **programadores de tasa de aprendizaje (*learning schedules*)** que modifican $\eta$ durante el entrenamiento:

1. **Reducción Exponencial (`ExponentialLR`) y Decaimiento Coseno (`CosineAnnealingLR`):** Comienzan con un $\eta$ relativamente alto para avanzar rápido y escapar de mínimos locales, y lo reducen progresivamente hacia el final del entrenamiento para afinar los pesos sobre el óptimo.
2. **Programación por Rendimiento (`ReduceLROnPlateau`):** Monitorea una métrica de validación (como `val_loss`) y multiplica $\eta$ por un factor (ej. `0.1`) únicamente cuando la métrica deja de mejorar tras un número determinado de épocas (`patience`).
3. **Calentamiento (*Warm-up* con `LinearLR`):** Inicia con un $\eta$ muy cercano a cero y lo incrementa linealmente durante las primeras épocas. Resulta muy útil con *batch sizes* grandes o paisajes de pérdida muy irregulares para estabilizar los primeros pasos antes de acelerar.
4. **Reinicios Cálidos (`CosineAnnealingWarmRestarts`) y `1cycle` (`OneCycleLR`):** Aumentan temporalmente $\eta$ de forma cíclica o en pico intermedio para ayudar al optimizador a escapar de mesetas y alcanzar una convergencia acelerada (*super-convergence*).

```python
import torch

# Ejemplo de uso combinado: optimizador AdamW + programación adaptativa por validación
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.01)
scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
    optimizer, mode="min", patience=5, factor=0.1
)
```


### 🖥️ Ejemplos

#### Descenso de gradiente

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



### Programación Dinámica

Mantener un *learning rate* constante elevado durante todo el entrenamiento permite avanzar rápido al principio, pero provoca que los pesos reboten alrededor del óptimo (o amplifiquen el sobreajuste) en las épocas finales. Al comenzar con una tasa relativamente alta y reducirla de forma controlada, el optimizador logra un progreso inicial veloz y luego afina los parámetros con precisión sobre el mínimo:

* **`CosineAnnealingLR`:** Modula la tasa de aprendizaje siguiendo una curva coseno suave desde $\eta_{\max}$ hasta $\eta_{\min}$, manteniendo el *learning rate* relativamente alto durante gran parte del entrenamiento y reduciéndolo con suavidad hacia el final:
  $$
  \eta_t = \eta_{\min} + \frac{1}{2}\left(\eta_{\max} - \eta_{\min}\right)\left(1 + \cos\!\left(\frac{t}{T_{\max}}\pi\right)\right)
  $$
  donde $\eta_{\max}$ es la tasa inicial del optimizador, $\eta_{\min}$ el límite inferior (`eta_min`), $t$ la época actual y $T_{\max}$ el horizonte total de épocas (`T_max`).

* **`ReduceLROnPlateau`:** A diferencia del recocido por coseno —que exige fijar $T_{\max}$ de antemano—, este programador adaptativo monitorea una métrica de validación (como `val_loss` con `mode="min"`) y multiplica la tasa de aprendizaje por `factor` únicamente cuando la métrica deja de mejorar durante `patience` épocas consecutivas.



### 🖥️ Implementación

El siguiente experimento entrena un **Perceptrón Multicapa (MLP)** en PyTorch (`30 → 64 → 32 → 1`) sobre el dataset clínico real **Breast Cancer Wisconsin** (569 muestras, partición estratificada 75/25 y estandarización con `StandardScaler`), partiendo de **exactamente los mismos pesos iniciales** y $\eta_0 = 0{,}08$ (`SGD` con `momentum=0.9`) durante 80 épocas para comparar las tres estrategias:

<details>
<summary>🖥️ Perceptrón Multicapa (MLP) en PyTorch</summary>

```python showLineNumbers
import copy
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# 1. Carga y preprocesamiento estratificado sin fuga de datos
X, y = load_breast_cancer(return_X_y=True)
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)

scaler = StandardScaler()
X_train_t = torch.tensor(scaler.fit_transform(X_train), dtype=torch.float32)
X_val_t = torch.tensor(scaler.transform(X_val), dtype=torch.float32)
y_train_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
y_val_t = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

train_loader = DataLoader(TensorDataset(X_train_t, y_train_t), batch_size=32, shuffle=True)

# 2. Arquitectura base e inicialización compartida
def crear_modelo():
    return nn.Sequential(
        nn.Linear(30, 64), nn.ReLU(),
        nn.Linear(64, 32), nn.ReLU(),
        nn.Linear(32, 1)
    )

torch.manual_seed(42)
pesos_iniciales = copy.deepcopy(crear_modelo().state_dict())
criterion = nn.BCEWithLogitsLoss()
N_EPOCHS, LR_INICIAL = 80, 0.08

def entrenar_estrategia(tipo_scheduler):
    torch.manual_seed(42)
    model = crear_modelo()
    model.load_state_dict(copy.deepcopy(pesos_iniciales))
    optimizer = torch.optim.SGD(model.parameters(), lr=LR_INICIAL, momentum=0.9)

    if tipo_scheduler == "constante":
        scheduler = None
    elif tipo_scheduler == "cosine":
        scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
            optimizer, T_max=N_EPOCHS, eta_min=1e-4
        )
    elif tipo_scheduler == "plateau":
        scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
            optimizer, mode="min", patience=6, factor=0.25
        )

    hist_val_loss, hist_lr = [], []

    for epoch in range(N_EPOCHS):
        model.train()
        for xb, yb in train_loader:
            optimizer.zero_grad()
            loss = criterion(model(xb), yb)
            loss.backward()
            optimizer.step()

        model.eval()
        with torch.no_grad():
            val_loss = criterion(model(X_val_t), y_val_t).item()

        hist_lr.append(optimizer.param_groups[0]["lr"])
        hist_val_loss.append(val_loss)

        # Actualización del scheduler al cierre de la época
        if tipo_scheduler == "cosine":
            scheduler.step()
        elif tipo_scheduler == "plateau":
            scheduler.step(val_loss)

    return hist_val_loss, hist_lr

loss_const, lr_const = entrenar_estrategia("constante")
loss_cos, lr_cos = entrenar_estrategia("cosine")
loss_plat, lr_plat = entrenar_estrategia("plateau")

# 3. Visualización comparativa sobre fondo blanco plano
epocas = np.arange(1, N_EPOCHS + 1)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.2), facecolor="white")

ax1.plot(epocas, loss_const, color="#d55e00", linestyle="--", linewidth=1.8, label="LR Constante (0.08)")
ax1.plot(epocas, loss_cos, color="#0072b2", linewidth=2.2, label="CosineAnnealingLR")
ax1.plot(epocas, loss_plat, color="#009e73", linewidth=2.2, label="ReduceLROnPlateau")
ax1.set_title("1. Pérdida de Validación (BCEWithLogitsLoss)", fontweight="bold")
ax1.set_xlabel("Época")
ax1.set_ylabel("Pérdida de Validación")
ax1.grid(True, linestyle=":", alpha=0.5)
ax1.spines[["top", "right"]].set_visible(False)
ax1.legend(frameon=True, facecolor="white")

ax2.plot(epocas, lr_const, color="#d55e00", linestyle="--", linewidth=1.8, label="LR Constante")
ax2.plot(epocas, lr_cos, color="#0072b2", linewidth=2.2, label="CosineAnnealingLR")
ax2.plot(epocas, lr_plat, color="#009e73", linewidth=2.2, drawstyle="steps-post", label="ReduceLROnPlateau")
ax2.set_title("2. Evolución de la Tasa de Aprendizaje (η)", fontweight="bold")
ax2.set_xlabel("Época")
ax2.set_ylabel("Learning Rate (η)")
ax2.grid(True, linestyle=":", alpha=0.5)
ax2.spines[["top", "right"]].set_visible(False)
ax2.legend(frameon=True, facecolor="white")

plt.tight_layout()
plt.savefig("dg_comparativa_lr.png")
plt.show()
```
</details>

![](img/dg_comparativa_lr.png)


#### Resultados

Se muestran el contraste directo entre las tres políticas:

| Estrategia de *Learning Rate* | Pérdida Final (Época 80) | Pérdida Mínima Alcanzada | Desviación Estándar (Últimas 20 Épocas) | *Learning Rate* Final |
| :--- | :---: | :---: | :---: | :---: |
| **LR Constante (`0,08`)** | `0,1727` | `0,0708` | `0,0031` | `0,08000` |
| **`CosineAnnealingLR`** | `0,1365` (**-21,0%**) | `0,0708` | `0,0006` | `0,00013` |
| **`ReduceLROnPlateau`** | **`0,0922`** (**-46,6%**) | `0,0708` | **`0,0000`** | `< 0,00001` |

* **Panel 1 (Pérdida de Validación):** Durante las primeras 10 épocas, las tres curvas descienden de forma idéntica hasta un mínimo cercano a `0,0708`. A partir de la época 15, el **LR Constante** sigue dando pasos de `0,08` y comienza a sobreajustar y oscilar hacia arriba hasta terminar en `0,1727`. **`CosineAnnealingLR`** atenúa esa deriva conforme se cierra la curva coseno (estabilizándose en `0,1365`), mientras que **`ReduceLROnPlateau`** detecta la meseta temprana, recorta $\eta$ de inmediato y congela el modelo en **`0,0922`** (una pérdida final **46,6% menor** que con LR constante).

* **Panel 2 (Evolución de $\eta$):** Contrasta la línea horizontal rígida del LR constante frente a la caída continua y suave del coseno y los escalones discretos de `ReduceLROnPlateau` cada vez que transcurren 6 épocas sin mejora en validación.

### Como detener entrenamiento

Para profundizar en este flujo, se puede combinar **ReduceLROnPlateau** con **EarlyStopping** (guardando el mejor checkpoint de pesos en la época óptima) para detener el entrenamiento justo en ese mínimo de 0,0708 antes de que aparezca el sobreajuste.


En el experimento anterior observamos que `ReduceLROnPlateau` reduce la tasa de aprendizaje cuando la red deja de mejorar, evitando que los pesos sigan rebotando. Sin embargo, por sí solo **no detiene el entrenamiento**: si el mínimo real ocurrió temprano (por ejemplo, en la época 2) y el bucle continúa hasta la época 80, el modelo sigue consumiendo cómputo y puede terminar en un estado ligeramente peor.

Combinar **`ReduceLROnPlateau`** con **`EarlyStopping` y guardado de *checkpoint*** resuelve ambos problemas mediante un flujo coordinado:
1. **Fotografía del mejor estado (*Checkpoint*):** Cada vez que el error de validación logra un nuevo récord mínimo, se guarda una copia exacta de los pesos en memoria.

2. **Reducción del paso (*ReduceLROnPlateau*):** Si pasan algunas épocas sin superar ese récord (paciencia corta), el planificador recorta el *learning rate* para intentar afinar el descenso.

3. **Parada temprana (*EarlyStopping*):** Si tras un margen mayor de espera (paciencia larga) el error de validación sigue sin mejorar ni siquiera con el paso reducido, el entrenamiento se detiene y **restaura los pesos de la fotografía óptima**.



**Early Stopping** es una técnica de **regularización implícita** que interrumpe la optimización iterativa antes de que el modelo memorice el ruido del conjunto de entrenamiento, descrita por Geoffrey Hinton como un *"beautiful free lunch"* (*hermoso almuerzo gratis*) por su eficacia sin añadir penalizaciones algebraicas.

Sea $\boldsymbol{\theta}^{(t)}$ el vector de parámetros de la red en la época $t$ y $J_{\text{val}}(\boldsymbol{\theta}^{(t)})$ la pérdida evaluada sobre el conjunto de validación. El mecanismo combinado coordina dos reglas con paciencias jerárquicas ($P_{\text{LR}} < P_{\text{ES}}$):

1. **Regla de Checkpoint Óptimo y Parada Temprana:**
   $$
   t^* = \arg\min_{t} \, J_{\text{val}}\!\left(\boldsymbol{\theta}^{(t)}\right)
   $$
   $$
   \text{Detener en } t_{\text{stop}} \iff J_{\text{val}}\!\left(\boldsymbol{\theta}^{(t)}\right) \ge J_{\text{val}}\!\left(\boldsymbol{\theta}^{(t^*)}\right) - \delta \quad \forall \, t \in \{t^* + 1, \dots, t^* + P_{\text{ES}}\}
   $$
   Al detenerse, el modelo revierte sus pesos a $\boldsymbol{\theta}^* = \boldsymbol{\theta}^{(t^*)}$ mediante una copia profunda (`copy.deepcopy`).

2. **Regla de Ajuste de Tasa de Aprendizaje (`ReduceLROnPlateau`):**
   $$\eta \leftarrow \eta \cdot \gamma \quad \text{si } J_{\text{val}} \text{ no mejora durante } P_{\text{LR}} \text{ épocas consecutivas}$$

#### Explicación de los componentes:
* **$\boldsymbol{\theta}^{(t)}$ y $\boldsymbol{\theta}^*$:** Pesos sinápticos y sesgos en la época $t$, y configuración óptima restaurada al finalizar el entrenamiento.
* **$\delta$ (`min_delta`):** Margen mínimo de reducción exigido para considerar que el modelo realmente mejoró y no está oscilando por ruido numérico de los mini-lotes.
* **$P_{\text{LR}}$ y $P_{\text{ES}}$ (`patience`):** Ventanas de tolerancia. Se configura **$P_{\text{LR}} < P_{\text{ES}}$** (por ejemplo, $P_{\text{LR}} = 5$ y $P_{\text{ES}} = 14$) para darle oportunidad al modelo de aprovechar al menos una o dos reducciones de $\eta$ antes de abortar el entrenamiento.
* **$\gamma$ (`factor`):** Multiplicador de escala de `ReduceLROnPlateau` (ej. `0,25`).



#### Implementación

El siguiente script implementa una clase reutilizable `EarlyStoppingCheckpoint` acoplada a `ReduceLROnPlateau` sobre el mismo MLP (`30 → 64 → 32 → 1`) y el dataset clínico **Breast Cancer Wisconsin** ($N = 569$, partición estratificada 75/25, `SGD` con `lr=0.08` y `momentum=0.9`):

<details>
<summary>🖥️ Implementación de EarlyStoppingCheckpoint</summary>

```python showLineNumbers
import copy
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# 1. Datos y preprocesamiento estratificado
X, y = load_breast_cancer(return_X_y=True)
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)
scaler = StandardScaler()
X_train_t = torch.tensor(scaler.fit_transform(X_train), dtype=torch.float32)
X_val_t = torch.tensor(scaler.transform(X_val), dtype=torch.float32)
y_train_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
y_val_t = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

train_loader = DataLoader(TensorDataset(X_train_t, y_train_t), batch_size=32, shuffle=True)

# 2. Clase EarlyStopping con almacenamiento de mejores pesos (Rollback)
class EarlyStoppingCheckpoint:
    def __init__(self, patience=14, min_delta=1e-4):
        self.patience = patience
        self.min_delta = min_delta
        self.best_loss = float("inf")
        self.best_epoch = 0
        self.best_state_dict = None
        self.counter = 0
        self.early_stop = False

    def step(self, val_loss, model, epoch):
        if val_loss < self.best_loss - self.min_delta:
            self.best_loss = val_loss
            self.best_epoch = epoch
            self.best_state_dict = copy.deepcopy(model.state_dict())
            self.counter = 0
        else:
            self.counter += 1
            if self.counter >= self.patience:
                self.early_stop = True

# 3. Entrenamiento acoplado: ReduceLROnPlateau + EarlyStoppingCheckpoint
torch.manual_seed(42)
model = nn.Sequential(
    nn.Linear(30, 64), nn.ReLU(),
    nn.Linear(64, 32), nn.ReLU(),
    nn.Linear(32, 1)
)
criterion = nn.BCEWithLogitsLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.08, momentum=0.9)

# Paciencia LR (5) < Paciencia Early Stopping (14)
scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
    optimizer, mode="min", patience=5, factor=0.25
)
early_stopper = EarlyStoppingCheckpoint(patience=14, min_delta=1e-4)

hist_val, hist_lr = [], []
for epoch in range(1, 81):
    model.train()
    for xb, yb in train_loader:
        optimizer.zero_grad()
        loss = criterion(model(xb), yb)
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.no_grad():
        val_loss = criterion(model(X_val_t), y_val_t).item()

    hist_val.append(val_loss)
    hist_lr.append(optimizer.param_groups["lr"])

    scheduler.step(val_loss)
    early_stopper.step(val_loss, model, epoch)
    if early_stopper.early_stop:
        print(f"Parada temprana activada en época {epoch}.")
        break

# Restauración obligatoria de los pesos óptimos
model.load_state_dict(early_stopper.best_state_dict)
print(f"Pesos restaurados de la época {early_stopper.best_epoch} (Val Loss: {early_stopper.best_loss:.4f})")

# 4. Visualización rápida de la pérdida de validación
fig, ax = plt.subplots(figsize=(8, 4.5), facecolor="white")
epocas = np.arange(1, len(hist_val) + 1)
ax.plot(epocas, hist_val, color="#009e73", linewidth=2.2, label="Val Loss")
ax.axvline(early_stopper.best_epoch, color="#0072b2", linestyle=":", label=f"Checkpoint (Época {early_stopper.best_epoch})")
ax.axvline(len(hist_val), color="#d55e00", linestyle="--", label=f"Parada (Época {len(hist_val)})")
ax.set_title("Entrenamiento con ReduceLROnPlateau + EarlyStopping", fontweight="bold")
ax.set_xlabel("Época")
ax.set_ylabel("Pérdida de Validación")
ax.grid(True, linestyle=":", alpha=0.5)
ax.legend()
plt.tight_layout()
plt.show()
```
</details>

![](img/dg_reduce_early_stop.png)

| Estrategia | Épocas Ejecutadas | Época Óptima ($t^*$) | Pérdida Final en Validación | Reducción vs. LR Constante |
| :--- | :---: | :---: | :---: | :---: |
| **LR Constante (`0,08`)** | 80 | 2 | `0,1727` | Base |
| **Solo `ReduceLROnPlateau`** | 80 | 2 | `0,0904` | **-47,7%** |
| **`ReduceLROnPlateau` + `EarlyStopping`** | **16** (**-80% cómputo**) | **2** | **`0,0708`** | **-59,0%** |

* **Panel 1 (Pérdida de Validación):** Al no detenerse, incluso `ReduceLROnPlateau` termina en `0,0904` tras recorrer 80 épocas. Al acoplar `EarlyStoppingCheckpoint`, el optimizador prueba una reducción de $\eta$ (de `0,08` a `0,02` en la época 9 y a `0,005` en la 16) y, al confirmar que el mínimo de **`0,0708`** de la época 2 no se supera tras 14 épocas de paciencia, detiene el bucle en la **época 16** (ahorrando el **80% de las épocas**) y restaura el *checkpoint* exacto de `0,0708` (una pérdida final **59% menor** que con LR constante).
* **Panel 2 (Evolución de $\eta$):** Ilustra cómo el recorte de tasa de aprendizaje ocurre justo antes de la línea vertical de parada temprana, garantizando que el algoritmo haya intentado descender con pasos más finos antes de concluir el entrenamiento.




## **Descenso estocástico**

En el modelo anterior (Descenso de Gradiente por lotes o *Batch GD*), antes de dar un solo paso cuesta abajo, el excursionista tenía que consultar un mapa gigante con la pendiente de **todas** las posiciones de la montaña al mismo tiempo. Si el conjunto de datos tiene millones de registros, calcular ese promedio completo para dar un único paso vuelve el proceso sumamente lento.

El **Descenso de Gradiente Estocástico (SGD, *Stochastic Gradient Descent*)** adopta la estrategia opuesta:
1. **Elige una sola observación al azar** del conjunto de entrenamiento (un único dato) y calcula hacia dónde apunta la pendiente usando exclusivamente ese ejemplo.
2. **Da un paso de inmediato** actualizando los pesos del modelo sin esperar a revisar el resto de los datos.
3. **Repite el proceso** tomando otra muestra aleatoria en el siguiente instante.

Como cada paso se decide con un solo dato, la trayectoria deja de ser una línea recta suave y se vuelve un **camino errático y zigzagueante**. Sin embargo, cada actualización es tan rápida que avanza hacia la zona del valle mucho antes de que el método tradicional haya terminado de dar su primer paso. Además, ese "traqueteo" aleatorio le da una ventaja inesperada: si cae en un pequeño hoyo del terreno (**mínimo local**), los saltos bruscos le ayudan a brincar fuera de él y seguir buscando el fondo real (**mínimo global**).


### Definición

Propuesto conceptualmente en el marco de la aproximación estocástica de **Robbins y Monro (1951)**, el **Descenso de Gradiente Estocástico (SGD)** es una variante iterativa u *online* de optimización de primer orden. En lugar de evaluar el gradiente exacto de la función de coste empírica sobre las $N$ muestras totales, SGD aproxima dicho gradiente utilizando una **única observación** $(x^{(i)}, y^{(i)})$ seleccionada aleatoriamente en cada iteración.

#### Regla de Actualización General
En la iteración $t$, dada una observación aleatoria $i$, el vector de parámetros $\boldsymbol{\theta}$ se actualiza mediante:

$$
\boldsymbol{\theta}^{(t+1)} = \boldsymbol{\theta}^{(t)} - \eta_t \, \nabla_{\boldsymbol{\theta}} \mathcal{L}\!\left(\boldsymbol{\theta}^{(t)}; \, x^{(i)}, y^{(i)}\right)
$$

#### Caso Particular: Regresión Lineal con Error Cuadrático
Cuando aplicamos SGD para minimizar el error cuadrático sobre una única instancia $(x^{(i)}, y^{(i)})$ con predicción $\hat{y}^{(i)} = \boldsymbol{\theta}^T \mathbf{x}^{(i)}$, el gradiente instantáneo omite la sumatoria sobre todo el dataset:

$$
\theta_j^{(t+1)} = \theta_j^{(t)} - \eta_t \left(\hat{y}^{(i)} - y^{(i)}\right) x_j^{(i)}
$$

#### Explicación de los Componentes:
* **$\boldsymbol{\theta}^{(t)}$:** Vector de parámetros (pesos sinápticos y sesgo) del modelo en el paso $t$.
* **$\mathcal{L}(\boldsymbol{\theta}^{(t)}; x^{(i)}, y^{(i)})$:** Función de pérdida evaluada **únicamente** sobre la $i$-ésima muestra de entrenamiento (en contraste con el promedio global $J(\boldsymbol{\theta})$ del método por lotes).
* **$\nabla_{\boldsymbol{\theta}} \mathcal{L}$:** Estimación ruidosa pero insesgada del gradiente real; apunta en promedio en dirección opuesta al mínimo, aunque individualmente presente alta varianza.
* **$\eta_t$ (*eta*):** **Tasa de aprendizaje (*learning rate*)** en el paso $t$. A diferencia de Batch GD, en SGD suele decrecer con el tiempo para estabilizar la convergencia.
* **$\left(\hat{y}^{(i)} - y^{(i)}\right) x_j^{(i)}$:** Contribución instantánea del error de predicción ponderada por el valor de la $j$-ésima característica $x_j^{(i)}$.



### Propiedades 
**Requisitos Operativos del SGD**

Para que SGD converja de manera confiable y no oscile indefinidamente, la ingeniería de datos impone cuatro prácticas obligatorias:

#### A. Aleatorización y Barajado (*Shuffling* / Supuesto IID)
Las instancias de entrenamiento deben ser **independientes e idénticamente distribuidas (IID)** para garantizar que, en promedio, los pasos empujen hacia el óptimo global. Si los datos están ordenados (por ejemplo, todos los registros de una clase seguidos de los de otra) y no se mezclan, SGD optimizará primero para un grupo y luego para el siguiente sin lograr estabilizarse. Por ello, se debe **barajar el conjunto de entrenamiento al inicio de cada época** para evitar ciclos repetitivos.

#### B. Programación de la Tasa de Aprendizaje (*Learning Schedule*)
Debido a la naturaleza aleatoria del algoritmo, una vez que SGD se acerca al mínimo global con una tasa fija, **seguirá rebotando a su alrededor y nunca se detendrá exactamente en el óptimo**. La solución consiste en reducir gradualmente $\eta$ conforme avanzan las iteraciones (enfriamiento o *annealing*):

$$
\eta(t) = \frac{t_0}{t + t_1}
$$

* Si $\eta$ se reduce **demasiado rápido**, el algoritmo puede congelarse a mitad de camino o quedar atrapado en un mínimo local.
* Si $\eta$ se reduce **demasiado lento**, saltará alrededor del mínimo durante mucho tiempo y terminará en una solución subóptima si se detiene el entrenamiento antes de tiempo.
* Cuando $\eta_t$ sigue una secuencia decreciente adecuada, la tasa de convergencia promedio hacia el óptimo es de orden $\mathcal{O}(1/n)$.

#### C. Estandarización Obligatoria (*Feature Scaling*)
Al igual que Batch GD, SGD es **altamente sensible a la escala de las variables predictoras**. Si las características tienen rangos muy dispares, la superficie de coste se deforma en un valle alargado que amplifica las oscilaciones estocásticas. Es indispensable escalar los datos (por ejemplo, con `StandardScaler`, $\mu=0, \sigma=1$) antes de entrenar.

#### D. Capacidad *Out-of-Core* y Aprendizaje en Línea (*Online Learning*)
Dado que SGD solo necesita **una instancia en memoria RAM a la vez**, es el algoritmo ideal cuando el conjunto de datos es demasiado masivo para caber en la memoria del computador (*out-of-core*) o cuando los datos llegan en flujo continuo (*streaming*) y el modelo debe actualizarse sobre la marcha. En datasets muy grandes, suele alcanzar coeficientes muy competitivos con tan solo **1 a 10 pasadas (épocas)** completas sobre los datos.



#### Batch GD vs. SGD vs. Mini-Batch GD

```
    Batch GD (N muestras)          SGD (1 muestra)           Mini-Batch GD (K muestras)
   ┌──────────────────────┐     ┌──────────────────────┐     ┌──────────────────────┐
   │ Trayectoria suave y  │     │ Trayectoria ruidosa  │     │ Equilibrio óptimo:   │
   │ determinista.        │     │ en zigzag.           │     │ aprovecha GPU/SIMD.  │
   │ Lento si N es grande.│     │ Muy rápido; escapa   │     │ Estándar en Deep     │
   │ Se detiene en mínimo.│     │ de mínimos locales.  │     │ Learning moderno.    │
   └──────────────────────┘     └──────────────────────┘     └──────────────────────┘
```

| Criterio Técnico | Batch Gradient Descent | Stochastic Gradient Descent (SGD) | Mini-Batch Gradient Descent |
| :--- | :---: | :---: | :---: |
| **Muestras por actualización** | Todo el dataset ($N$) | **1 sola muestra aleatoria** | Subconjunto pequeño ($K$, ej. 32, 64) |
| **Velocidad con $N$ masivo** | Lento | **Muy rápido** | **Muy rápido (vectorizado/GPU)** |
| **Trayectoria de convergencia** | Suave, estable y determinista | Ruidosa y oscilante | Moderadamente ruidosa |
| **Estabilización en el mínimo** | Se detiene exactamente en el mínimo | Rebota alrededor del mínimo (requiere *learning schedule*) | Rebota cerca del mínimo (menor radio que SGD) |
| **Escape de mínimos locales** | Bajo (puede quedar atrapado) | **Alto** (el ruido ayuda a saltar) | Intermedio |
| **Soporte *Out-of-Core* / *Online*** | No | **Sí** | **Sí** |
| **Requiere escalado de variables** | Sí | **Sí** | **Sí** |

---

### 🖥️ Implementación SGD

El siguiente código implementa **SGD desde cero** con un *learning schedule* decreciente para ajustar una Regresión Lineal, lo contrasta con la clase `SGDRegressor` de `scikit-learn` y genera una visualización gráfica comparando la trayectoria de los parámetros y las primeras actualizaciones sobre la nube de datos:

<details>
<summary>🖥️ Descenso de gradiente estocástico (SGD)</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import SGDRegressor

# ==============================================================================
# 1. GENERACIÓN DE DATOS SINTÉTICOS (REGRESIÓN LINEAL)
# ==============================================================================
rng = np.random.default_rng(seed=42)
m = 100
X = 2 * rng.random((m, 1))
y = 4 + 3 * X + rng.standard_normal((m, 1))  # Relación real: y = 4 + 3x + ruido

# Añadir término de sesgo x0 = 1 a cada instancia
X_b = np.c_[np.ones((m, 1)), X]

# ==============================================================================
# 2. IMPLEMENTACIÓN DE SGD DESDE CERO CON LEARNING SCHEDULE
# ==============================================================================
n_epochs = 50
t0, t1 = 5, 50  # Hiperparámetros del learning schedule

def learning_schedule(t):
    return t0 / (t + t1)

theta_sgd = rng.standard_normal((2, 1))  # Inicialización aleatoria
historial_theta_sgd = [theta_sgd.ravel().copy()]
primeras_rectas = []

for epoch in range(n_epochs):
    for i in range(m):
        # Seleccionar una instancia aleatoria (enfoque estocástico)
        random_index = rng.integers(m)
        xi = X_b[random_index:random_index + 1]
        yi = y[random_index:random_index + 1]
        
        # Calcular gradiente con una sola instancia (factor 2 por derivada de MSE)
        gradients = 2 * xi.T @ (xi @ theta_sgd - yi)
        eta = learning_schedule(epoch * m + i)
        theta_sgd = theta_sgd - eta * gradients
        
        historial_theta_sgd.append(theta_sgd.ravel().copy())
        if epoch == 0 and i < 15:
            primeras_rectas.append(theta_sgd.ravel().copy())

historial_theta_sgd = np.array(historial_theta_sgd)

# ==============================================================================
# 3. REFERENCIA: BATCH GRADIENT DESCENT Y SCIKIT-LEARN SGDRegressor
# ==============================================================================
# A) Batch GD para comparar trayectoria
theta_bgd = np.array([[-1.0], [0.5]])
historial_theta_bgd = [theta_bgd.ravel().copy()]
for _ in range(150):
    gradients_bgd = (2 / m) * X_b.T @ (X_b @ theta_bgd - y)
    theta_bgd = theta_bgd - 0.1 * gradients_bgd
    historial_theta_bgd.append(theta_bgd.ravel().copy())
historial_theta_bgd = np.array(historial_theta_bgd)

# B) SGDRegressor nativo de Scikit-Learn
sgd_reg = SGDRegressor(
    max_iter=1000, tol=1e-5, penalty=None,
    eta0=0.01, n_iter_no_change=100, random_state=42
)
sgd_reg.fit(X, y.ravel())

print(f"SGD desde cero (50 épocas) -> Intercepto: {theta_sgd[0, 0]:.4f}, Pendiente: {theta_sgd[1, 0]:.4f}")
print(f"Scikit-Learn SGDRegressor  -> Intercepto: {sgd_reg.intercept_[0]:.4f}, Pendiente: {sgd_reg.coef_[0]:.4f}")

# ==============================================================================
# 4. VISUALIZACIÓN GRÁFICA (FONDO BLANCO Y PLANO)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.2), facecolor="white")

# --- Panel 1: Primeros 15 pasos estocásticos en la primera época ---
ax1.set_facecolor("white")
ax1.scatter(X, y, color="#7f8c8d", alpha=0.65, s=35, label="Datos observados ($y$)")
X_linea = np.linspace(X.min(), X.max(), 100)
for idx, th in enumerate(primeras_rectas):
    alpha_val = 0.25 + 0.05 * idx
    color_l = "#0072b2" if idx < len(primeras_rectas) - 1 else "#d55e00"
    estilo = "--" if idx == 0 else "-"
    etiqueta = "Paso 1 (Inicial)" if idx == 0 else ("Paso 15 (Época 1)" if idx == 14 else None)
    ax1.plot(X_linea, th[0] + th[1] * X_linea, color=color_l, alpha=alpha_val,
             linestyle=estilo, linewidth=1.8, label=etiqueta)

ax1.set_title("1. Primeros 15 Pasos de SGD (Irregularidad Inicial)", fontsize=11.5, fontweight="bold")
ax1.set_xlabel("Variable Predictora ($x_1$)", fontsize=10.5)
ax1.set_ylabel("Variable Objetivo ($y$)", fontsize=10.5)
ax1.set_ylim(0, 14)
ax1.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.legend(loc="upper left", frameon=True, facecolor="white", fontsize=9)

# --- Panel 2: Trayectoria en el espacio de parámetros (Batch GD vs SGD) ---
ax2.set_facecolor("white")
ax2.plot(historial_theta_sgd[:400, 0], historial_theta_sgd[:400, 1],
         color="#d55e00", alpha=0.75, linewidth=1.1, marker=".", markersize=3,
         label="SGD (Trayectoria estocástica ruidosa)")
ax2.plot(historial_theta_bgd[:, 0], historial_theta_bgd[:, 1],
         color="#0072b2", linewidth=2.4, marker="o", markersize=3.5,
         label="Batch GD (Trayectoria suave hacia el mínimo)")
ax2.scatter(theta_bgd[0, 0], theta_bgd[1, 0], color="#009e73", s=120,
            marker="*", zorder=6, label="Óptimo Convergente")

ax2.set_title("2. Trayectoria en el Espacio de Parámetros ($\\theta_0$ vs $\\theta_1$)", fontsize=11.5, fontweight="bold")
ax2.set_xlabel("Intercepto ($\\theta_0$)", fontsize=10.5)
ax2.set_ylabel("Pendiente ($\\theta_1$)", fontsize=10.5)
ax2.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.legend(loc="lower right", frameon=True, facecolor="white", fontsize=9)

plt.tight_layout()
plt.savefig("dg_sgd_vs_bgd.png")
plt.show()
```
</details>

![](img/dg_sgd_vs_bgd.png)


## **Regresión lineal**

Imagina que tienes una nube de puntos dibujada en un gráfico —por ejemplo, la superficie en metros cuadrados de distintas viviendas frente a su precio de venta— y deseas trazar una **línea recta** que pase lo más cerca posible de todos ellos. 

Como al principio no sabes cuál es la recta ideal, aplicas una estrategia de prueba y error guiada:
1. **Punto de partida:** Colocas la recta totalmente horizontal en el suelo (con altura e inclinación iniciales en cero) o en una posición aleatoria.
2. **Medición del fallo:** Mides la distancia vertical (el error) entre cada punto real y tu recta actual.
3. **Pequeño ajuste:** Cambias ligeramente la altura (intercepto) y la inclinación (pendiente) de la recta en la dirección que reduce esa distancia promedio.
4. **Repetición:** Repites este ajuste cientos de veces hasta que la recta encaja justo en el centro de la tendencia de los datos y el error deja de bajar.



En la **Regresión Lineal Simple**, se modela la relación continua entre una variable predictora $x$ y una variable objetivo $y$ mediante la ecuación $\hat{y} = \theta_0 + \theta_1 x$ (generalizable a múltiples variables como $y = w_0 + w_1 x_1 + \dots + w_n x_n$).

Aunque es posible hallar los parámetros óptimos de forma analítica mediante la **Ecuación Normal**, ese enfoque requiere invertir matrices con una complejidad computacional casi cúbica, $\mathcal{O}(n^3)$. Cuando el conjunto de datos posee cientos de miles de características o demasiados registros para caber en memoria, invertir matrices resulta prohibitivo. 

El **Descenso de Gradiente por lotes (*Batch Gradient Descent*)** resuelve esto de forma iterativa minimizando la función de coste del **Error Cuadrático Medio (MSE)**. Una propiedad matemática fundamental de este problema es que el MSE en regresión lineal define una función **estrictamente convexa** (con forma de "cuenco" continuo, sin cambios abruptos de pendiente). Esto garantiza que **no existen mínimos locales**, sino un **único mínimo global** al que el algoritmo convergerá siempre que la tasa de aprendizaje no sea excesiva.



### El Algoritmo Paso a Paso

Para un conjunto de $N$ observaciones de entrenamiento $(x^{(i)}, y^{(i)})$, el algoritmo ejecuta cinco pasos secuenciales:

#### Paso 1: Inicialización de Parámetros
Se asignan valores iniciales a los parámetros $\theta_0$ (intercepto) y $\theta_1$ (pendiente), habitualmente en `0.0` o mediante valores aleatorios pequeños.

#### Paso 2: Predicción y Evaluación de la Función de Coste (MSE)
Con los parámetros actuales de la iteración $t$, se calculan las predicciones y se mide el error cuadrático promedio:

$$
J(\theta_0, \theta_1) = \frac{1}{2N} \sum_{i=1}^{N} \left( \hat{y}^{(i)} - y^{(i)} \right)^2, \qquad \text{donde} \quad \hat{y}^{(i)} = \theta_0 + \theta_1 x^{(i)}
$$

* **$\theta_0$ y $\theta_1$:** Intercepto (sesgo o corte con el eje vertical) y pendiente (peso de la variable $x$), respectivamente.
* **$\hat{y}^{(i)} - y^{(i)}$:** Error residual individual entre la predicción del modelo y el valor real de la muestra $i$.
* **Factor $\frac{1}{2N}$:** Promedia el error sobre las $N$ muestras; el $\frac{1}{2}$ se incluye por conveniencia algebraica para cancelar el exponente $2$ al derivar.

#### Paso 3: Cálculo del Vector Gradiente (Derivadas Parciales)
Para saber en qué dirección y proporción debemos modificar cada parámetro para reducir el error, se calculan las derivadas parciales de $J$ respecto a $\theta_0$ y $\theta_1$:

$$
\frac{\partial J}{\partial \theta_0} = \frac{1}{N} \sum_{i=1}^{N} \left( \hat{y}^{(i)} - y^{(i)} \right), \qquad \qquad \frac{\partial J}{\partial \theta_1} = \frac{1}{N} \sum_{i=1}^{N} \left( \hat{y}^{(i)} - y^{(i)} \right) x^{(i)}
$$

* **$\frac{\partial J}{\partial \theta_0}$ y $\frac{\partial J}{\partial \theta_1}$:** Indican cuánto cambia el error global ante variaciones infinitesimales del intercepto y de la pendiente. Geométricamente, el vector gradiente apunta en la dirección de **máximo ascenso** del error. *(Nota: en su forma matricial general para $n$ variables, $\nabla_\theta J(\theta) = \frac{1}{N} X^T (X\theta - y)$, o $\frac{2}{m} X^T(X\theta - y)$ si no se incluye el $\frac{1}{2}$).*

#### Paso 4: Actualización Simultánea de Parámetros
Para descender por la superficie de coste, nos movemos en **sentido contrario al gradiente** multiplicado por la tasa de aprendizaje $\eta$:

$$
\theta_0^{(t+1)} = \theta_0^{(t)} - \eta \, \frac{\partial J}{\partial \theta_0}, \qquad \qquad \theta_1^{(t+1)} = \theta_1^{(t)} - \eta \, \frac{\partial J}{\partial \theta_1}
$$

* **$\eta$ (*eta*):** **Tasa de aprendizaje (*learning rate*)**, escalar positivo que determina el tamaño del paso en cada iteración. Si $\eta$ es muy pequeño, el algoritmo tardará demasiadas iteraciones en converger; si es demasiado grande, saltará de un lado al otro del valle provocando oscilaciones o divergencia.
* **Actualización simultánea:** Ambos parámetros deben actualizarse a la vez utilizando los gradientes calculados antes de pasar a la siguiente evaluación.

#### Paso 5: Iteración por Épocas y Escalamiento
Cada pasada completa sobre las $N$ muestras de entrenamiento constituye una **época** (*epoch*). Se repiten los pasos 2 a 4 hasta que el coste alcance el mínimo global o la mejora entre épocas sea despreciable. 

:::info
**Regla práctica de ingeniería:** Si trabajas con múltiples variables predictoras que tienen escalas numéricas dispares, es fundamental **estandarizar las características** ($\mu = 0, \sigma = 1$) antes de ejecutar el descenso. De lo contrario, la superficie de coste se alarga como un cuenco estrecho y el algoritmo oscila en zigzag, ralentizando la convergencia.
:::

### 🖥️ Ejemplo

El siguiente código implementa una **Regresión Lineal entrenada mediante Descenso de Gradiente por lotes** utilizando únicamente `numpy` (sin librerías de Machine Learning), y grafica tanto la evolución progresiva de la recta como la curva de descenso del coste MSE:

<details>
<summary>🖥️ Regresión lineal con Descenso de Gradiente</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# 1. GENERACIÓN DE DATOS SINTÉTICOS
# ==============================================================================
np.random.seed(42)
N = 80
X = np.linspace(0, 10, N)
# Relación subyacente real: y = 4.0 + 2.5 * x + ruido gaussiano
y = 4.0 + 2.5 * X + np.random.normal(0, 2.2, N)

# ==============================================================================
# 2. DESCENSO DE GRADIENTE PARA REGRESIÓN LINEAL DESDE CERO
# ==============================================================================
theta_0, theta_1 = 0.0, 0.0   # Paso 1: Inicialización en cero
eta = 0.025                   # Tasa de aprendizaje (learning rate)
epocas = 120                  # Número de pasadas completas (epochs)

historial_coste = []
historial_rectas = []
epocas_a_graficar = [0, 20, 40, 60, 80, 100, 120]

for epoca in range(epocas + 1):
    # Paso 2: Predicción y cálculo del coste MSE
    y_pred = theta_0 + theta_1 * X
    coste = (1.0 / (2.0 * N)) * np.sum((y_pred - y) ** 2)
    historial_coste.append(coste)
    
    if epoca in epocas_a_graficar:
        historial_rectas.append((epoca, theta_0, theta_1))
    
    # Paso 3: Cálculo de las derivadas parciales (gradientes)
    grad_0 = (1.0 / N) * np.sum(y_pred - y)
    grad_1 = (1.0 / N) * np.sum((y_pred - y) * X)
    
    # Paso 4: Actualización simultánea de parámetros
    theta_0 = theta_0 - eta * grad_0
    theta_1 = theta_1 - eta * grad_1

print(f"Parámetros finales tras {epocas} épocas -> theta_0: {theta_0:.4f}, theta_1: {theta_1:.4f}")
print(f"Coste MSE final: {historial_coste[-1]:.4f}")

# ==============================================================================
# 3. VISUALIZACIÓN GRÁFICA (FONDO BLANCO Y PLANO)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.2), facecolor="white")

# --- Panel 1: Evolución progresiva de la recta ---
ax1.set_facecolor("white")
ax1.scatter(X, y, color="#7f8c8d", alpha=0.65, s=36, label="Datos observados ($y$)")

colores = ["#d9534f", "#f0ad4e", "#5bc0de", "#337ab7", "#2ca02c"]
estilos = [":", "--", "-.", "--", "-"]

for (ep, b, m), col, est in zip(historial_rectas, colores, estilos):
    grosor = 2.6 if ep == 120 else 1.6
    ax1.plot(X, b + m * X, color=col, linestyle=est, linewidth=grosor,
             label=f"Época {ep}: $\\hat{{y}} = {b:.2f} + {m:.2f}x$")

ax1.set_title("1. Ajuste Progresivo de la Recta mediante Descenso de Gradiente",
              fontsize=11.5, fontweight="bold", pad=10)
ax1.set_xlabel("Variable Predictora ($x$)", fontsize=10.5)
ax1.set_ylabel("Variable Objetivo ($y$)", fontsize=10.5)
ax1.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.legend(loc="upper left", fontsize=8.8, frameon=True, facecolor="white")

# --- Panel 2: Curva de convergencia del coste MSE ---
ax2.set_facecolor("white")
ax2.plot(range(epocas + 1), historial_coste, color="#0072b2", linewidth=2.4)
ax2.set_title("2. Convergencia de la Función de Coste $J(\\theta_0, \\theta_1)$",
              fontsize=11.5, fontweight="bold", pad=10)
ax2.set_xlabel("Épocas de Entrenamiento", fontsize=10.5)
ax2.set_ylabel("Error Cuadrático Medio (MSE)", fontsize=10.5)
ax2.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("dg_ajuste_recta.png")
plt.show()
```
</details>

![](img/dg_ajuste_recta.png)

#### Interpretación
* **Ajuste de la recta (Panel 1):** Partiendo desde $\hat{y} = 0$ en la época `0`, las primeras iteraciones realizan rotaciones y elevaciones pronunciadas debido a que el error inicial es grande. Conforme la recta se acerca a la tendencia central hacia la época `120`, los pasos se vuelven más finos y los parámetros convergen hacia los valores reales subyacentes ($\theta_0 \approx 4.0$ y $\theta_1 \approx 2.5$).
* **Descenso del coste (Panel 2):** En una ejecución bien calibrada, la curva de coste decrece de forma monótona hasta estabilizarse en una meseta horizontal cerca del mínimo global. Si la curva creciera o oscilara bruscamente, sería señal directa de que la tasa de aprendizaje $\eta$ es demasiado alta y debe reducirse.


