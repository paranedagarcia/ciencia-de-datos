---
id: redesneuronales
title: "Redes Neuronales"
sidebar_label: "📄 Redes Neuronales (RNA)"
description: ""
hide_title: false
---
import YouTubeVideo from '@site/src/components/YouTubeVideo';



## **Red Neuronal Artificial**

![](img/rna.jpg)

En términos sencillos, una **red neuronal artificial (RNA)** es un modelo computacional inspirado en el funcionamiento del cerebro humano. Así como el cerebro procesa información mediante millones de neuronas conectadas entre sí, una red neuronal está formada por unidades matemáticas simples (llamadas **neuronas** o **nodos**) organizadas en niveles o **capas**. En lugar de que un programador escriba reglas rígidas del tipo *"si ocurre A y B, entonces C"*, la red recibe ejemplos históricos, detecta por sí misma qué variables son más importantes asignándoles un "peso" y aprende a predecir resultados ante datos nuevos.

![](img/rna-rna.jpg)

Una red neuronal es un grafo dirigido compuesto por capas sucesivas que transforman un vector de entrada en una predicción mediante operaciones algebraicas y funciones no lineales:
* **Neurona Artificial (Unidad Básica):** Recibe un vector de entradas ($x$), pondera cada señal según su relevancia mediante pesos sinápticos ($w$), incorpora un término de sesgo ($b$) en la suma lineal ($\Sigma$) y aplica una función de activación no lineal ($\phi$, como ReLU o Sigmoide) para determinar la señal de salida.

* **Capa de entrada (*Input Layer*):** Recibe los atributos o variables predictoras ($X$) del conjunto de datos sin realizar procesamiento matemático sobre ellos.


* **Capas ocultas (*Hidden Layers*):** Son capas intermedias donde ocurre la extracción de patrones. Al aplicar transformaciones no lineales, permiten que la red actúe como un **aproximador universal**, capaz de modelar relaciones altamente complejas que una regresión lineal tradicional no podría capturar. Cuando una red posee múltiples capas ocultas, hablamos de **Aprendizaje Profundo (*Deep Learning*)**.


* **Capa de salida (*Output Layer*):** Entrega el resultado final del modelo ($\hat{y}$), cuya estructura se diseña específicamente según si el problema es de clasificación o de regresión.

* **Ciclo de Entrenamiento Supervisado:** El aprendizaje ocurre iterativamente en cuatro pasos: propagación hacia adelante (**Forward Propagation**) para estimar una salida, evaluación del error mediante la Función de Coste, cálculo de gradientes hacia atrás (**Backpropagation**) y actualización de los pesos mediante Descenso de Gradiente.

![](img/rna-arquitecturas.jpg)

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

![](img/rna-forward.jpg)
1. **Propagación hacia adelante (*Forward Propagation*):** Los datos viajan desde la capa de entrada hacia la salida multiplicándose por los pesos actuales (inicializados al azar) hasta generar una predicción.

![](img/rna-backward.jpg)
2. **Retropropagación (*Backpropagation*) y Descenso de Gradiente:** Se compara la predicción ($\hat{y}$) contra el valor real ($y$) mediante una **función de coste o pérdida** (*Loss Function*). Luego, el algoritmo calcula las derivadas parciales del error respecto a cada peso (el gradiente) y viaja hacia atrás ajustando los pesos poco a poco (según una *tasa de aprendizaje* o *learning rate*) para minimizar el error global.

![](img/rna-info.jpg)

### Simulación de RNA
<iframe
  src="/ciencia-de-datos/files/rna.html"
  title="Demo interactiva de Backpropagation"
  width="100%"
  height="660"
  style={{ border: 1 }}
  allowFullScreen
/>

### Uso en Clasificación vs. Regresión

La arquitectura interna (capas ocultas) de un Perceptrón Multicapa (*MLP*) funciona de manera análoga en ambos paradigmas. La diferencia fundamental sobre cómo se utiliza la red para **clasificar** o para **regresar** radica en el diseño de la **capa de salida** y en la **función de pérdida** elegida para medir el error durante el entrenamiento:


| Característica | Problemas de Regresión | Clasificación Binaria | Clasificación Multiclase |
| :---- | :---- | :---- | :---- |
| **Objetivo del modelo** | Predecir una magnitud numérica continua (ej. precio de una vivienda, demanda diaria).  | Asignar cada instancia a una de dos categorías mutuamente excluyentes (ej. *Spam* vs. *No Spam*, tumor benigno vs. maligno).  | Asignar cada instancia a una entre $K$ categorías posibles (ej. dígitos del 0 al 9, especies de flores).  |
| **Neuronas en la capa de salida** | **1 neurona** (o $d$ neuronas si se predicen $d$ variables continuas simultáneamente).  | **1 neurona** que entrega la probabilidad de pertenecer a la clase positiva ($1$).  | **$K$ neuronas** (una por cada clase), utilizando etiquetas codificadas en formato *One-Hot Encoding*.  |
| **Función de activación de salida** | **Lineal / Ninguna** (permite valores en $(-\infty ,+\infty )$), o *ReLU* si la salida debe ser estrictamente positiva.  | **Sigmoide** ($\sigma (z)=\frac{1}{1+{e}^{-z}}$), que comprime el resultado al rango $[0,1]$.  | **Softmax**, que transforma las salidas en una distribución de probabilidad donde todas suman $1$.  |
| **Función de pérdida (*Loss*)** | Error Cuadrático Medio (**MSE**), Error Absoluto Medio (**MAE**) o pérdida **Huber** (robusta ante *outliers*).  | Entropía Cruzada Binaria (*Binary Cross-Entropy* / *Log-Loss*). | Entropía Cruzada Categórica (*Categorical Cross-Entropy*). |

### Cantidad de capas y neuronas

No existe una fórmula matemática cerrada que diga exactamente cuántas capas y neuronas necesita un problema: ambos son **hiperparámetros de arquitectura** que se establecen combinando **reglas de partida**, **diagnóstico de sesgo/varianza** y **validación empírica**.

A continuación tienes la guía metodológica utilizada en ciencia de datos y *Deep Learning* (en línea con textos como *Hands-On Machine Learning* de A. Géron):


#### Lo que SÍ está fijo por tu problema (entrada y salida)
Antes de diseñar las capas ocultas, los extremos quedan determinados automáticamente:
- **Capa de entrada:** número de variables predictoras ($n_{\text{features}}$) o dimensiones del tensor (por ejemplo, `alto × ancho × canales` en imágenes).
- **Capa de salida:**
  - **Regresión escalar:** `1` neurona (activación lineal).
  - **Clasificación binaria:** `1` neurona (`Sigmoide`).
  - **Clasificación multiclase ($K$ clases):** `K` neuronas (`Softmax`).



#### Cómo definir la cantidad de capas ocultas (profundidad)

| Complejidad del problema | Capas ocultas recomendadas | Criterio técnico |
| :--- | :--- | :--- |
| **Linealmente separable** | **0 capas** | Un perceptrón o regresión logística/lineal es suficiente. |
| **Tabular simple / no linealidad suave** | **1 capa oculta** | Por el **Teorema de Aproximación Universal**, una sola capa oculta con suficientes neuronas puede aproximar cualquier función continua. |
| **Tabular complejo** | **2 a 5 capas ocultas** | Apilar capas aprende representaciones jerárquicas usando exponencialmente menos neuronas que una sola capa muy ancha. *(Nota: en datos tabulares, conviene comparar también contra XGBoost o LightGBM).* |
| **Imágenes, audio o texto** | **Decenas o cientos de capas** | No se diseñan desde cero: se usan arquitecturas especializadas (CNN, ResNets, Transformers) y **Transfer Learning** a partir de modelos preentrenados. |



#### Cómo definir las neuronas por capa (anchura)
- **Reglas prácticas de arranque (para datos tabulares):**
  - Un buen punto inicial suele ubicarse entre el tamaño de entrada y el de salida, por ejemplo entre $\frac{1}{2} N_{\text{in}}$ y $2 N_{\text{in}}$, redondeado a potencias de 2 (`16, 32, 64, 128, 256`) por eficiencia de memoria y hardware.
  - **Forma uniforme vs. embudo:** tradicionalmente se reducían las neuronas capa a capa en forma de pirámide (`128 → 64 → 32`). En la práctica moderna, usar el **mismo número de neuronas en todas las capas ocultas** (`64 → 64 → 64`) suele rendir igual de bien y reduce drásticamente el número de hiperparámetros a ajustar.
- **Relación con la cantidad de datos:** evita que el total de parámetros entrenables supere en varios órdenes de magnitud al número de muestras disponibles (salvo que uses regularización fuerte o modelos preentrenados), ya que la red memorizará el ruido.



#### El protocolo profesional paso a paso (método de «pantalones elásticos»)
En lugar de intentar adivinar el tamaño exacto desde el inicio, el enfoque más efectivo en ingeniería de ML sigue 4 pasos:

1. **Crea una línea base (*baseline*) mínima:** empieza con una arquitectura pequeña (por ejemplo, `1` o `2` capas ocultas de `32` neuronas) y verifica que el entrenamiento converge y supera un modelo simple.
2. **Aumenta capacidad hasta sobreajustar:** si el error en entrenamiento sigue siendo alto, incrementa progresivamente neuronas y luego capas hasta comprobar que la red **sí es capaz de ajustar los datos de entrenamiento**.
3. **Regulariza en lugar de recortar a ciegas:** una vez que la red tiene capacidad ligeramente sobrada, controla la generalización con **Early Stopping**, **Dropout**, **regularización L2/L1** y **Batch Normalization** (esto suele ser más rápido y robusto que afinar neurona por neurona).
4. **Optimiza sobre validación:** si necesitas afinar la arquitectura, utiliza **búsqueda aleatoria (*Random Search*)** u **optimización bayesiana** (`Optuna`, `KerasTuner`) evaluando siempre sobre un conjunto de **validación** (o *k-fold cross-validation*), nunca sobre el conjunto de prueba (*test*).



#### Tabla rápida de diagnóstico con curvas de aprendizaje

| Síntoma observado | Diagnóstico | Acción sobre la arquitectura |
| :--- | :--- | :--- |
| Error **alto** en entrenamiento y **alto** en validación | **Subajuste (*Underfitting*)** | **Falta capacidad:** aumenta neuronas o capas ocultas, entrena más épocas o reduce la regularización. |
| Error **muy bajo** en entrenamiento y **alto** en validación | **Sobreajuste (*Overfitting*)** | **Sobra capacidad (o faltan datos):** reduce neuronas/capas, añade más datos o aplica `Dropout`, `L2` y `Early Stopping`. |
| Ambos errores **bajos** y cercanos entre sí | **Buen ajuste** | Arquitectura adecuada; puedes probar si una red más pequeña logra la misma métrica para ganar velocidad. |

Si tienes un análisis o dataset específico en mente (tipo de datos, número de filas, columnas y objetivo), dime sus características y diseñamos juntos la arquitectura inicial y su estrategia de validación.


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


## **Tensorflow y Keras**

**TensorFlow** es un motor matemático de alto rendimiento encargado de ejecutar millones de operaciones matriciales (especialmente aceleradas en tarjetas gráficas o GPU), mientras que **Keras** actúa como una interfaz amigable de alto nivel que permite ensamblar redes neuronales apilando bloques de construcción (capas) de forma secuencial, sin tener que programar manualmente el cálculo de derivadas ni el manejo de matrices de pesos. Para evitar que una red neuronal con muchas capas simplemente "memorice" los datos de estudio en lugar de aprender patrones generales, se utiliza la técnica de **Dropout**, que consiste en "apagar" temporalmente y al azar un porcentaje de neuronas en cada paso de entrenamiento, obligando al resto de la red a volverse más robusta e independiente.

TensorFlow opera sobre **tensores** (generalizaciones multidimensionales de escalares, vectores y matrices) que fluyen a través de un grafo computacional optimizado. Mediante la API Sequential de Keras, definimos topologías donde cada capa transforma el tensor de entrada y lo pasa a la siguiente:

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

Este ejemplo utiliza el conjunto de datos clínico Breast Cancer Wisconsin (load_breast_cancer) de scikit-learn para entrenar y comparar dos redes neuronales en **TensorFlow/Keras**: una red profunda sin regularización (propensa al sobreajuste) frente a una red regularizada con Dropout y parada temprana (EarlyStopping), visualizando las curvas de aprendizaje.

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



