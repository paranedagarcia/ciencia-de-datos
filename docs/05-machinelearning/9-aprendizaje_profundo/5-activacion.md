---
id: rna-activacion
title: "Funciones de activación"
sidebar_label: "📄 Funciones de activación"
description: "Funciones de activación"
hide_title: true
---
import YouTubeVideo from '@site/src/components/YouTubeVideo';

## **Funciones de activación**

Para entender qué es una **función de activación no lineal** y por qué es indispensable, consideremos la siguiente analogía algebraica:

* **La trampa del colapso lineal:**  
  Imagina que encadenas tres filtros de aumento de volumen en serie. El primer filtro duplica la señal ($2x$), el segundo la triplica ($3 \cdot [2x] = 6x$) y el tercero le suma cuatro ($6x + 4$). Aunque hayas conectado tres dispositivos distintos, la operación total se reduce a una única recta matemática:
  $$f(g(h(x))) = W_{\text{equivalente}} \cdot x + b_{\text{equivalente}}$$
  Si una red neuronal artificial utilizara únicamente multiplicaciones por pesos y sumas de sesgos, **apilar diez o cien capas ocultas equivaldría matemáticamente a tener una sola capa lineal**. La red sería incapaz de resolver problemas tan elementales como la compuerta lógica XOR o trazar fronteras de decisión curvas.
* **El interruptor o deformador de espacio:**  
  La **función de activación no lineal** actúa como una lente deformadora o un interruptor biológico. Se aplica a la salida de cada neurona para **curvar y quebrar el espacio geométrico**. Gracias a esta no linealidad intermedia, una red neuronal profunda deja de ser una simple regresión lineal múltiple y se convierte en un **aproximador universal de funciones**, con capacidad de amoldarse a cualquier patrón complejo de datos.


### La Neurona Artificial

En el grafo computacional de una red neuronal, cada neurona ejecuta su procesamiento en **dos etapas estrictas**:

```
  Entradas (x) ──► [ 1. Pre-activación Lineal: z = wᵀx + b ] ──► [ 2. Activación No Lineal: a = φ(z) ] ──► Salida (a)
```

1. **Pre-activación Lineal (Entrada Neta):**
   $$
   z = \sum_{i=1}^{m} w_i x_i + b = \mathbf{w}^T \mathbf{x} + b
   $$
2. **Activación de Salida:**
   $$
   a = \phi(z)
   $$

* **$\mathbf{x} = [x_1, \dots, x_m]^T$:** Vector con las señales de entrada provenientes de los datos o de la capa anterior.
* **$\mathbf{w} = [w_1, \dots, w_m]^T$:** Vector de pesos sinápticos que ponderan la relevancia de cada conexión.
* **$b$:** Término de sesgo (*bias*), que desplaza horizontalmente el punto de disparo de la neurona.
* **$z$:** Escalar resultante de la combinación afín ($z \in (-\infty, +\infty)$).
* **$\phi(\cdot)$:** **Función de activación**, mapeo no lineal continuo y diferenciable que transforma el valor real $z$ en la activación final $a$.

---

### Las funciones de activación

#### A. La Función Sigmoide (o Logística)

Históricamente inspirada en la saturación biológica del disparo neuronal, la función sigmoide comprime cualquier número real a un rango acotado de probabilidades estrictamente entre 0 y 1.

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

#### Explicación Simple de sus Componentes:
* **$z$:** Es la pre-activación lineal ($\mathbf{w}^T\mathbf{x} + b$).
* **$e$:** Base de los logaritmos naturales (constante de Euler $\approx 2,71828$).
* **$e^{-z}$:** Término exponencial decreciente. Si $z \to +\infty$, entonces $e^{-z} \to 0$ y $\sigma(z) \to 1$; si $z \to -\infty$, $e^{-z} \to +\infty$ y $\sigma(z) \to 0$.
* **Punto central:** En el origen ($z = 0$), $\sigma(0) = \frac{1}{1+1} = 0,5$.

#### Derivada Analítica y Limitación en Backpropagation:
$$
\sigma'(z) = \sigma(z) \cdot \big(1 - \sigma(z)\big) = a(1 - a)
$$
* **Rango de salida:** Intervalo abierto $(0, 1)$.
* **Derivada máxima:** Alcanza su valor máximo en $z = 0$, donde $\sigma'(0) = 0,5 \cdot (1 - 0,5) = \mathbf{0,25}$.
* **Patología (Desvanecimiento del Gradiente / *Vanishing Gradient*):** Para valores grandes de $|z|$ (por ejemplo, $|z| > 4$), la curva se aplana por completo (**zonas de saturación**) y su derivada se vuelve prácticamente cero ($\sigma'(z) \approx 0$). Durante la retropropagación, multiplicar derivadas $\le 0,25$ a través de múltiples capas consecutivas extingue el error hacia cero antes de llegar a las primeras capas.
* **Uso principal en la actualidad:** Capa de salida para **clasificación binaria**.



#### B. La Función Tangente Hiperbólica ($\tanh$)

Es una versión reescalada y antisimétrica de la función logística que extiende el rango de salida hacia valores negativos, con simetría centrada en el origen.

$$
\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}} = 2\sigma(2z) - 1
$$

#### Explicación Simple de sus Componentes:
* **$e^z - e^{-z}$:** Es el doble del seno hiperbólico ($\sinh$), que produce valores negativos cuando $z < 0$ y positivos cuando $z > 0$.
* **$e^z + e^{-z}$:** Es el doble del coseno hiperbólico ($\cosh$), factor de normalización que acota la amplitud.
* **Propiedad de antisimetría:** $\tanh(-z) = -\tanh(z)$.

#### Derivada Analítica y Ventaja sobre la Sigmoide:
$$
\tanh'(z) = 1 - \tanh^2(z) = 1 - a^2
$$
* **Rango de salida:** Intervalo abierto $(-1, 1)$.
* **Derivada máxima:** En el centro ($z = 0$), $\tanh'(0) = 1 - 0 = \mathbf{1,0}$.
* **Ventaja analítica:** Al estar **centrada en cero (*zero-centered*)**, las activaciones producidas hacia la siguiente capa tienen una media cercana a cero. Esto evita oscilaciones en zigzag durante la actualización del gradiente en capas intermedias.
* **Uso principal en la actualidad:** Compuertas de memoria en arquitecturas recurrentes (**RNN, LSTM y GRU**).



#### C. La Unidad Lineal Rectificada (ReLU — *Rectified Linear Unit*)

Introducida para resolver de raíz el desvanecimiento de gradiente, ReLU es hoy la función de activación estándar y por defecto en las capas ocultas del aprendizaje profundo.

$$
\text{ReLU}(z) = \max(0, z) = \begin{cases} z & \text{si } z \ge 0 \\ 0 & \text{si } z < 0 \end{cases}
$$

#### Explicación Simple de sus Componentes:
* **$\max(0, z)$:** Operación condicional por umbral que actúa como un filtro pasante: si la pre-activación es positiva, la deja pasar intacta; si es negativa, la trunca a cero.

#### Derivada y Eficiencia Computacional:
$$
\text{ReLU}'(z) = \begin{cases} 1 & \text{si } z > 0 \\ 0 & \text{si } z < 0 \\ \text{Indefinida (Subgradiente en }\text{)} & \text{si } z = 0 \end{cases}
$$
* **Rango de salida:** $[0, +\infty)$.
* **Por qué revolucionó el Deep Learning:**
  1. **Sin desvanecimiento del gradiente para $z > 0$:** La derivada es una constante exacta igual a **$1,0$**, permitiendo que el error fluya intacto a lo largo de decenas de capas ocultas.
  2. **Eficiencia de cómputo extrema:** No requiere calcular funciones trascendentes costosas como exponenciales ($e^z$); solo evalúa una simple comparación de signos a nivel de CPU/GPU.
  3. **Inducción de dispersión (*Sparsity*):** Al truncar a cero las entradas negativas, apaga un porcentaje sustancial de neuronas en cada pasada, generando representaciones dispersas más eficientes.
* **Limitación y Solución (*Dying ReLU*):** Si los pesos de una neurona se ajustan de modo que su entrada $z$ sea negativa para todas las muestras de entrenamiento, la neurona "muere" (emite salida cero y gradiente cero indefinidamente). Para evitarlo, se utilizan variantes como **Leaky ReLU**:
  $$
  \text{LeakyReLU}_{\alpha}(z) = \max(\alpha z, z) \quad \text{con } \alpha \approx 0,01
  $$
  Al introducir una pendiente leve en la zona negativa ($\alpha$), el gradiente nunca es nulo y la neurona conserva la capacidad de recuperarse.



### 🖥️ Implementación en Python

El siguiente código implementa y compara las tres funciones de activación junto con sus derivadas exactas sobre un lienzo con fondo blanco plano:

<details>
<summary>🖥️ Funciones de activación</summary>

```python showLineNumbers
"""
Geometría y Derivadas de las Funciones de Activación.
Programa: Ciencia e Ingeniería de Datos.
"""

import numpy as np
import matplotlib.pyplot as plt

# 1. Definición del rango de pre-activación neta (z)
z = np.linspace(-5, 5, 500)

# 2. Implementación vectorial de las funciones de activación
sigmoid = 1.0 / (1.0 + np.exp(-z))
tanh = np.tanh(z)
relu = np.maximum(0, z)
leaky_relu = np.where(z > 0, z, 0.1 * z)

# 3. Derivadas analíticas para el cálculo de gradientes
d_sigmoid = sigmoid * (1.0 - sigmoid)
d_tanh = 1.0 - tanh**2
d_relu = np.where(z > 0, 1.0, 0.0)
d_leaky_relu = np.where(z > 0, 1.0, 0.1)

# 4. Generación gráfica comparativa (Fondo blanco y paleta contrastada)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5.8), facecolor='white')

# --- Panel 1: Curvas de Activación phi(z) ---
ax1.set_facecolor('white')
ax1.plot(z, sigmoid, label=r'Sigmoide: $\sigma(z) = \frac{1}{1 + e^{-z}}$', color='#0072b2', lw=2.4)
ax1.plot(z, tanh, label=r'Tangente Hiperbólica: $\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}}$', color='#009e73', lw=2.4)
ax1.plot(z, relu, label=r'ReLU: $\max(0, z)$', color='#d55e00', lw=2.4)
ax1.plot(z, leaky_relu, label=r'Leaky ReLU ($\alpha=0.1$)', color='#e69f00', lw=1.8, linestyle='--')

ax1.axhline(0, color='black', lw=0.9, linestyle=':')
ax1.axvline(0, color='black', lw=0.9, linestyle=':')
ax1.set_xlim(-5, 5)
ax1.set_ylim(-1.5, 3.5)
ax1.set_title("1. Funciones de Activación No Lineales $\\phi(z)$\nMapeo de la Pre-activación $z$ a la Salida $a$",
              fontsize=11, fontweight='bold', pad=12)
ax1.set_xlabel(r"Entrada Neta / Pre-activación ($z = \mathbf{w}^T\mathbf{x} + b$)", fontsize=10.5)
ax1.set_ylabel(r"Activación de Salida ($a = \phi(z)$)", fontsize=10.5)
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.legend(loc='upper left', frameon=True, facecolor='white', fontsize=9.2)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# Anotaciones didácticas
ax1.text(3.0, 0.85, 'Saturación en +1', fontsize=8.5, color='#0072b2', fontweight='bold')
ax1.text(3.0, -0.85, 'Saturación en -1', fontsize=8.5, color='#009e73', fontweight='bold')
ax1.text(-4.2, 0.2, 'Zona de Cero (Sparsity)', fontsize=8.5, color='#d55e00', fontweight='bold')

# --- Panel 2: Derivadas Analíticas (Dinámica de Gradientes) ---
ax2.set_facecolor('white')
ax2.plot(z, d_sigmoid, label=r"Derivada Sigmoide: $\sigma'(z) \leq 0.25$", color='#0072b2', lw=2.4)
ax2.plot(z, d_tanh, label=r"Derivada Tanh: $\tanh'(z) \leq 1.0$", color='#009e73', lw=2.4)
ax2.plot(z, d_relu, label=r"Derivada ReLU: $\in \{0, 1\}$", color='#d55e00', lw=2.4)
ax2.plot(z, d_leaky_relu, label=r"Derivada Leaky ReLU: $\in \{0.1, 1\}$", color='#e69f00', lw=1.8, linestyle='--')

ax2.axhline(0, color='black', lw=0.9, linestyle=':')
ax2.axvline(0, color='black', lw=0.9, linestyle=':')
ax2.set_xlim(-5, 5)
ax2.set_ylim(-0.1, 1.25)
ax2.set_title("2. Derivadas Analíticas $\\phi'(z)$\nCapacidad de Transmisión del Gradiente en Backpropagation",
              fontsize=11, fontweight='bold', pad=12)
ax2.set_xlabel(r"Entrada Neta / Pre-activación ($z$)", fontsize=10.5)
ax2.set_ylabel(r"Gradiente Local ($\phi'(z)$)", fontsize=10.5)
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.legend(loc='upper right', frameon=True, facecolor='white', fontsize=9.2)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# Anotaciones sobre el desvanecimiento de gradiente
ax2.annotate('Pico Sigmoide max = 0.25\n(Desvanecimiento de Gradiente)',
             xy=(0, 0.25), xytext=(1.2, 0.42),
             arrowprops=dict(arrowstyle="->", color='#0072b2', lw=1.5),
             fontsize=8.5, fontweight='bold', color='#0072b2',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#e1f5fe', edgecolor='#0277bd'))

ax2.annotate('ReLU: Gradiente constante = 1.0\n(Sin desvanecimiento para z > 0)',
             xy=(2.5, 1.0), xytext=(0.5, 1.08),
             arrowprops=dict(arrowstyle="->", color='#d55e00', lw=1.5),
             fontsize=8.5, fontweight='bold', color='#d55e00',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#fbe9e7', edgecolor='#d55e00'))

fig.suptitle("Manual de Estudio: Geometría y Dinámica de Gradientes de las Funciones de Activación No Lineales",
             fontsize=12.5, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0.02, 1, 0.94])

plt.show()
```
</details>

![](img/rna-activacion-funciones.png)

#### Análisis del gráfico




1. **Panel 1 (Mapeo de Activaciones):**  
   * **Sigmoide (azul):** Curva suave en forma de "S" que confina la salida al intervalo $(0, 1)$.
   * **Tanh (verde):** Similar a la sigmoide pero simétrica respecto al origen, abarcando de $-1$ a $+1$ y cruzando en $(0, 0)$.
   * **ReLU (naranja):** Recta quebrada que apaga todo valor menor a cero ($a = 0$) y transmite de forma lineal cualquier valor positivo sin límite superior.
2. **Panel 2 (Capacidad de Transmisión del Gradiente):**  
   * Revela la razón por la cual **ReLU sustituyó a la Sigmoide en capas profundas**:  
     Para $z > 0$, la derivada de ReLU es **$1,0$ uniforme**; el gradiente no sufre atenuación alguna al viajar hacia atrás en retropropagación.
   * Por el contrario, la derivada de la Sigmoide tiene un pico máximo de apenas **$0,25$** que decae rápidamente hacia cero cuando $|z| > 2$. Multiplicar factores $\le 0,25$ en una red de 5 capas reduce la magnitud del gradiente a menos de $0,25^5 \approx 0,00097$, congelando el aprendizaje de los pesos iniciales.



### Cuadro comparativo

| Función de Activación | Rango de Salida | Derivada Máxima ($\phi'(0)$) | Ventaja Principal | Principal Desventaja | ¿Dónde se usa típicamente? |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Sigmoide ($\sigma$)** | $(0, 1)$ | $0,25$ | Mapeo probabilístico directo e interpretable. | Desvanecimiento de gradiente severo y salidas no centradas en cero. | **Capa de salida** en clasificación binaria. |
| **Tanh** | $(-1, 1)$ | $1,0$ | Centrada en cero; acelera la convergencia frente a sigmoide. | Se satura para $|z| > 3$, atenuando gradientes en redes profundas. | Capas ocultas de **redes recurrentes (RNN, LSTM, GRU)**. |
| **ReLU** | $[0, +\infty)$ | $1,0$ (para $z > 0$) | Gradiente constante $1$, cómputo ultrarrápido y evita saturación. | Problema de neuronas muertas (*Dying ReLU*) si caen en $z < 0$. | **Estándar por defecto** en capas ocultas (MLP, CNN). |
| **Leaky ReLU** | $(-\infty, +\infty)$ | $1,0$ (en $z > 0$), $\alpha$ (en $z < 0$) | Evita el apagado permanente de neuronas gracias a su fuga residual. | Requiere calibrar el hiperparámetro de fuga $\alpha$. | Capas ocultas donde se detecta alta tasa de neuronas muertas. |
