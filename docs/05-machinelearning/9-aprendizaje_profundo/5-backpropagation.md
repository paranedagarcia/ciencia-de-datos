---
id: backpropagation
title: "Backpropagation"
sidebar_label: "📄 Backpropagation"
description: "Backpropagation"
hide_title: true
---
import YouTubeVideo from '@site/src/components/YouTubeVideo';


## **Backpropagation**

![](img/rna-back.jpg)

:::info[🖥️ Código]
[![](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1r-RBXYylwFhjhxCFH385ucdrpSFgXbYj)
:::

De forma intuitiva, el aprendizaje mediante retropropagación funciona como un sistema de asignación de responsabilidades: primero la red realiza un intento de predicción hacia adelante; luego mide qué tan lejos estuvo de la respuesta correcta y, finalmente, viaja hacia atrás repartiendo la "culpa" del error entre todas las neuronas para ajustar ligeramente los pesos que más contribuyeron al fallo.

<YouTubeVideo id="boP3O89rErA" title="Redes Neuronales - Backpropagation" />



Para comprender qué es y cómo opera el algoritmo de **retropropagación (*Backpropagation*)**, resulta didáctico recurrir a la **analogía de una fábrica con una línea de producción jerárquica**:

```
    [Materia Prima] ──► [Operarios Base] ──► [Supervisores] ──► [Director Final] ──► Producto Terminado
      (Entradas x)      (Capa Oculta 1)     (Capa Oculta 2)     (Capa de Salida)       (Predicción ŷ)
                                                                       │
                                                            Medición de Tolerancia
                                                            (Producto Real vs. ŷ)
                                                                       │
    ◄─────────────────── REPARTO INVERSO DE LA CULPA (DELTAS δ) ───────┘
     (Ajuste de pesos)   (Ajuste de pesos)   (Ajuste de pesos)
```

* **El Flujo Hacia Adelante (*Forward Pass*):**  
  La fábrica recibe materia prima (las variables de entrada $x$). Los operarios base realizan una primera transformación y envían sus piezas a los supervisores; estos combinan los ensamblajes y entregan un reporte al director de control de calidad (la capa de salida), quien emite la pieza final terminada o predicción ($\hat{y}$).
* **El Cálculo del Fallo:**  
  Al contrastar la pieza final con el estándar exacto solicitado por el cliente (la etiqueta real $y$), se mide el error cometido mediante una **función de coste o pérdida**.
* **El Viaje Hacia Atrás (*Backward Pass*):**  
  Para evitar repetir el fallo, se debe corregir el trabajo de cada estación:
  1. El director examina su propio margen de error y determina cuánto se desvió.
  2. Luego, **reparte la responsabilidad hacia atrás**: si el director confió mucho en el criterio de un supervisor en particular (es decir, la conexión tenía un peso $w$ muy alto), a ese supervisor se le asigna una mayor cuota de la culpa.
  3. Los supervisores repiten el mismo reparto con los operarios de la primera estación, propagando el error en sentido inverso a través de los cables que los unían.
  4. Una vez que cada empleado conoce su grado exacto de desviación (su factor de error local **$\delta$**), ajusta la perilla de calibración de su máquina (los pesos y sesgos) mediante un paso de **Descenso de Gradiente**.

<iframe
  src="/ciencia-de-datos/files/backpropagation.html"
  title="Demo interactiva de Backpropagation"
  width="100%"
  height="720"
  style={{ border: 1 }}
  allowFullScreen
/>

### Definición técnica
**¿Qué es Backpropagation?**

Desde una perspectiva formal, **Backpropagation (retropropagación de errores)** es un algoritmo computacionalmente eficiente diseñado para evaluar el **vector gradiente de la función de pérdida con respecto a todos los parámetros libres (pesos y sesgos)** de una red neuronal artificial de múltiples capas.

* **Naturaleza Algorítmica:** Es una instancia especializada de la **diferenciación automática en modo reverso (*reverse-mode automatic differentiation*)** aplicada sobre grafos computacionales acíclicos dirigidos.  
* **Propósito en el Entrenamiento:** Backpropagation **no es el optimizador en sí mismo**, sino el mecanismo analítico que **calcula con exactitud las derivadas parciales**; una vez obtenidas estas derivadas, un algoritmo de optimización iterativo (como Descenso de Gradiente Estocástico, Momentum o Adam) actualiza numéricamente los parámetros para minimizar el coste global.
* **Ventaja Computacional:** Calcular las derivadas de izquierda a derecha (modo hacia adelante) exigiría costosas multiplicaciones matriz-matriz proporcionales a la cantidad de entradas y parámetros; el modo reverso opera multiplicando matrices por vectores de derecha a izquierda, permitiendo obtener el gradiente de todos los millones de parámetros de la red en **apenas dos pasadas (una hacia adelante y una hacia atrás)**.



### ¿Cómo se Determina Matemáticamente? 
**(Deducción Paso a Paso)**

Consideremos una red neuronal de $L$ capas densas con muestras de entrenamiento $(\mathbf{x}_n, \mathbf{y}_n)$. Para cada neurona $j$ en una capa arbitraria $l$, definimos su arquitectura operacional:

$$
z_j^{(l)} = \sum_{i=1}^{k_{l-1}} w_{ji}^{(l)} a_i^{(l-1)} + b_j^{(l)} = \mathbf{w}_j^{(l)T} \mathbf{a}^{(l-1)} + b_j^{(l)}
$$
$$
a_j^{(l)} = \phi\left(z_j^{(l)}\right)
$$

* **$a_i^{(l-1)}$:** Activación de salida de la neurona $i$ de la capa anterior (siendo $a_i^{(0)} = x_{ni}$ las entradas del dato).
* **$w_{ji}^{(l)}$:** Peso sináptico que conecta la neurona $i$ de la capa $l-1$ con la neurona $j$ de la capa $l$.
* **$b_j^{(l)}$:** Término de sesgo (*bias*) de la neurona.
* **$z_j^{(l)}$:** Pre-activación lineal o entrada neta (*net input*).
* **$\phi(\cdot)$:** Función de activación continua y diferenciable (como sigmoide, tanh o ReLU).
* **$a_j^{(l)}$:** Señal de activación no lineal emitida por la neurona.




### El error local
**Gradiente Intermedio ($\delta$)**


Para entender cómo se calcula el **error local** (también conocido como **gradiente intermedio** o simplemente **delta**), imagina una fábrica donde un producto atraviesa tres estaciones de trabajo antes de salir a la venta:
1. **La estación de entrada y primera mezcla** (capas iniciales).
2. **Los talleres de refinamiento intermedio** (capas ocultas).
3. **El taller de acabado final** (capa de salida).

Cuando el producto final no cumple con el estándar exigido por el cliente, no se puede culpar a ciegas a todos los operarios por igual. Se debe **recorrer la fábrica en sentido inverso**, calculando estación por estación qué tan responsable fue cada máquina de la falla observada.

Este proceso de asignación de culpas se ejecuta estrictamente en **tres etapas secuenciales**:


```
                       FLUJO DEL ERROR (DE DERECHA A IZQUIERDA)
 ┌─────────────────────────┐     ┌─────────────────────────┐     ┌─────────────────────────┐
 │        ETAPA 3          │     │        ETAPA 2          │     │        ETAPA 1          │
 │ Ajuste en las Conexiones│ ◄── │ Reparto a Capas Ocultas │ ◄── │ Génesis en la Salida    │
 │ (Calibrar los Pesos)    │     │ (Efecto Eco / Teléfono) │     │ (Comparar con la Meta)  │
 └─────────────────────────┘     └─────────────────────────┘     └─────────────────────────┘
```


#### Etapa 1: Medición y Génesis del Error en la Capa de Salida
* **¿Qué sucede aquí?**  
  Es el punto de partida del viaje inverso. La neurona del taller final acaba de emitir una predicción y la compara directamente con el valor real que debió haber producido.
* **¿Cómo se determina la responsabilidad de esta neurona?**  
  Se combinan dos factores simples:
  1. **La distancia directa al objetivo:** La diferencia numérica entre lo que la red dijo y lo que era verdad (el residuo). Si la red predijo un valor muy lejano, la alarma es grande; si estuvo muy cerca, la alarma es mínima.
  2. **La sensibilidad del interruptor (la activación):** La neurona evalúa si en ese momento su función de activación estaba en una zona plana (donde cualquier pequeño cambio no produce efecto) o en una zona empinada (donde un ajuste mínimo produce un cambio drástico).  
* **Resultado de la etapa:**  
  La neurona de salida obtiene su **cuota de error propia**, que representa exactamente cuánto debe corregirse su señal interna combinada antes de enviar el reclamo hacia atrás.


#### Etapa 2: Reparto Proporcional a las Capas Ocultas (El Efecto Eco)
* **¿Qué sucede aquí?**  
  Las neuronas intermedias no tienen ojos para ver el resultado final ni conocen la etiqueta real del cliente; están "a oscuras" dentro de la red. Solo saben que las neuronas de las capas superiores están descontentas y les envían sus reclamos.
* **¿Cómo se determina la culpa de una neurona oculta?**  
  La neurona oculta recoge los reclamos de todas las neuronas a las que ella alimentó hacia adelante, siguiendo dos criterios de justicia:
  1. **La fuerza del cable (el peso de la conexión):** Si una neurona de la capa siguiente cometió un error grande y estaba conectada a esta neurona oculta mediante un cable muy grueso o influyente (un peso alto), le transmite una porción mayor de su culpa. Si el cable era casi insignificante (un peso cercano a cero), casi no le traslada responsabilidad.
  2. **El filtro de compuerta propio:** Al igual que en la salida, la neurona oculta multiplica esa suma de reclamos recibidos por su propia sensibilidad de respuesta en ese momento. Si la neurona estaba "dormida" o saturada, frena el error y no lo deja pasar con fuerza; si estaba activa y despierta, deja que el reclamo continúe su viaje hacia las capas anteriores.
* **Resultado de la etapa:**  
  Cada neurona intermedia calcula su propio **error local**, acumulando la culpa combinada de todas las estaciones a las que prestó servicio.



#### Etapa 3: Conversión del Error en Ajuste Físico (Calibración de Pesos)
* **¿Qué sucede aquí?**  
  Una vez que cada neurona de la red (tanto de salida como ocultas) ya tiene asignada su cuota de error local, se llega al objetivo final del algoritmo: **decidir cómo girar cada perilla o peso sináptico individual**.
* **¿Cómo se determina el ajuste de cada cable?**  
  Para saber cuánto mover un peso específico que une dos neuronas, el algoritmo cruza únicamente dos datos locales:
  1. **La señal que venía viajando por el cable:** ¿Cuánta energía o activación envió la neurona de origen en el paso hacia adelante?
  2. **El error local de la neurona de destino:** ¿Qué tan culpable resultó ser la neurona receptora que calculamos en la Etapa 1 o en la Etapa 2?
* **La regla de ajuste intuitiva:**  
  * Si por un cable **no pasó señal alguna** (la neurona de origen estaba apagada en cero), ese cable no tuvo la culpa del error de la estación receptora y **su peso no se modifica**.
  * Si por un cable **pasó una señal muy intensa** y la neurona receptora **cometió un error grave**, ese cable es considerado el principal responsable: su perilla de volumen (peso) recibirá la corrección más grande en la dirección que reduzca la falla global.


#### Cuadro Síntesis de las 3 Etapas

| Etapa | ¿Dónde ocurre? | ¿De qué depende su magnitud? | ¿Cuál es el resultado práctico? |
| :--- | :--- | :--- | :--- |
| **1. Génesis en Salida** | Neuronas de la última capa | De la brecha entre realidad y predicción, modulada por la sensibilidad del nodo final. | Se obtiene el error inicial que desencadena la marcha atrás. |
| **2. Reparto a Capas Ocultas** | Neuronas intermedias | De la suma de los reclamos recibidos, ponderados por la importancia de cada conexión. | Las neuronas internas descubren su grado de responsabilidad indirecta. |
| **3. Ajuste de Parámetros** | En cada peso y sesgo de la red | De la señal que cruzó por el cable multiplicada por la culpa del nodo que la recibió. | Se mueven las perillas en la dirección que mejora el rendimiento de la red. |



### 🖥️ Implementación en Python

El siguiente código implementa el algoritmo de **Backpropagation completo en NumPy** para una red de dos capas (`2 entradas -> 3 neuronas ocultas -> 1 salida`) entrenada sobre la compuerta lógica no lineal **XOR**. Al final, grafica la arquitectura del flujo del error y la curva de convergencia sobre un lienzo blanco y plano:

<details>
<summary>🖥️ Implementación de Backpropagation desde Cero</summary>

```python showLineNumbers
"""
Deducción e Implementación de Backpropagation desde Cero.
Programa: Ciencia e Ingeniería de Datos.
"""

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# 1. Definición de activaciones y sus derivadas
def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def sigmoid_derivada(a):
    # Derivada expresada en función de la salida activada a = sigmoid(z)
    return a * (1.0 - a)

# 2. Datos de entrenamiento (Compuerta XOR: No linealmente separable)
X = np.array([
    [0.0, 0.0],
    [0.0, 1.0],
    [1.0, 0.0],
    [1.0, 1.0]
])
y = np.array([[0.0], [1.0], [1.0], [0.0]])

# 3. Inicialización estocástica de pesos y sesgos (Xavier/He)
n_input, n_hidden, n_output = 2, 3, 1

W1 = np.random.uniform(-1.0, 1.0, (n_input, n_hidden))
b1 = np.zeros((1, n_hidden))
W2 = np.random.uniform(-1.0, 1.0, (n_hidden, n_output))
b2 = np.zeros((1, n_output))

eta = 1.5           # Tasa de aprendizaje (learning rate)
epochs = 3000       # Número de iteraciones completas
historial_loss = []

# ==============================================================================
# BUCLE DE ENTRENAMIENTO CON BACKPROPAGATION
# ==============================================================================
for epoch in range(epochs):
    # --- FASE 1: FORWARD PASS (Propagación hacia adelante) ---
    z1 = np.dot(X, W1) + b1
    a1 = sigmoid(z1)
    
    z2 = np.dot(a1, W2) + b2
    y_hat = sigmoid(z2)
    
    # Pérdida Cuadrática Media (MSE)
    loss = np.mean(0.5 * (y - y_hat)**2)
    historial_loss.append(loss)
    
    # --- FASE 2: BACKWARD PASS (Determinación analítica de Deltas) ---
    # Paso 1: Delta en capa de salida (L=2)
    delta2 = (y_hat - y) * sigmoid_derivada(y_hat)
    
    # Paso 2: Retropropagación de deltas a capa oculta (l=1)
    delta1 = np.dot(delta2, W2.T) * sigmoid_derivada(a1)
    
    # Paso 3: Gradientes respecto a pesos y sesgos
    grad_W2 = np.dot(a1.T, delta2) / len(X)
    grad_b2 = np.mean(delta2, axis=0, keepdims=True)
    grad_W1 = np.dot(X.T, delta1) / len(X)
    grad_b1 = np.mean(delta1, axis=0, keepdims=True)
    
    # --- FASE 3: ACTUALIZACIÓN DE PARÁMETROS (Descenso de Gradiente) ---
    W2 -= eta * grad_W2
    b2 -= eta * grad_b2
    W1 -= eta * grad_W1
    b1 -= eta * grad_b1

print("=" * 60)
print(f"Pérdida inicial: {historial_loss:.6f} | Pérdida final: {historial_loss[-1]:.6f}")
print("Predicciones finales del modelo tras Backpropagation:")
for xi, yi, pred in zip(X, y, y_hat):
    print(f"  Entrada: {xi.astype(int)} -> Real: {int(yi)} | Predicho: {pred:.4f} (Clase: {int(round(pred))})")
print("=" * 60)

# ==============================================================================
# 4. GENERACIÓN GRÁFICA DIDÁCTICA (FONDO BLANCO PLANO)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5.5), facecolor='white')

# --- Panel 1: Esquema de Propagación hacia Adelante vs. Retropropagación ---
ax1.set_facecolor('white')

# Coordenadas de neuronas
pos_in = [(0.15, 0.65), (0.15, 0.35)]
pos_hid = [(0.50, 0.80), (0.50, 0.50), (0.50, 0.20)]
pos_out = [(0.85, 0.50)]

# Dibujar conexiones y flujo de deltas
for xi, yi in pos_in:
    for xh, yh in pos_hid:
        ax1.plot([xi, xh], [yi, yh], color='#b0bec5', lw=1.2, zorder=1)

for xh, yh in pos_hid:
    for xo, yo in pos_out:
        ax1.plot([xh, xo], [yh, yo], color='#b0bec5', lw=1.2, zorder=1)

# Dibujar neuronas
for x, y_p in pos_in:
    ax1.scatter(x, y_p, color='#0277bd', s=550, edgecolors='black', lw=1.5, zorder=3)
for x, y_p in pos_hid:
    ax1.scatter(x, y_p, color='#f57f17', s=550, edgecolors='black', lw=1.5, zorder=3)
for x, y_p in pos_out:
    ax1.scatter(x, y_p, color='#c62828', s=550, edgecolors='black', lw=1.5, zorder=3)

# Etiquetas de neuronas
ax1.text(0.15, 0.65, "$x_1$", color='white', ha='center', va='center', fontweight='bold', fontsize=11, zorder=4)
ax1.text(0.15, 0.35, "$x_2$", color='white', ha='center', va='center', fontweight='bold', fontsize=11, zorder=4)
ax1.text(0.50, 0.80, "$a_1$", color='white', ha='center', va='center', fontweight='bold', fontsize=11, zorder=4)
ax1.text(0.50, 0.50, "$a_2$", color='white', ha='center', va='center', fontweight='bold', fontsize=11, zorder=4)
ax1.text(0.50, 0.20, "$a_3$", color='white', ha='center', va='center', fontweight='bold', fontsize=11, zorder=4)
ax1.text(0.85, 0.50, r"$\hat{y}$", color='white', ha='center', va='center', fontweight='bold', fontsize=12, zorder=4)

# Flechas de flujo superior e inferior
ax1.annotate('1. Forward Pass: Flujo de Activaciones ($x \\to a \\to \\hat{y}$)',
             xy=(0.80, 0.94), xytext=(0.20, 0.94),
             arrowprops=dict(arrowstyle="->", color='#0277bd', lw=2.2),
             fontsize=9.5, fontweight='bold', color='#0277bd')

ax1.annotate(r'2. Backward Pass: Retropropagación de Deltas ($\delta^{(1)} \leftarrow \delta^{(2)} \leftarrow$ Error)',
             xy=(0.20, 0.06), xytext=(0.80, 0.06),
             arrowprops=dict(arrowstyle="->", color='#c62828', lw=2.2),
             fontsize=9.5, fontweight='bold', color='#c62828')

# Callouts matemáticos de deltas
ax1.text(0.85, 0.36, r"$\delta^{(2)} = (\hat{y} - y) \cdot \phi'(z^{(2)})$",
         ha='center', fontsize=9, fontweight='bold', color='#c62828',
         bbox=dict(boxstyle='round,pad=0.25', facecolor='#ffebee', edgecolor='#c62828'))
ax1.text(0.50, 0.03, r"$\delta^{(1)} = (\mathbf{W}^{(2)T}\delta^{(2)}) \odot \phi'(z^{(1)})$",
         ha='center', fontsize=9, fontweight='bold', color='#f57f17',
         bbox=dict(boxstyle='round,pad=0.25', facecolor='#fffde7', edgecolor='#fbc02d'))

ax1.set_xlim(0.02, 0.98)
ax1.set_ylim(-0.05, 1.02)
ax1.axis('off')
ax1.set_title("1. Dinámica de Propagación Bidireccional\nCálculo de Derivadas por Regla de la Cadena",
              fontsize=11, fontweight='bold', pad=12)

# --- Panel 2: Curva de Convergencia del Error (MSE) ---
ax2.set_facecolor('white')
ax2.plot(range(1, epochs + 1), historial_loss, color='#0072b2', lw=2.2, label='Función de Coste MSE')
ax2.scatter(1, historial_loss, color='#d55e00', s=70, zorder=4, label=f'Inicio: Loss = {historial_loss:.3f}')
ax2.scatter(epochs, historial_loss[-1], color='#009e73', s=80, zorder=4, label=f'Final: Loss = {historial_loss[-1]:.4f}')

ax2.set_xlabel('Épocas de Entrenamiento ($t$)', fontsize=10.5)
ax2.set_ylabel('Error Cuadrático Medio (Loss)', fontsize=10.5)
ax2.set_title("2. Curva de Aprendizaje del Modelo\nMinimización Monotónica del Error Vía Backprop",
              fontsize=11, fontweight='bold', pad=12)
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.legend(loc='upper right', frameon=True, facecolor='white', fontsize=9)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

fig.suptitle("Manual de Estudio: Mecánica y Determinación del Algoritmo de Backpropagation",
             fontsize=12.5, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0.02, 1, 0.94])
plt.show()
```
</details>

```
============================================================
Pérdida inicial: 0.125964 | Pérdida final: 0.000918
Predicciones finales del modelo tras Backpropagation:
  Entrada: [0 0] -> Real: 0 | Predicho: 0.0434 (Clase: 0)
  Entrada: [0 1] -> Real: 1 | Predicho: 0.9514 (Clase: 1)
  Entrada: [1 0] -> Real: 1 | Predicho: 0.9583 (Clase: 1)
  Entrada: [1 1] -> Real: 0 | Predicho: 0.0369 (Clase: 0)
============================================================
```
![](img/rna-backpropagation.png)

### Desvanecimiento del Gradiente
**(*Vanishing Gradient*)**

Al observar la ecuación recurrente:
$$\boldsymbol{\delta}^{(l)} = \left( \mathbf{W}^{(l+1)T} \boldsymbol{\delta}^{(l+1)} \right) \odot \phi'\left(\mathbf{z}^{(l)}\right)$$

Se evidencia que para llegar a la capa inicial $1$, el error debe multiplicarse consecutivamente por las matrices de pesos y por las derivadas $\phi'(z)$ de todas las capas superiores:

1. **El Problema con Sigmoide y Tanh:**  
   La derivada de la función sigmoide alcanza su valor máximo en $\phi'(0) = 0,25$, mientras que para $|z| > 4$ su valor tiende asintóticamente a cero. Al multiplicar factores menores o iguales a $0,25$ a través de muchas capas ocultas, **el delta resultante decrece exponencialmente hasta extinguirse**. Cuando el error llega a las primeras capas, es insignificante y los pesos iniciales no se actualizan.
2. **La Solución Moderna (ReLU y Derivadas Unitarias):**  
   Al emplear la función rectificada **ReLU** ($\phi(z) = \max(0, z)$), su derivada es exactamente **$1$** para cualquier valor activo $z > 0$. Esto elimina la atenuación multiplicativa sistemática y permite entrenar redes de decenas o cientos de capas sin que el gradiente desaparezca.



### Implementación con Numpy

El ejemplo siguiente integra el entrenamiento manual de la red neuronal mediante retropropagación (NumPy puro) y el bloque detallado en Matplotlib para generar y exportar la visualización gráfica.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Retropropagación (Backpropagation) desde Cero y Generación Gráfica.
Incluye:
  1. Red neuronal feedforward de 3 capas (XOR) entrenada con NumPy puro.
  2. Implementación analítica del Forward Pass, Backward Pass y Descenso de Gradiente.
  3. Generación del gráfico de 2 paneles: Flujo en el Grafo y Dinámica de Optimización.
"""

import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# 1. FUNCIONES MATEMÁTICAS FUNDAMENTALES
# ==============================================================================
def sigmoide(z):
    """Función de activación logística."""
    return 1.0 / (1.0 + np.exp(-z))

def sigmoide_derivada(a):
    """Derivada analítica expresada en función de la activación: a * (1 - a)."""
    return a * (1.0 - a)

# ==============================================================================
# 2. CONJUNTO DE ENTRENAMIENTO (COMPUERTA XOR)
# ==============================================================================
X = np.array([
    [0.0, 0.0],
    [0.0, 1.0],
    [1.0, 0.0],
    [1.0, 1.0]
])
y = np.array([[0.0], [1.0], [1.0], [0.0]])

# Inicialización de pesos y sesgos
np.random.seed(42)
W_oculta = np.random.randn(2, 4) * 0.8
b_oculta = np.zeros((1, 4))
W_salida = np.random.randn(4, 1) * 0.8
b_salida = np.zeros((1, 1))

tasa_aprendizaje = 1.2
epocas = 5000

print("=" * 68)
print("ENTRENAMIENTO MANUAL MEDIANTE RETROPROPAGACIÓN (BACKPROPAGATION)")
print("=" * 68)

historial_perdida = []

# ==============================================================================
# 3. CICLO DE ENTRENAMIENTO (FORWARD Y BACKWARD PASS)
# ==============================================================================
for epoca in range(1, epocas + 1):
    # --- Fase 1: Forward Pass ---
    z_oculta = np.dot(X, W_oculta) + b_oculta
    a_oculta = sigmoide(z_oculta)
    
    z_salida = np.dot(a_oculta, W_salida) + b_salida
    a_salida = sigmoide(z_salida)
    
    error = a_salida - y
    perdida_mse = 0.5 * np.mean(error ** 2)
    historial_perdida.append(perdida_mse)
    
    # --- Fase 2: Backward Pass (Regla de la Cadena) ---
    delta_salida = error * sigmoide_derivada(a_salida)
    delta_oculta = np.dot(delta_salida, W_salida.T) * sigmoide_derivada(a_oculta)
    
    grad_W_salida = np.dot(a_oculta.T, delta_salida) / X.shape[0]
    grad_b_salida = np.sum(delta_salida, axis=0, keepdims=True) / X.shape[0]
    grad_W_oculta = np.dot(X.T, delta_oculta) / X.shape[0]
    grad_b_oculta = np.sum(delta_oculta, axis=0, keepdims=True) / X.shape[0]
    
    # --- Fase 3: Descenso de Gradiente ---
    W_salida -= tasa_aprendizaje * grad_W_salida
    b_salida -= tasa_aprendizaje * grad_b_salida
    W_oculta -= tasa_aprendizaje * grad_W_oculta
    b_oculta -= tasa_aprendizaje * grad_b_oculta
    
    if epoca % 1000 == 0 or epoca == 1:
        print(f"Época {epoca:4d} | Pérdida Cuadrática Media: {perdida_mse:.6f}")

print("=" * 68)

# ==============================================================================
# 4. GENERACIÓN DE LOS GRÁFICOS (ESTILO EDITORIAL, FONDO BLANCO PLANO)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.2), facecolor='white')

# ------------------------------------------------------------------------------
# PANEL 1: Flujo Bidireccional en el Grafo de Cómputo
# ------------------------------------------------------------------------------
ax1.set_facecolor('white')

# Coordenadas espaciales de los nodos
capas = {
    'Entrada': [(0.15, 0.65), (0.15, 0.35)],
    'Oculta':  [(0.50, 0.75), (0.50, 0.50), (0.50, 0.25)],
    'Salida':  [(0.85, 0.50)]
}

# Dibujar conexiones sinápticas (aristas)
for p_in in capas['Entrada']:
    for p_hid in capas['Oculta']:
        ax1.plot([p_in[0], p_hid[0]], [p_in[1], p_hid[1]], color='#cccccc', lw=1.2, zorder=1)

for p_hid in capas['Oculta']:
    for p_out in capas['Salida']:
        ax1.plot([p_hid[0], p_out[0]], [p_hid[1], p_out[1]], color='#cccccc', lw=1.2, zorder=1)

# Dibujar nodos de la red
for nombre, coords in capas.items():
    for i, (x_c, y_c) in enumerate(coords):
        if nombre == 'Entrada':
            lbl = f"$x_{i+1}$"
            c_fill = '#e1f5fe'
            c_edge = '#0277bd'
        elif nombre == 'Oculta':
            lbl = f"$a_{i+1}$"
            c_fill = '#e8f5e9'
            c_edge = '#2e7d32'
        else:
            lbl = r"$\hat{y}$"
            c_fill = '#fbe9e7'
            c_edge = '#d84315'
            
        circ = plt.Circle((x_c, y_c), 0.055, facecolor=c_fill, edgecolor=c_edge, lw=2.0, zorder=3)
        ax1.add_patch(circ)
        ax1.text(x_c, y_c, lbl, ha='center', va='center', fontsize=11, fontweight='bold', zorder=4)

# Bloque evaluador de la función de coste
rect = plt.Rectangle((0.96, 0.42), 0.14, 0.16, facecolor='#ede7f6', edgecolor='#512da8', lw=1.8, zorder=3)
ax1.add_patch(rect)
ax1.text(1.03, 0.50, r"$\mathcal{L}(y, \hat{y})$", ha='center', va='center', fontsize=11, fontweight='bold', zorder=4)
ax1.plot([0.905, 0.96], [0.50, 0.50], color='#212121', lw=1.5, zorder=2)

# Flecha superior: Forward Pass (Azul)
ax1.annotate(
    '', xy=(0.82, 0.90), xytext=(0.18, 0.90),
    arrowprops=dict(arrowstyle="->", color='#0277bd', lw=3.0, mutation_scale=18)
)
ax1.text(
    0.50, 0.93,
    r"$\mathbf{1.\; Forward\; Pass:\;} z^{(l)} = W^{(l)} a^{(l-1)} + b^{(l)} \longrightarrow a^{(l)} = \phi(z^{(l)})$",
    ha='center', fontsize=10.5, fontweight='bold', color='#0277bd'
)

# Flecha inferior: Backward Pass (Rojo)
ax1.annotate(
    '', xy=(0.18, 0.08), xytext=(0.82, 0.08),
    arrowprops=dict(arrowstyle="->", color='#c62828', lw=3.0, mutation_scale=18)
)
ax1.text(
    0.50, 0.12,
    r"$\mathbf{2.\; Backward\; Pass:\;} \delta_j^{(l)} = \left(\sum_k \delta_k^{(l+1)} w_{kj}^{(l+1)}\right) \cdot \phi'(z_j^{(l)})$",
    ha='center', fontsize=10.5, fontweight='bold', color='#c62828'
)

ax1.set_xlim(0.05, 1.15)
ax1.set_ylim(0.02, 1.02)
ax1.axis('off')
ax1.set_title("1. Flujo Bidireccional en el Grafo de Cómputo\nPropagación de Señales y Retropropagación de Deltas",
              fontsize=11.5, fontweight='bold', pad=12)

# ------------------------------------------------------------------------------
# PANEL 2: Dinámica de Optimización (Descenso de Gradiente)
# ------------------------------------------------------------------------------
ax2.set_facecolor('white')

# Superficie continua de pérdida no convexa
w_vals = np.linspace(-2.2, 2.8, 300)
loss_vals = 0.25 * (w_vals**4) - 0.7 * (w_vals**3) - 0.8 * (w_vals**2) + 2.0 * w_vals + 3.0

ax2.plot(w_vals, loss_vals, color='#455a64', lw=2.5, label=r'Superficie de Coste $\mathcal{L}(W)$')

# Trayectoria simulada de optimización por descenso de gradiente
w_path = np.array([-1.9, -1.4, -0.85, -0.3, 0.4, 1.2, 1.8, 2.1, 2.22])
loss_path = 0.25 * (w_path**4) - 0.7 * (w_path**3) - 0.8 * (w_path**2) + 2.0 * w_path + 3.0

ax2.plot(w_path, loss_path, color='#d84315', linestyle='--', lw=1.8, zorder=4)
ax2.scatter(w_path, loss_path, color='#d84315', s=65, zorder=5, edgecolor='black', lw=0.8,
            label=r'Pasos de Optimización ($W^{(t+1)} = W^{(t)} - \eta \nabla \mathcal{L}$)')

# Anotaciones didácticas de inicio y convergencia
ax2.scatter(w_path[0], loss_path[0], color='#0277bd', s=130, zorder=6, edgecolor='black', lw=1.2)
ax2.text(w_path[0] - 0.1, loss_path[0] + 0.9, r"Inicio: $W^{(0)}$", fontsize=9.5, fontweight='bold', color='#0277bd')

ax2.scatter(w_path[-1], loss_path[-1], color='#2e7d32', s=160, marker='*', zorder=6, edgecolor='black', lw=1.2)
ax2.text(w_path[-1] - 0.25, loss_path[-1] - 1.2, r"Óptimo: $W^*$", fontsize=10, fontweight='bold', color='#2e7d32')

# Flechas que ilustran la dirección contraria al gradiente
for i in range(len(w_path) - 1):
    ax2.annotate(
        '', xy=(w_path[i+1], loss_path[i+1]), xytext=(w_path[i], loss_path[i]),
        arrowprops=dict(arrowstyle="->", color='#d84315', lw=1.2, shrinkA=3, shrinkB=3)
    )

ax2.text(
    0.3, 6.2,
    r"$\nabla_W \mathcal{L} = \delta \cdot a^T$" + "\n" + r"$\Delta W = -\eta \, \frac{\partial \mathcal{L}}{\partial W}$",
    fontsize=10.5, bbox=dict(boxstyle='round,pad=0.5', facecolor='#fffde7', edgecolor='#fbc02d', lw=1.2)
)

ax2.set_title("2. Dinámica de Optimización en el Paisaje de Pérdida\nConvergencia Paso a Paso hacia el Mínimo de Coste",
              fontsize=11.5, fontweight='bold', pad=12)
ax2.set_xlabel("Espacio de Parámetros Sinápticos ($W$)", fontsize=10.5)
ax2.set_ylabel(r"Magnitud del Error Escalar $\mathcal{L}(W)$", fontsize=10.5)
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.legend(frameon=True, facecolor='white', loc='upper right', fontsize=9.5)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# Título global y ajuste de márgenes
fig.suptitle(
    "Fundamentos del Algoritmo de Retropropagación (Backpropagation) y Descenso de Gradiente",
    fontsize=13.5, fontweight='bold', y=0.98
)
plt.tight_layout(rect=[0, 0, 1, 0.94])

# Guardar figura
# plt.savefig('/workspace/scratch/mecanica_backpropagation.png', dpi=200, bbox_inches='tight')
plt.show()

# ==============================================================================
# 5. VERIFICACIÓN DE PREDICCIONES
# ==============================================================================
print("\nVERIFICACIÓN FINAL DE PREDICCIONES (XOR):")
for entrada, objetivo, pred in zip(X, y, a_salida):
    print(f"  Entrada: {entrada.astype(int)} -> Real: {int(objetivo.item())} | "
          f"Predicho: {pred[0]:.4f} (Clase: {int(pred[0] >= 0.5)})")
```
</details>
```
====================================================================
ENTRENAMIENTO MANUAL MEDIANTE RETROPROPAGACIÓN (BACKPROPAGATION)
====================================================================
Época    1 | Pérdida Cuadrática Media: 0.134512
Época 1000 | Pérdida Cuadrática Media: 0.092986
Época 2000 | Pérdida Cuadrática Media: 0.009269
Época 3000 | Pérdida Cuadrática Media: 0.002045
Época 4000 | Pérdida Cuadrática Media: 0.001003
Época 5000 | Pérdida Cuadrática Media: 0.000643
====================================================================
```
```
VERIFICACIÓN FINAL DE PREDICCIONES (XOR):
  Entrada: [0 0] -> Real: 0 | Predicho: 0.0310 (Clase: 0)
  Entrada: [0 1] -> Real: 1 | Predicho: 0.9724 (Clase: 1)
  Entrada: [1 0] -> Real: 1 | Predicho: 0.9582 (Clase: 1)
  Entrada: [1 1] -> Real: 0 | Predicho: 0.0409 (Clase: 0)
```
![](img/rna-back2.png)
