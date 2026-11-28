---
id: redesneuronales
title: "Redes Neuronales"
sidebar_label: "📄 Redes Neuronales"
description: ""
hide_title: true
---

## **Red Neuronal Artificial**

![](img/rna.jpg)

En términos sencillos, una **red neuronal artificial (RNA)** es un modelo computacional inspirado en el funcionamiento del cerebro humano. Así como el cerebro procesa información mediante millones de neuronas conectadas entre sí, una red neuronal está formada por unidades matemáticas simples (llamadas **neuronas** o **nodos**) organizadas en niveles o **capas**. En lugar de que un programador escriba reglas rígidas del tipo *"si ocurre A y B, entonces C"*, la red recibe ejemplos históricos, detecta por sí misma qué variables son más importantes asignándoles un "peso" y aprende a predecir resultados ante datos nuevos.

Desde una perspectiva técnica, una red neuronal es un grafo dirigido compuesto por capas sucesivas que transforman un vector de entrada en una predicción mediante operaciones algebraicas y funciones no lineales:
* **Neurona Artificial (Unidad Básica):** Recibe un vector de entradas ($x$), pondera cada señal según su relevancia mediante pesos sinápticos ($w$), incorpora un término de sesgo ($b$) en la suma lineal ($\Sigma$) y aplica una función de activación no lineal ($\phi$, como ReLU o Sigmoide) para determinar la señal de salida.

* **Capa de entrada (*Input Layer*):** Recibe los atributos o variables predictoras ($X$) del conjunto de datos sin realizar procesamiento matemático sobre ellos.


* **Capas ocultas (*Hidden Layers*):** Son capas intermedias donde ocurre la extracción de patrones. Al aplicar transformaciones no lineales, permiten que la red actúe como un **aproximador universal**, capaz de modelar relaciones altamente complejas que una regresión lineal tradicional no podría capturar. Cuando una red posee múltiples capas ocultas, hablamos de **Aprendizaje Profundo (*Deep Learning*)**.


* **Capa de salida (*Output Layer*):** Entrega el resultado final del modelo ($\hat{y}$), cuya estructura se diseña específicamente según si el problema es de clasificación o de regresión.

* **Ciclo de Entrenamiento Supervisado:** El aprendizaje ocurre iterativamente en cuatro pasos: propagación hacia adelante (**Forward Propagation**) para estimar una salida, evaluación del error mediante la Función de Coste, cálculo de gradientes hacia atrás (**Backpropagation**) y actualización de los pesos mediante Descenso de Gradiente.

* **Arquitecturas Especializadas:** Según la naturaleza de los datos, la topología se adapta en **MLP** (Multilayer Perceptron) para datos tabulares, **CNN** (Convolutional Neural Networks) para visión artificial e imágenes, y **RNN / LSTM** (Recurrent Neural Networks) para secuencias y series temporales.

Matemáticamente, el cálculo que realiza una neurona artificial para transformar sus entradas en una señal de salida se expresa como:

$$
\hat{y} = \phi\left(\sum_{i=1}^{m} w_i x_i + b\right)
$$

Donde cada componente cumple una función específica:

* $x_i$: Representa cada una de las $m$ variables de entrada (características del dato) que recibe la neurona.


* $w_i$: Es el **peso sináptico** (*weight*) asociado a la entrada $x_i$; determina cuánta importancia o influencia tiene esa variable en el resultado.


* $b$: Es el **sesgo** (*bias*), una constante adicional que permite desplazar el umbral de activación de la neurona para darle mayor flexibilidad algebraica al ajuste.


* $\phi(\cdot)$: Es la **función de activación** (como *ReLU*, *Sigmoide* o *Tangente Hiperbólica*), encargada de introducir no linealidad y decidir si la neurona se "activa" y qué valor transmite a la siguiente capa.


* $\hat{y}$: Es el valor de salida o predicción generada por la neurona.


**¿Cómo aprende la red?** El entrenamiento supervisado ocurre en un ciclo iterativo de dos fases:

1. **Propagación hacia adelante (*Forward Propagation*):** Los datos viajan desde la capa de entrada hacia la salida multiplicándose por los pesos actuales (inicializados al azar) hasta generar una predicción.


2. **Retropropagación (*Backpropagation*) y Descenso de Gradiente:** Se compara la predicción ($\hat{y}$) contra el valor real ($y$) mediante una **función de coste o pérdida** (*Loss Function*). Luego, el algoritmo calcula las derivadas parciales del error respecto a cada peso (el gradiente) y viaja hacia atrás ajustando los pesos poco a poco (según una *tasa de aprendizaje* o *learning rate*) para minimizar el error global.

![](img/rna-info.jpg)


### Uso en Problemas de Clasificación vs. Regresión

La arquitectura interna (capas ocultas) de un Perceptrón Multicapa (*MLP*) funciona de manera análoga en ambos paradigmas. La diferencia fundamental sobre cómo se utiliza la red para **clasificar** o para **regresar** radica en el diseño de la **capa de salida** y en la **función de pérdida** elegida para medir el error durante el entrenamiento:


| Característica | Problemas de Regresión | Clasificación Binaria | Clasificación Multiclase |
| :---- | :---- | :---- | :---- |
| **Objetivo del modelo** | Predecir una magnitud numérica continua (ej. precio de una vivienda, demanda diaria).  | Asignar cada instancia a una de dos categorías mutuamente excluyentes (ej. *Spam* vs. *No Spam*, tumor benigno vs. maligno).  | Asignar cada instancia a una entre $K$ categorías posibles (ej. dígitos del 0 al 9, especies de flores).  |
| **Neuronas en la capa de salida** | **1 neurona** (o $d$ neuronas si se predicen $d$ variables continuas simultáneamente).  | **1 neurona** que entrega la probabilidad de pertenecer a la clase positiva ($1$).  | **$K$ neuronas** (una por cada clase), utilizando etiquetas codificadas en formato *One-Hot Encoding*.  |
| **Función de activación de salida** | **Lineal / Ninguna** (permite valores en $(-\infty ,+\infty )$), o *ReLU* si la salida debe ser estrictamente positiva.  | **Sigmoide** ($\sigma (z)=\frac{1}{1+{e}^{-z}}$), que comprime el resultado al rango $[0,1]$.  | **Softmax**, que transforma las salidas en una distribución de probabilidad donde todas suman $1$.  |
| **Función de pérdida (*Loss*)** | Error Cuadrático Medio (**MSE**), Error Absoluto Medio (**MAE**) o pérdida **Huber** (robusta ante *outliers*).  | Entropía Cruzada Binaria (*Binary Cross-Entropy* / *Log-Loss*). | Entropía Cruzada Categórica (*Categorical Cross-Entropy*). |


### Implementación

El siguiente ejemplo utiliza la biblioteca `scikit-learn` (`MLPClassifier` y `MLPRegressor`) para demostrar cómo una red neuronal con capas ocultas no lineales resuelve simultáneamente una **clasificación con frontera curva** y una **regresión no lineal**, proyectando los resultados sobre un lienzo blanco y plano.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.neural_network import MLPClassifier, MLPRegressor
from sklearn.preprocessing import StandardScaler

# ---------------------------------------------------------
# 1. CLASIFICACIÓN NO LINEAL CON RED NEURONAL (MLPClassifier)
# ---------------------------------------------------------
X_clf, y_clf = make_moons(n_samples=250, noise=0.22, random_state=42)
scaler_clf = StandardScaler()
X_clf_scaled = scaler_clf.fit_transform(X_clf)

# Arquitectura: 2 capas ocultas (16 y 8 neuronas) con activación ReLU
mlp_clf = MLPClassifier(hidden_layer_sizes=(16, 8), activation='relu',
                        solver='adam', max_iter=1500, random_state=42)
mlp_clf.fit(X_clf_scaled, y_clf)

# Malla para visualizar la frontera de decisión aprendida
xx, yy = np.meshgrid(np.linspace(-2.5, 2.5, 200), np.linspace(-2.5, 2.5, 200))
Z = mlp_clf.predict_proba(np.c_[xx.ravel(), yy.ravel()])[:, 1].reshape(xx.shape)

# ---------------------------------------------------------
# 2. REGRESIÓN NO LINEAL CON RED NEURONAL (MLPRegressor)
# ---------------------------------------------------------
rng = np.random.RandomState(42)
X_reg = np.sort(5 * rng.rand(120, 1), axis=0)
y_reg = np.sin(X_reg).ravel() + rng.normal(0, 0.15, X_reg.shape[0])

# Arquitectura: 2 capas ocultas (32 y 16 neuronas) con activación tanh y salida lineal
mlp_reg = MLPRegressor(hidden_layer_sizes=(32, 16), activation='tanh',
                       solver='adam', max_iter=3000, random_state=42)
mlp_reg.fit(X_reg, y_reg)

X_test_reg = np.linspace(0, 5, 300).reshape(-1, 1)
y_pred_reg = mlp_reg.predict(X_test_reg)

# ---------------------------------------------------------
# 3. VISUALIZACIÓN GRÁFICA (FONDO BLANCO Y PLANO)
# ---------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(13, 5), facecolor='white')

# Gráfico izquierdo: Clasificación
ax1 = axes[0]
ax1.set_facecolor('white')
contour = ax1.contourf(xx, yy, Z, levels=20, cmap='RdBu', alpha=0.35)
ax1.contour(xx, yy, Z, levels=[0.5], colors='black', linestyles='--', linewidths=1.5)
ax1.scatter(X_clf_scaled[y_clf == 0, 0], X_clf_scaled[y_clf == 0, 1],
            color='#d62728', edgecolors='k', label='Clase 0', s=45)
ax1.scatter(X_clf_scaled[y_clf == 1, 0], X_clf_scaled[y_clf == 1, 1],
            color='#1f77b4', edgecolors='k', label='Clase 1', s=45)
ax1.set_title('Clasificación Binaria: Frontera No Lineal', fontsize=12, fontweight='bold')
ax1.set_xlabel('Característica $X_1$ (estandarizada)')
ax1.set_ylabel('Característica $X_2$ (estandarizada)')
ax1.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax1.legend(frameon=True, facecolor='white')

# Gráfico derecho: Regresión
ax2 = axes[1]
ax2.set_facecolor('white')
ax2.scatter(X_reg, y_reg, color='#7f7f7f', alpha=0.65, edgecolors='k', s=40, label='Datos observados')
ax2.plot(X_test_reg, np.sin(X_test_reg), color='#2ca02c', linestyle='--', linewidth=1.8, label='Función real $\\sin(x)$')
ax2.plot(X_test_reg, y_pred_reg, color='#ff7f0e', linewidth=2.5, label='Predicción MLPRegressor')
ax2.set_title('Regresión: Aproximación de Función Continua', fontsize=12, fontweight='bold')
ax2.set_xlabel('Variable Predictora ($X$)')
ax2.set_ylabel('Variable Objetivo Continua ($y$)')
ax2.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax2.legend(frameon=True, facecolor='white')

plt.tight_layout()
plt.show()

```
</details>

![](img/rna-modos.png)

En la gráfica de la izquierda, la activación no lineal en las capas ocultas permite que el clasificador trace una frontera curva (línea punteada donde la probabilidad de salida es $0.5$) que separa ambas clases intercaladas. En la gráfica de la derecha, la capa de salida lineal del regresor reconstruye suavemente la trayectoria continua de la señal sin necesidad de especificar manualmente términos polinómicos.


## **Tensorflow**

En términos sencillos, **TensorFlow** es el motor matemático de alto rendimiento encargado de ejecutar millones de operaciones matriciales (especialmente aceleradas en tarjetas gráficas o GPU), mientras que **Keras** actúa como una interfaz amigable de alto nivel que permite ensamblar redes neuronales apilando bloques de construcción (capas) de forma secuencial, sin tener que programar manualmente el cálculo de derivadas ni el manejo de matrices de pesos. Para evitar que una red neuronal con muchas capas simplemente "memorice" los datos de estudio en lugar de aprender patrones generales, se utiliza la técnica de **Dropout**, que consiste en "apagar" temporalmente y al azar un porcentaje de neuronas en cada paso de entrenamiento, obligando al resto de la red a volverse más robusta e independiente.

Desde una perspectiva técnica y de ingeniería de datos, TensorFlow opera sobre **tensores** (generalizaciones multidimensionales de escalares, vectores y matrices) que fluyen a través de un grafo computacional optimizado. Mediante la API Sequential de Keras, definimos topologías donde cada capa transforma el tensor de entrada y lo pasa a la siguiente:

* **Época (*Epoch*):** Representa una pasada completa de todo el conjunto de datos de entrenamiento a través de la red neuronal (propagación hacia adelante y retropropagación).  
* **Tamaño de lote (*Batch Size*):** Es el número de muestras procesadas simultáneamente antes de realizar una actualización de los pesos mediante el optimizador (por ejemplo, *Adam*).  
* **Regularización por *Dropout*:** Durante la fase de entrenamiento, cada unidad oculta se desactiva (su salida se fija en cero) con una probabilidad $p$ (*dropout rate*, típicamente entre $0.2$ y $0.5$). Durante la evaluación o inferencia, todas las neuronas permanecen activas ($p=0$).

Matemáticamente, para mantener la misma escala esperada de activación entre el entrenamiento y la inferencia, Keras implementa el *Dropout invertido* sobre el vector de activaciones ${a}^{(l)}$ de la capa $l$:

$$
{\tilde{a}}^{(l)}=\frac{{r}^{(l)}\odot {a}^{(l)}}{1-p},{r}_{j}^{(l)}\sim Bernoulli(1-p)
$$  
Donde cada elemento de la expresión cumple una función específica:

* ${a}^{(l)}$: Vector de activaciones originales producidas por las neuronas de la capa $l$.  
* ${r}^{(l)}$: Vector máscara binario cuyos componentes ${r}_{j}^{(l)}$ toman el valor $0$ con probabilidad $p$ (neurona apagada) y $1$ con probabilidad $1-p$ (neurona activa).  
* $\odot$: Producto elemento a elemento (*producto de Hadamard*) entre la máscara aleatoria y las activaciones.  
* $1-p$: Probabilidad de retención (*keep probability*); dividir por este factor escala las activaciones supervivientes durante el entrenamiento para no tener que modificar los pesos durante la fase de predicción.


### Diagnóstico del entrenamiento
**Curvas de Pérdida (*Learning Curves*)**

Al entrenar redes neuronales profundas, monitorear la evolución de la **función de pérdida** tanto en el conjunto de entrenamiento (loss) como en un conjunto separado de validación (val_loss) a lo largo de las épocas permite diagnosticar matemáticamente la capacidad de generalización del modelo:

| Comportamiento Visual de las Curvas | Diagnóstico Técnico | Causa Habitual | Acción Correctiva Recomendada |
| :---- | :---- | :---- | :---- |
| loss **y** val_loss **altos**, con pendiente casi plana o descenso muy lento.  | **Subajuste (*Underfitting*)** | Capacidad del modelo insuficiente (pocas capas/neuronas), tasa de aprendizaje muy baja o pocas épocas.  | Aumentar neuronas o capas ocultas (*enfoque stretch pants*), incrementar épocas o ajustar el *learning rate*.  |
| loss **desciende continuamente**, pero val_loss **deja de bajar y comienza a subir** formando una brecha amplia.  | **Sobreajuste (*Overfitting*)** | La red tiene demasiados parámetros y está memorizando el ruido de los datos de entrenamiento.  | Incorporar capas Dropout, aplicar regularización ${L}_{1}/{L}_{2}$ o detener el entrenamiento con *Early Stopping*.  |
| loss **y** val_loss **descienden juntos** y se estabilizan en un valor bajo con brecha mínima.  | **Ajuste Óptimo (Buena Generalización)** | Equilibrio adecuado entre complejidad de la arquitectura, regularización y cantidad de datos.  | Guardar los pesos entrenados del modelo (.keras / .h5) para su despliegue en producción.  |


### Implementación con TensorFlow

El siguiente ejemplo utiliza el conjunto de datos clínico Breast Cancer Wisconsin (load_breast_cancer) de scikit-learn para entrenar y comparar dos redes neuronales en **TensorFlow/Keras**: una red profunda sin regularización (propensa al sobreajuste) frente a una red regularizada con Dropout y parada temprana (EarlyStopping), visualizando las curvas de aprendizaje.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Input
from tensorflow.keras.callbacks import EarlyStopping
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Fijar semillas para reproducibilidad académica
np.random.seed(42)
tf.random.set_seed(42)

# 1. Carga y preprocesamiento del dataset (estandarización obligatoria para redes neuronales)
data = load_breast_cancer()
X_train, X_val, y_train, y_val = train_test_split(
    data.data, data.target, test_size=0.25, random_state=42, stratify=data.target
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)

# 2. Modelo A: Red profunda sin regularización (alta capacidad, propensa a overfitting)
modelo_sin_reg = Sequential([
    Input(shape=(X_train_scaled.shape[1],)),
    Dense(128, activation='relu'),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')
])
modelo_sin_reg.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

hist_sin_reg = modelo_sin_reg.fit(
    X_train_scaled, y_train,
    validation_data=(X_val_scaled, y_val),
    epochs=120, batch_size=32, verbose=0
)

# 3. Modelo B: Red regularizada con Dropout (40%) y EarlyStopping
modelo_con_dropout = Sequential([
    Input(shape=(X_train_scaled.shape[1],)),
    Dense(128, activation='relu'),
    Dropout(0.4),
    Dense(64, activation='relu'),
    Dropout(0.4),
    Dense(1, activation='sigmoid')
])
modelo_con_dropout.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

early_stop = EarlyStopping(monitor='val_loss', patience=15, restore_best_weights=True)

hist_con_dropout = modelo_con_dropout.fit(
    X_train_scaled, y_train,
    validation_data=(X_val_scaled, y_val),
    epochs=120, batch_size=32, callbacks=[early_stop], verbose=0
)

# 4. Visualización comparativa de curvas de pérdida y exactitud (fondo blanco y plano)
fig, axes = plt.subplots(1, 2, figsize=(13, 5), facecolor='white')

# Subgráfico 1: Evolución de la Función de Pérdida (Binary Cross-Entropy)
ax1 = axes[0]
ax1.set_facecolor('white')
ax1.plot(hist_sin_reg.history['loss'], color='#1f77b4', linestyle='--', alpha=0.7, label='Train Loss (Sin Dropout)')
ax1.plot(hist_sin_reg.history['val_loss'], color='#d62728', linewidth=2, label='Val Loss (Sin Dropout - Overfitting)')
ax1.plot(hist_con_dropout.history['val_loss'], color='#2ca02c', linewidth=2.5, label='Val Loss (Con Dropout + EarlyStop)')
ax1.set_title('Comparación de Pérdida (Loss) por Época', fontsize=12, fontweight='bold')
ax1.set_xlabel('Épocas (Epochs)')
ax1.set_ylabel('Pérdida (Binary Cross-Entropy)')
ax1.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax1.legend(frameon=True, facecolor='white')

# Subgráfico 2: Evolución de la Exactitud (Accuracy) en Validación
ax2 = axes[1]
ax2.set_facecolor('white')
ax2.plot(hist_sin_reg.history['accuracy'], color='#1f77b4', linestyle='--', alpha=0.7, label='Train Acc (Sin Dropout)')
ax2.plot(hist_sin_reg.history['val_accuracy'], color='#d62728', linewidth=2, label='Val Acc (Sin Dropout)')
ax2.plot(hist_con_dropout.history['val_accuracy'], color='#2ca02c', linewidth=2.5, label='Val Acc (Con Dropout + EarlyStop)')
ax2.set_title('Evolución de la Exactitud (Accuracy)', fontsize=12, fontweight='bold')
ax2.set_xlabel('Épocas (Epochs)')
ax2.set_ylabel('Exactitud (Accuracy)')
ax2.set_ylim([0.88, 1.01])
ax2.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax2.legend(loc='lower right', frameon=True, facecolor='white')

plt.tight_layout()
plt.show()

loss_final, acc_final = modelo_con_dropout.evaluate(X_val_scaled, y_val, verbose=0)
print(f"Modelo Regularizado -> Pérdida en Validación: {loss_final:.4f} | Exactitud: {acc_final*100:.2f}%")
```
</details>
```
Modelo Regularizado -> Pérdida en Validación: 0.0736 | Exactitud: 96.50%
```
![](img/rna-tensor.png)

En la gráfica de la izquierda se observa cómo la curva roja (Val_Loss sin regularización) comienza a repuntar tras las primeras $25$ épocas mientras el error de entrenamiento sigue cayendo hacia cero, evidenciando sobreajuste. En contraste, la curva verde mantiene la pérdida de validación controlada y detiene el entrenamiento automáticamente en el punto óptimo mediante **EarlyStopping**. 



## **Backpropagation**

![](img/rna-back.jpg)

De forma intuitiva, el aprendizaje mediante retropropagación funciona como un sistema de asignación de responsabilidades: primero la red realiza un intento de predicción hacia adelante; luego mide qué tan lejos estuvo de la respuesta correcta y, finalmente, viaja hacia atrás repartiendo la "culpa" del error entre todas las neuronas para ajustar ligeramente los pesos que más contribuyeron al fallo.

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


## **Regularización**


Las redes neuronales artificiales profundas suelen contar con cientos de miles o millones de parámetros ajustables (pesos y sesgos). Esta enorme capacidad matemática les otorga una flexibilidad casi ilimitada para modelar relaciones no lineales. Sin embargo, esa misma libertad introduce un peligro constante: el **sobreajuste (*overfitting*)**.

* **La analogía del estudiante memorión:**  
  Imagina a un alumno que se prepara para un examen universitario memorizando al pie de la letra las preguntas y respuestas de guías de años anteriores (incluyendo las erratas de imprenta), en lugar de comprender los teoremas de fondo. En los ejercicios de práctica obtendrá un 100% de aciertos, pero ante un examen nuevo con redacciones distintas fallará notablemente. 

* **El rol de la regularización:**  
  La regularización actúa como un **conjunto de frenos o restricciones metodológicas** que se imponen a la red durante su entrenamiento para forzarla a concentrarse en patrones estructurales y suaves, impidiendo que memorice el ruido estadístico o las anomalías locales del conjunto de entrenamiento.


### Formulación matemática

En su concepción formal, la regularización modifica la función de pérdida empírica original sumando un término que penaliza la complejidad del modelo:

$$
\mathcal{J}_{\text{reg}}(\mathbf{W}) = \mathcal{L}(\mathbf{y}, \hat{\mathbf{y}}) + \lambda \, \Omega(\mathbf{W})
$$

#### Explicación Simple de sus Componentes y Argumentos:
* **$\mathcal{L}(\mathbf{y}, \hat{\mathbf{y}})$:** Es la **función de pérdida primaria** (como el Error Cuadrático Medio en regresión o la Entropía Cruzada en clasificación), que cuantifica la discrepancia entre las etiquetas reales $\mathbf{y}$ y las predicciones emitidas $\hat{\mathbf{y}}$.
* **$\Omega(\mathbf{W})$:** Es el **operador funcional de penalización**, que mide la magnitud o complejidad de los pesos sinápticos de la red (típicamente normas matriciales). Por convención analítica, los términos de sesgo (*bias*, $\mathbf{b}$) no suelen incluirse en $\Omega$, ya que desplazarlos no induce sobreajuste y penalizarlos afectaría la invariancia por traslación del estimador.
* **$\lambda \ge 0$ (o parámetro de regularización $\alpha$):** Es un **hiperparámetro escalar** que controla el balance entre ajustar perfectamente los datos observados (cuando $\lambda \to 0$) o restringir severamente la magnitud de los parámetros (cuando $\lambda \to \infty$).



```mermaid
graph TD
    A["Estrategias de Regularización"]

    A --> B["1. Penalización de Pesos<br/>Normas L₂ y L₁"]
    A --> C["2. Dropout Estocástico<br/>Inverted Dropout"]
    A --> D["3. Parada Temprana<br/>Early Stopping"]
    A --> E["4. Modificaciones Estructurales"]

    B --- B1["Contrae coeficientes<br/>hacia el origen"]
    C --- C1["Apaga nodos al azar<br/>durante el entrenamiento"]
    D --- D1["Detiene el optimizador<br/>al mínimo de validación"]
    E --- E1["Batch Normalization<br/>y Data Augmentation"]
```



### Regularización $L_2$ 
**Decaimiento de Pesos (*Weight Decay*)**

En una red neuronal sin restricciones, los pesos sinápticos pueden crecer de manera desmedida. Cuando unas pocas conexiones alcanzan magnitudes gigantescas, la red se vuelve "obsesiva": aprende a reaccionar de forma violenta ante fluctuaciones mínimas de los datos de entrenamiento, memorizando el ruido estadístico en lugar de los patrones generales.

* **La analogía del puente y los pilares:**  
  Imagina que construyes un puente colgante sostenido por cientos de pilares y cables (los pesos de la red). Si permites que dos o tres cables soporten casi toda la tensión con grosores desproporcionados mientras los demás permanecen flojos, ante cualquier racha de viento imprevista (datos nuevos de prueba) el puente oscilará bruscamente y colapsará.
* **El efecto de la regularización $L_2$:**  
  La regularización $L_2$ impone una **tasa impositiva al tamaño de los pesos**. Le dice al algoritmo de aprendizaje: *«Puedes aumentar la fuerza de una conexión para reducir el error de predicción, pero cuanto más grande la hagas, mayor será la penalización que deberás pagar en la función de coste»*. Esto obliga a la red a **distribuir la carga de decisión equitativamente entre muchas conexiones pequeñas y moderadas**, produciendo una superficie de predicción suave, estable y resistente a perturbaciones.

Es la técnica de penalización clásica más extendida. Penaliza la suma cuadrática de todos los pesos sinápticos mediante la norma euclidiana al cuadrado:

$$
\Omega(\mathbf{W}) = \frac{1}{2} \|\mathbf{W}\|_2^2 = \frac{1}{2} \sum_{l=1}^{L} \sum_{i} \sum_{j} \big(w_{ij}^{(l)}\big)^2
$$

#### Impacto en la Regla de Actualización por Descenso de Gradiente:
Al calcular la derivada analítica respecto a un peso específico $w_{ij}$, se obtiene:

$$
\frac{\partial \mathcal{J}_{\text{reg}}}{\partial w_{ij}} = \frac{\partial \mathcal{L}}{\partial w_{ij}} + \lambda w_{ij}
$$

Al aplicar el paso del descenso de gradiente con tasa de aprendizaje $\eta$:

$$
w_{ij}^{(t+1)} \leftarrow w_{ij}^{(t)} - \eta \left( \frac{\partial \mathcal{L}}{\partial w_{ij}^{(t)}} + \lambda w_{ij}^{(t)} \right) = \mathbf{(1 - \eta \lambda)} w_{ij}^{(t)} - \eta \frac{\partial \mathcal{L}}{\partial w_{ij}^{(t)}}
$$

#### Explicación Simple de sus Componentes y Argumentos:
* **$(1 - \eta \lambda) < 1$:** Es el **factor de contracción (*weight decay*)**. En cada iteración, antes de incorporar el gradiente de error, el peso se multiplica por una fracción ligeramente inferior a 1 (por ejemplo, 0,99), encogiéndolo progresivamente hacia cero.
* **Efecto práctico:** Evita que conexiones aisladas alcancen valores gigantescos, distribuyendo la toma de decisiones entre muchas conexiones moderadas y produciendo una superficie de predicción significativamente más suave. En optimizadores adaptativos como Adam, esta penalización se desacopla formalmente mediante el algoritmo **AdamW** para mantener su efectividad matemática.

#### 🖥️ Implementación en Python

El siguiente código entrena y compara dos redes neuronales (`MLPClassifier`) sobre un dataset no lineal con ruido (*Two Moons*):
* **Modelo 1:** Red con alta capacidad y sin penalización (`alpha = 0.0`), que memoriza el ruido.
* **Modelo 2:** Red regularizada con decaimiento de pesos $L_2$ (`alpha = 0.20`), que produce una frontera suave y contrae la dispersión de parámetros.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Regularización L2 (Weight Decay) en Redes Neuronales Artificiales.
Programa: Ciencia e Ingeniería de Datos.
Demostración de fronteras de decisión y contracción de pesos sinápticos.
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier

# ==============================================================================
# 1. Generación de Datos con Ruido y Partición Estratificada
# ==============================================================================
X, y = make_moons(n_samples=260, noise=0.28, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# Estandarización obligatoria: esencial para que la norma L2 penalice con justicia
scaler = StandardScaler()
X_tr = scaler.fit_transform(X_train)
X_va = scaler.transform(X_val)

# ==============================================================================
# 2. Configuración y Ajuste: Sin Regularización vs. Con Regularización L2
# ==============================================================================
# Modelo 1: Sin penalización L2 (alpha=0.0) -> Propenso a sobreajuste
mlp_sin = MLPClassifier(hidden_layer_sizes=(80, 40), alpha=0.0, max_iter=2500, random_state=42)
mlp_sin.fit(X_tr, y_train)

# Modelo 2: Con penalización L2 (alpha=0.20) -> Contracción de pesos sinápticos
mlp_con = MLPClassifier(hidden_layer_sizes=(80, 40), alpha=0.20, max_iter=2500, random_state=42)
mlp_con.fit(X_tr, y_train)

# ==============================================================================
# 3. Generación de la Malla 2D para Graficar Superficies Continuas
# ==============================================================================
h = 0.02
x_min, x_max = X_tr[:, 0].min() - 0.6, X_tr[:, 0].max() + 0.6
y_min, y_max = X_tr[:, 1].min() - 0.6, X_tr[:, 1].max() + 0.6
xx, yy = np.meshgrid(np.arange(x_min, x_max, h), np.arange(y_min, y_max, h))
grid_pts = np.c_[xx.ravel(), yy.ravel()]

Z_sin = mlp_sin.predict_proba(grid_pts)[:, 1].reshape(xx.shape)
Z_con = mlp_con.predict_proba(grid_pts)[:, 1].reshape(xx.shape)

pesos_sin = np.concatenate([w.ravel() for w in mlp_sin.coefs_])
pesos_con = np.concatenate([w.ravel() for w in mlp_con.coefs_])

# ==============================================================================
# 4. Construcción Gráfica (Fondo Blanco Plano y Paleta Contrastada)
# ==============================================================================
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5.5), facecolor='white')

# --- Panel 1: Frontera Sin Regularización L2 ---
ax1.set_facecolor('white')
ax1.contourf(xx, yy, Z_sin, levels=20, cmap='Blues', alpha=0.35)
ax1.contour(xx, yy, Z_sin, levels=[0.5], colors='#d55e00', linestyles='--', linewidths=2.0)
ax1.scatter(X_tr[y_train == 0, 0], X_tr[y_train == 0, 1], color='#0072b2', s=35, edgecolors='k', label='Clase 0')
ax1.scatter(X_tr[y_train == 1, 0], X_tr[y_train == 1, 1], color='#d55e00', s=35, marker='s', edgecolors='k', label='Clase 1')
ax1.set_title(
    f"1. Sin Regularización L2 (alpha = 0.0)\nTrain: {mlp_sin.score(X_tr, y_train)*100:.1f}% | Val: {mlp_sin.score(X_va, y_val)*100:.1f}%\n(Frontera convulsa memorizando ruido)",
    fontsize=11, fontweight='bold', pad=10
)
ax1.set_xlabel("X1 (Estandarizado)", fontsize=10)
ax1.set_ylabel("X2 (Estandarizado)", fontsize=10)
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.legend(loc='upper right', frameon=True, facecolor='white', fontsize=9)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# --- Panel 2: Frontera Con Regularización L2 ---
ax2.set_facecolor('white')
ax2.contourf(xx, yy, Z_con, levels=20, cmap='Blues', alpha=0.35)
ax2.contour(xx, yy, Z_con, levels=[0.5], colors='#009e73', linestyles='--', linewidths=2.0)
ax2.scatter(X_tr[y_train == 0, 0], X_tr[y_train == 0, 1], color='#0072b2', s=35, edgecolors='k', label='Clase 0')
ax2.scatter(X_tr[y_train == 1, 0], X_tr[y_train == 1, 1], color='#d55e00', s=35, marker='s', edgecolors='k', label='Clase 1')
ax2.set_title(
    f"2. Con Regularización L2 (alpha = 0.20)\nTrain: {mlp_con.score(X_tr, y_train)*100:.1f}% | Val: {mlp_con.score(X_va, y_val)*100:.1f}%\n(Frontera suave y generalizada)",
    fontsize=11, fontweight='bold', pad=10
)
ax2.set_xlabel("X1 (Estandarizado)", fontsize=10)
ax2.set_ylabel("X2 (Estandarizado)", fontsize=10)
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.legend(loc='upper right', frameon=True, facecolor='white', fontsize=9)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# --- Panel 3: Histograma Comparativo de Magnitud de Pesos ---
ax3.set_facecolor('white')
bins = np.linspace(-1.5, 1.5, 30)
ax3.hist(pesos_sin, bins=bins, color='#d55e00', alpha=0.45, label=f'Sin L2 (std={np.std(pesos_sin):.2f})', edgecolor='black', linewidth=0.5)
ax3.hist(pesos_con, bins=bins, color='#009e73', alpha=0.6, label=f'Con L2 (std={np.std(pesos_con):.2f})', edgecolor='black', linewidth=0.5)
ax3.set_title(
    "3. Contracción de Magnitudes de Pesos Sinápticos\nEfecto del Decaimiento de Pesos (Weight Decay)",
    fontsize=11, fontweight='bold', pad=10
)
ax3.set_xlabel("Valor Numérico del Peso ($w_{ij}$)", fontsize=10)
ax3.set_ylabel("Frecuencia (Conteo de Parámetros)", fontsize=10)
ax3.grid(True, linestyle=':', alpha=0.5)
ax3.legend(loc='upper right', frameon=True, facecolor='white', fontsize=9)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

fig.suptitle("Efecto Mecánico y Geométrico de la Regularización L2 en Redes Neuronales Artificiales",
             fontsize=13.5, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.show()
```
</details>

![](img/rna-l2.png)

#### Análisis
1. **Panel 1 (Sin Regularización $L_2$):** La red intenta clasificar cada muestra anómala individual de entrenamiento, deformando la frontera de decisión en ángulos agudos e islotes innecesarios. La exactitud de validación se resiente debido al sobreajuste.
2. **Panel 2 (Con Regularización $L_2$):** La penalización cuadrática actúa amortiguando las curvaturas excesivas. La frontera de probabilidad se transforma en una curva continua y natural que ignora los puntos ruidosos aislados, mejorando la generalización sobre datos no vistos.
3. **Panel 3 (Histograma de Parámetros):** Ilustra el efecto directo del decaimiento de pesos (*Weight Decay*). Mientras que los pesos del modelo sin regularizar (color naranja) se dispersan ampliamente con una desviación estándar elevada ($\sigma = 0,39$), los pesos regularizados con $L_2$ (color verde) se agrupan firmemente en torno a cero con una dispersión mucho menor ($\sigma = 0,22$).


### Regularización $L_1$ 
**(Inducción de Dispersión / *Sparsity*)**

Penaliza la suma de los valores absolutos de los pesos sinápticos:

$$\Omega(\mathbf{W}) = \|\mathbf{W}\|_1 = \sum_{l=1}^{L} \sum_{i} \sum_{j} |w_{ij}^{(l)}|$$

#### Explicación y Gradiente Subdiferencial:
* La derivada de $|w|$ es constante: $\text{signo}(w) \in \{-1, +1\}$. En cada paso, el optimizador resta una magnitud constante fija del peso independientemente de cuán pequeño sea este.
* **Efecto práctico:** Obliga a los pesos irrelevantes a convertirse en **cero exacto**, actuando como un mecanismo intrínseco de selección de variables y produciendo una red neuronal **dispersa (*sparse*)** que reduce el coste de inferencia.


### *Dropout* 
**(Abandono Aleatorio de Unidades)**

Introducido formalmente por Srivastava, Hinton et al. (2014), el *Dropout* es la técnica de regularización más representativa y eficaz del aprendizaje profundo.

```
       Entrenamiento (Dropout p = 0.5)                       Inferencia (Evaluación)
   [x₁] ──► [ a₁ ] ──►                               [x₁] ──► [ a₁ ] ──►
   [x₂] ──► [ X ] (Apagada)   [ ŷ ]                  [x₂] ──► [ a₂ ] ──►    [ ŷ ]
   [x₃] ──► [ a₃ ] ──►                               [x₃] ──► [ a₃ ] ──►
   (Subred estocástica diferente por lote)           (Red completa determinista)
```

1. **Mecánica durante el Entrenamiento:**  
   En cada paso de propagación hacia adelante (*forward pass*), cada neurona de las capas ocultas seleccionadas tiene una probabilidad $p$ (típicamente entre $0,2$ y $0,5$) de ser desactivada temporalmente (fijando su activación en cero).

2. **Prevención de la Coadaptación:**  
   Obliga a las neuronas a no depender de la presencia de neuronas vecinas específicas, forzándolas a aprender características útiles y redundantes de manera autónoma.

3. **Formulación Invertida (*Inverted Dropout*):**  
   Para evitar tener que reescalar manualmente todos los pesos al momento de hacer predicciones en producción, los entornos modernos (como PyTorch y TensorFlow) escalan las activaciones supervivientes durante el entrenamiento:

$$
\tilde{\mathbf{a}}^{(l)} = \frac{\mathbf{r}^{(l)} \odot \mathbf{a}^{(l)}}{1 - p}, \qquad r_j^{(l)} \sim \text{Bernoulli}(1 - p)
$$

* **$\mathbf{r}^{(l)}$:** Vector de variables aleatorias bernoullianas donde cada elemento vale $0$ con probabilidad $p$ y $1$ con probabilidad $1 - p$.
* **$\frac{1}{1-p}$:** Factor de escalado de preservación de energía estadística.



### Parada Temprana 
**(*Early Stopping*)**

Considerada por Geoffrey Hinton como un «almuerzo gratis» (*beautiful free lunch*) en el entrenamiento de redes:

```
  Error / Loss
      │             Overfitting Zone
      │                \    /  Curva Validación (Val Loss)
      │                 \  /
      │   Mínimo Óptimo   v
      │───────────────★────────────
      │                \
      │                 \─────── Curva Entrenamiento (Train Loss)
      └───────────────────────────────────► Épocas (Epochs)
                       ↑
             Detener entrenamiento aquí
```

* **Mecánica:** Se reserva un subconjunto de validación que el optimizador no utiliza para actualizar los gradientes. Tras cada época, se evalúa el error sobre este conjunto.
* **Criterio de corte:** Mientras la pérdida de entrenamiento continúa cayendo hacia cero, la pérdida de validación alcanza un punto mínimo global y comienza a divergir (indicando que el modelo empezó a memorizar el ruido). El entrenamiento se detiene automáticamente tras un número de épocas de tolerancia (`patience`), restaurando los pesos del punto óptimo.



### Otras Técnicas Estructurales

* **Normalización por Lotes (*Batch Normalization*):**  
  Aunque se diseñó para estabilizar el flujo de gradientes normalizando las activaciones por minilote, el cálculo de la media y la varianza sobre muestras estocásticas introduce un ligero ruido en las activaciones que actúa como un **regularizador implícito**, reduciendo la necesidad de usar *dropout* agresivo.

* **Aumento de Datos (*Data Augmentation*):**  
  Genera variantes realistas de los datos de entrenamiento (rotaciones, recortes, cambios de escala, adición de ruido leve) para incrementar artificialmente el tamaño efectivo de la muestra, dificultando la memorización de instancias idénticas.

* **Poda de Conexiones (*Pruning*):**  
  Elimina conexiones o neuronas completas cuyos pesos o sensibilidades (salencias) sean inferiores a un umbral determinado, reduciendo el conteo de parámetros sin degradar el rendimiento.



### Implementación

El siguiente script entrena y compara tres configuraciones de un Perceptrón Multicapa (`MLPClassifier`) sobre un dataset no lineal con ruido:
1. **Modelo A (Sin Regularización):** Capacidad excesiva sin penalización, provocando sobreajuste evidente y fronteras complejas.
2. **Modelo B (Regularización $L_2$ / Weight Decay):** Restricción de la norma euclidiana mediante el parámetro `alpha=0.15`, suavizando la curvatura.
3. **Modelo C (Parada Temprana / Early Stopping):** Supervisión continua del conjunto de validación que detiene el ajuste al detectar el mínimo de pérdida.

El gráfico generado se encuentra publicado en tu panel de **Studio** como **`regularizacion_redes_neuronales.png`**:

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Módulo Académico: Comparativa de Regularización en Redes Neuronales Artificiales.
Demostración de fronteras de decisión: Sin Regularizar vs. L2 vs. Early Stopping.
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier

# ==============================================================================
# 1. Preparación de Datos con Ruido
# ==============================================================================
X, y = make_moons(n_samples=300, noise=0.28, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# Estandarización obligatoria para optimización por gradiente
scaler = StandardScaler()
X_tr_sc = scaler.fit_transform(X_train)
X_val_sc = scaler.transform(X_val)

# Malla 2D para graficar la superficie continua de probabilidad
h = 0.02
x_min, x_max = X_tr_sc[:, 0].min() - 0.6, X_tr_sc[:, 0].max() + 0.6
y_min, y_max = X_tr_sc[:, 1].min() - 0.6, X_tr_sc[:, 1].max() + 0.6
xx, yy = np.meshgrid(np.arange(x_min, x_max, h), np.arange(y_min, y_max, h))
grid_points = np.c_[xx.ravel(), yy.ravel()]

# ==============================================================================
# 2. Configuración y Ajuste de los Modelos
# ==============================================================================
# Modelo 1: Sin regularización (alpha = 0, alta capacidad, memoriza ruido)
mlp_sobreajuste = MLPClassifier(
    hidden_layer_sizes=(100, 50), alpha=0.0, max_iter=2500, random_state=42
)
mlp_sobreajuste.fit(X_tr_sc, y_train)
Z_sobreajuste = mlp_sobreajuste.predict_proba(grid_points)[:, 1].reshape(xx.shape)

# Modelo 2: Con penalización L2 / Weight Decay (alpha = 0.15)
mlp_regularizado = MLPClassifier(
    hidden_layer_sizes=(100, 50), alpha=0.15, max_iter=2500, random_state=42
)
mlp_regularizado.fit(X_tr_sc, y_train)
Z_regularizado = mlp_regularizado.predict_proba(grid_points)[:, 1].reshape(xx.shape)

# Modelo 3: Con parada temprana (Early Stopping sobre subconjunto de validación)
mlp_early = MLPClassifier(
    hidden_layer_sizes=(100, 50), alpha=0.0, early_stopping=True,
    n_iter_no_change=10, validation_fraction=0.20, random_state=42
)
mlp_early.fit(X_tr_sc, y_train)
Z_early = mlp_early.predict_proba(grid_points)[:, 1].reshape(xx.shape)

# ==============================================================================
# 3. Generación Gráfica (Fondo Blanco Plano y Paleta Contrastada)
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(16, 5.2), facecolor='white')

paneles = [
    (axes, Z_sobreajuste, "1. Sin Regularización (Overfitting)",
     f"Train: {mlp_sobreajuste.score(X_tr_sc, y_train)*100:.1f}% | Val: {mlp_sobreajuste.score(X_val_sc, y_val)*100:.1f}%\nFrontera rugosa memorizando ruido", '#d95f02'),
    (axes, Z_regularizado, "2. Regularización L2 (Weight Decay)",
     f"Train: {mlp_regularizado.score(X_tr_sc, y_train)*100:.1f}% | Val: {mlp_regularizado.score(X_val_sc, y_val)*100:.1f}%\nFrontera suave y generalizada", '#1b9e77'),
    (axes, Z_early, "3. Parada Temprana (Early Stopping)",
     f"Train: {mlp_early.score(X_tr_sc, y_train)*100:.1f}% | Val: {mlp_early.score(X_val_sc, y_val)*100:.1f}%\nInterrupción antes de sobreajustar", '#7570b3')
]

for ax, Z, titulo, desc, col_borde in paneles:
    ax.set_facecolor('white')
    ax.contourf(xx, yy, Z, levels=20, cmap='Blues', alpha=0.4)
    ax.contour(xx, yy, Z, levels=[0.5], colors=col_borde, linestyles='--', linewidths=2.2)
    ax.scatter(X_tr_sc[y_train == 0, 0], X_tr_sc[y_train == 0, 1],
               color='#0072b2', edgecolors='k', s=35, label='Clase 0')
    ax.scatter(X_tr_sc[y_train == 1, 0], X_tr_sc[y_train == 1, 1],
               color='#d55e00', edgecolors='k', s=35, marker='s', label='Clase 1')
    ax.set_title(f"{titulo}\n{desc}", fontsize=11, fontweight='bold', pad=10)
    ax.set_xlabel("Variable 1 (Estandarizada)", fontsize=9.5)
    ax.set_ylabel("Variable 2 (Estandarizada)", fontsize=9.5)
    ax.grid(True, linestyle=':', alpha=0.5)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    if ax == axes:
        ax.legend(frameon=True, facecolor='white', loc='upper right', fontsize=8.5)

fig.suptitle("Efecto de la Regularización en Redes Neuronales Artificiales sobre la Frontera de Decisión",
             fontsize=13.5, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig('/workspace/scratch/regularizacion_redes_neuronales.png', dpi=200, bbox_inches='tight')
plt.show()
```
</details>

```

```



#### Análisis de los gráficos

En tu panel de **Studio** se encuentra publicado el artefacto **`regularizacion_redes_neuronales.png`**:

1. **Panel 1 (Sin Regularización — Sobreajuste Severo):**  
   La frontera de decisión (línea naranja discontinua) traza circunvoluciones complejas e intrusiones angulares con el único fin de aislar muestras ruidosas individuales. Aunque la exactitud en entrenamiento es muy elevada (93,8%), la exactitud de validación cae al 86,7%, mostrando una brecha de generalización desfavorable.
2. **Panel 2 (Regularización $L_2$ — Contracción Sináptica):**  
   Al penalizar los pesos con `alpha=0.15`, los coeficientes de las conexiones se reducen. La frontera se convierte en una curva continua y orgánica que descarta las muestras anómalas periféricas, logrando una exactitud de validación superior y robusta.
3. **Panel 3 (Parada Temprana — Detención Preventiva):**  
   El optimizador interrumpe el ciclo de retropropagación antes de que las capas ocultas comiencen a moldear los detalles finos del ruido. La frontera resultante retiene la flexibilidad no lineal suficiente sin incurrir en la deformación excesiva del primer modelo.



#### Resumen de técnicas de regularización

| Estrategia de Regularización | Mecanismo Operativo | Ventaja Primaria | Consideración Práctica |
| :--- | :--- | :--- | :--- |
| **Weight Decay ($L_2$)** | Añade $\frac{\lambda}{2} \|\mathbf{W}\|_2^2$ a la función de pérdida. | Suaviza las curvaturas y evita dominancia de pesos individuales. | Se debe usar AdamW en lugar de Adam para optimizadores adaptativos. |
| **Sparsity ($L_1$)** | Añade $\lambda \|\mathbf{W}\|_1$ a la función de pérdida. | Fija pesos secundarios a cero exacto, comprimiendo la red. | Puede desestabilizar el descenso si $\lambda$ es excesivo. |
| **Dropout** | Desactiva temporalmente neuronas con probabilidad $p$. | Destruye la coadaptación y simula un ensamble masivo. | Aumenta el tiempo requerido para converger en un factor de 2 a 3. |
| **Early Stopping** | Monitorea la pérdida sobre datos de validación. | Computacionalmente gratuito; detiene el cálculo a tiempo. | Requiere reservar un conjunto de validación representativo. |
| **Batch Normalization** | Normaliza activaciones intermedias por minilote. | Acelera la convergencia y aporta regularización estocástica leve. | Debe sincronizarse adecuadamente entre entrenamiento e inferencia. |

