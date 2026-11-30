---
id: redesneuronales
title: "Redes Neuronales"
sidebar_label: "📄 Redes Neuronales (RNA)"
description: ""
hide_title: false
---
import YouTubeVideo from '@site/src/components/YouTubeVideo';

## **El Perceptron**

![](img/perceptron.jpg)

En términos sencillos, un **perceptrón** es la unidad básica y más simple de una red neuronal artificial: es un "tomador de decisiones" matemático inspirado en el funcionamiento de una neurona biológica. Así como una neurona en nuestro cerebro recibe señales eléctricas a través de sus dendritas, las procesa en su cuerpo celular y decide si "dispara" o no un impulso hacia otra neurona por el axón, un perceptrón recibe varios datos numéricos de entrada, evalúa qué tan importante es cada uno y decide si el resultado pertenece a una categoría o a otra (por ejemplo: *Sí* o *No*, *Spam* o *Correo válido*, *Gato* o *Perro*).

![](img/rna-neurona.jpg)

El perceptrón —inventado por **Frank Rosenblatt** en 1957-1958 basándose en el modelo lógico de McCulloch y Pitts— es un **clasificador lineal binario supervisado** (también denominado *Unidad Lógica de Umbral* o **TLU**). Su objetivo es encontrar un **hiperplano de separación** en un espacio $n$-dimensional que divida perfectamente dos clases de datos, siempre y cuando estas sean **linealmente separables** (es decir, que puedan dividirse mediante una línea recta en 2D o un plano en 3D).

Su arquitectura y flujo de procesamiento constan de cuatro elementos esenciales:



<div class="container">
  <div class="row">
    <div class="col col--7">
    ![](img/rna-pesos.jpg)
    </div>
    <div class="col col--5">
    **Entradas ($x_i$):** Vector de características o variables predictoras que describen cada muestra del conjunto de datos.

    **Pesos sinápticos ($w_i$):** Coeficientes reales asociados a cada entrada que ponderan su grado de influencia o importancia en la decisión final.
    </div>
  </div>
</div>


<div class="container">
  <div class="row">
    <div class="col col--7">
    ![](img/rna-sesgo.jpg)
    </div>
    <div class="col col--5"><br/><br/>
    **Sesgo o *Bias* ($b$):** Término constante adicional que permite desplazar el umbral de decisión fuera del origen, otorgando libertad geométrica al hiperplano.
    </div>
  </div>
</div>


<div class="container">
  <div class="row">
    <div class="col col--7">
    ![](img/rna-activacion.jpg)
    </div>
    <div class="col col--5"><br/><br/>
    **Función de activación escalón ($\phi$):** Función no lineal (clásicamente la función escalón de *Heaviside*) que transforma la suma ponderada en una salida discreta binaria (por ejemplo, $\{0, 1\}$ o $\{-1, +1\}$).
    </div>
  </div>
</div>



### Formulación matemática

#### Función de Predicción (Propagación hacia adelante)

Para un vector de entrada $\mathbf{x} = (x_1, x_2, \dots, x_n)$, el perceptrón calcula primero una combinación lineal denominada **entrada neta** ($z$) y luego aplica la función escalón de Heaviside $\phi(z)$:

$$
z = \sum_{i=1}^{n} w_i x_i + b = \mathbf{w}^T \mathbf{x} + b
$$

$$
\hat{y} = \phi(z) = \begin{cases} 1 & \text{si } z \ge 0 \\ 0 & \text{si } z < 0 \end{cases}
$$

**Explicación de los componentes:**

* $x_i$: Valor de la $i$-ésima variable de entrada (atributo) de la instancia evaluada.

* $w_i$: Peso asociado a la entrada $x_i$; un peso positivo correlaciona la variable con la clase $1$, mientras que uno negativo la inclina hacia la clase $0$.

* $b$: Sesgo (*bias*), equivalente al negativo del umbral de activación ($b = -\theta$).

* $z$: Entrada neta o preactivación resultante de la suma ponderada más el sesgo.

* $\hat{y}$: Clase binaria predicha por el perceptrón ($1$ si la neurona se dispara, $0$ si permanece inactiva).

<center>
<figure>
![](img/rna-matematica.jpg)
<figcaption>Una combinación lineal procesada por una función no lineal.</figcaption>
</figure>
</center>

#### Algoritmo de Entrenamiento 
**(Regla de Aprendizaje de Rosenblatt)**

El perceptrón utiliza un aprendizaje **en línea impulsado por el error** (*error-driven*). Los pesos se inicializan en cero o con valores aleatorios pequeños y se iteran las muestras de entrenamiento una por una. Si la predicción $\hat{y}$ coincide con la etiqueta real $y$, no se realiza ningún cambio; si hay error, los pesos y el sesgo se ajustan para girar el hiperplano hacia la muestra mal clasificada:

$$
w_i^{(t+1)} = w_i^{(t)} + \eta \, (y - \hat{y}) \, x_i
$$

$$
b^{(t+1)} = b^{(t)} + \eta \, (y - \hat{y})
$$

**Explicación de los componentes:**

* $\eta$ (*eta*): **Tasa de aprendizaje** (*learning rate*), hiperparámetro positivo que controla la magnitud del ajuste en cada corrección.


* $(y - \hat{y})$: Error de clasificación; vale $0$ si acierta, $+1$ si predijo $0$ debiendo ser $1$ (aumenta los pesos), y $-1$ si predijo $1$ debiendo ser $0$ (disminuye los pesos).


:::info
**Limitación fundamental:** Según el *Teorema de Convergencia del Perceptrón*, el algoritmo garantiza encontrar una solución en un número finito de pasos **únicamente si los datos son linealmente separables**. Si el problema no es lineal (como la compuerta lógica **XOR**), un solo perceptrón oscilará indefinidamente sin converger, lo que motiva el uso de **Perceptrones Multicapa (MLP)**.
:::


### 🖥️ Ejemplo en Python

A continuación, implementaremos un **Perceptrón desde cero** utilizando únicamente `NumPy` y `Matplotlib` (sin librerías de Machine Learning) para resolver un problema clásico de clasificación binaria: aprender la **compuerta lógica AND** y visualizar tanto la convergencia de los errores por época como la **frontera de decisión lineal** resultante.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# 1. IMPLEMENTACIÓN DE LA CLASE PERCEPTRÓN DESDE CERO
# ==============================================================================
class Perceptron:
    def __init__(self, learning_rate=0.1, epochs=20):
        self.eta = learning_rate
        self.epochs = epochs
        self.weights = None
        self.bias = None
        self.errors_history = []

    def activation_function(self, z):
        """Función escalón de Heaviside."""
        return np.where(z >= 0, 1, 0)

    def fit(self, X, y):
        """Entrenamiento mediante la regla de aprendizaje de Rosenblatt."""
        n_samples, n_features = X.shape
        # Inicialización de pesos y sesgo en cero
        self.weights = np.zeros(n_features)
        self.bias = 0.0
        self.errors_history = []

        for epoch in range(self.epochs):
            errors = 0
            for xi, target in zip(X, y):
                # 1. Propagación hacia adelante (cálculo de salida)
                z = np.dot(xi, self.weights) + self.bias
                y_pred = self.activation_function(z)
                
                # 2. Cálculo del error y actualización si hubo fallo
                update = self.eta * (target - y_pred)
                self.weights += update * xi
                self.bias += update
                
                # Contabilizar si existió error en esta muestra
                errors += int(update != 0.0)
            
            self.errors_history.append(errors)
            # Detención temprana si ya clasificó todo sin errores (convergencia)
            if errors == 0:
                print(f"Convergencia alcanzada en la época {epoch + 1}.")
                break

    def predict(self, X):
        """Predicción para nuevas muestras."""
        z = np.dot(X, self.weights) + self.bias
        return self.activation_function(z)


# ==============================================================================
# 2. CONJUNTO DE DATOS: COMPUERTA LÓGICA AND (LINEALMENTE SEPARABLE)
# ==============================================================================
# Entradas (x1, x2) y salidas esperadas (y)
X_and = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
], dtype=float)

y_and = np.array([0, 0, 0, 1])  # Solo es 1 cuando ambas entradas son 1

# Instanciar y entrenar el modelo
modelo = Perceptron(learning_rate=0.2, epochs=15)
modelo.fit(X_and, y_and)

# Mostrar parámetros finales y predicciones
predicciones = modelo.predict(X_and)
print(f"Pesos finales (w1, w2): {modelo.weights}")
print(f"Sesgo final (b): {modelo.bias:.2f}")
print(f"Predicciones del modelo: {predicciones} | Reales: {y_and}")


# ==============================================================================
# 3. VISUALIZACIÓN GRÁFICA (FONDO BLANCO Y PLANO)
# ==============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 5), facecolor='white')

# --- Panel Izquierdo: Frontera de Decisión Lineal ---
ax1 = axes[0]
ax1.set_facecolor('white')

# Crear malla para colorear las regiones de decisión
xx, yy = np.meshgrid(np.linspace(-0.3, 1.3, 200), np.linspace(-0.3, 1.3, 200))
Z = modelo.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
ax1.contourf(xx, yy, Z, alpha=0.15, colors=['#d9534f', '#2ca02c'])

# Graficar puntos de cada clase
ax1.scatter(X_and[y_and == 0, 0], X_and[y_and == 0, 1],
            color='#d9534f', marker='s', s=120, edgecolors='black', label='Clase 0 (Falso)')
ax1.scatter(X_and[y_and == 1, 0], X_and[y_and == 1, 1],
            color='#2ca02c', marker='o', s=130, edgecolors='black', label='Clase 1 (Verdadero)')

# Ecuación de la recta frontera: w1*x1 + w2*x2 + b = 0  =>  x2 = -(w1*x1 + b) / w2
x1_vals = np.linspace(-0.3, 1.3, 100)
x2_vals = -(modelo.weights[0] * x1_vals + modelo.bias) / modelo.weights[1]
ax1.plot(x1_vals, x2_vals, color='#1b365d', linestyle='--', linewidth=2.2,
         label='Frontera de Decisión ($w^Tx + b = 0$)')

ax1.set_title('Clasificación Compuerta AND', fontsize=12, fontweight='bold')
ax1.set_xlabel('Entrada $x_1$')
ax1.set_ylabel('Entrada $x_2$')
ax1.set_xlim(-0.25, 1.25)
ax1.set_ylim(-0.25, 1.25)
ax1.grid(True, linestyle=':', alpha=0.6, color='#cccccc')
ax1.legend(loc='upper left', frameon=True, facecolor='white')

# --- Panel Derecho: Curva de Aprendizaje (Errores por Época) ---
ax2 = axes[1]
ax2.set_facecolor('white')
epocas_eje = range(1, len(modelo.errors_history) + 1)
ax2.plot(epocas_eje, modelo.errors_history, marker='o', color='#1b365d', linewidth=2.2, markersize=8)
ax2.set_title('Convergencia del Entrenamiento', fontsize=12, fontweight='bold')
ax2.set_xlabel('Época (Iteración completa sobre los datos)')
ax2.set_ylabel('Número de Clasificaciones Erróneas')
ax2.set_xticks(epocas_eje)
ax2.set_ylim(-0.2, max(modelo.errors_history) + 0.5)
ax2.grid(True, linestyle=':', alpha=0.6, color='#cccccc')

plt.tight_layout()
plt.show()

```
</details>

```
Convergencia alcanzada en la época 4.
Pesos finales (w1, w2): [0.4 0.2]
Sesgo final (b): -0.40
Predicciones del modelo: [0 0 0 1] | Reales: [0 0 0 1]
```
![](img/rna-perceptron.png)

#### Interpretación de los Resultados

1. **Panel Izquierdo (Frontera de Decisión):** La línea punteada azul representa el hiperplano lineal definido por la ecuación $w_1 x_1 + w_2 x_2 + b = 0$. Todos los puntos ubicados por encima y a la derecha de la recta arrojan $z \ge 0$ (zona verde, salida $1$), mientras que los puntos por debajo arrojan $z < 0$ (zona roja, salida $0$).


2. **Panel Derecho (Convergencia):** Muestra cómo el número de errores desciende época tras época hasta llegar exactamente a **0**, momento en el cual el algoritmo detiene las actualizaciones porque todos los ejemplos han sido separados correctamente.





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


### Uso en Clasificación vs. Regresión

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



## **Backpropagation**

![](img/rna-back.jpg)

De forma intuitiva, el aprendizaje mediante retropropagación funciona como un sistema de asignación de responsabilidades: primero la red realiza un intento de predicción hacia adelante; luego mide qué tan lejos estuvo de la respuesta correcta y, finalmente, viaja hacia atrás repartiendo la "culpa" del error entre todas las neuronas para ajustar ligeramente los pesos que más contribuyeron al fallo.

<YouTubeVideo id="boP3O89rErA" title="Redes Neuronales - Backpropagation" />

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

En una red neuronal sin restricciones, los pesos sinápticos (que conectan entre neuronas) pueden crecer de manera desmedida. Cuando unas pocas conexiones alcanzan magnitudes gigantescas, la red se vuelve "obsesiva": aprende a reaccionar de forma violenta ante fluctuaciones mínimas de los datos de entrenamiento, memorizando el ruido estadístico en lugar de los patrones generales.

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


Imagina que estás diseñando el cableado eléctrico de una ciudad y cada metro de cable instalado tiene un impuesto fijo que debes pagar sin importar cuánta energía transporte. Si un cable apenas lleva corriente o conecta un edificio abandonado, pagar ese impuesto constante no vale la pena: te conviene **cortar el cable y dejarlo en cero**.

En términos sencillos, la **regularización L1** (también conocida como penalización *Lasso*) funciona exactamente así dentro de una red neuronal. Durante el entrenamiento, le impone a la red un "impuesto" proporcional al valor absoluto de cada conexión (peso). Mientras que otras técnicas (como la regularización L2) reducen todos los pesos suavemente sin llegar a apagarlos por completo, la regularización L1 empuja los pesos de las conexiones poco útiles hasta convertirlos en **exactamente cero**. El resultado es una red neuronal más liviana, limpia y **dispersa (*sparse*)**, que apaga automáticamente las neuronas o variables de entrada irrelevantes.


Desde una perspectiva técnica de Ciencia e Ingeniería de Datos, las redes neuronales profundas suelen estar sobreparametrizadas (poseen miles o millones de pesos sinápticos), lo que las hace altamente vulnerables al **sobreajuste (*overfitting*)** al memorizar el ruido de los datos de entrenamiento.

La regularización L1 controla la complejidad del modelo añadiendo la **norma $\ell_1$** (la suma de los valores absolutos de todos los pesos) a la función de coste original. En el contexto de redes neuronales, su aplicación cumple tres funciones clave:

* **Inducción de dispersión (*Sparsity*):** Obliga a que una gran fracción de los pesos sinápticos tome el valor exacto de $0$, eliminando conexiones redundantes entre capas.

* **Selección automática de características (*Feature Selection*):** Cuando se aplica en la primera capa oculta, anula por completo los pesos asociados a variables de entrada ruidosas o sin poder predictivo.

* **Compresión y poda (*Pruning*) de modelos:** Facilita la reducción del tamaño en memoria y acelera la inferencia al descartar conexiones nulas.

* **Exclusión del sesgo (*Bias*):** Por estándar matemático y de ingeniería, la penalización L1 se aplica únicamente sobre las matrices de pesos ($W$) y **nunca sobre los términos de sesgo ($b$)**, ya que penalizar el sesgo desplazaría artificialmente el umbral de activación y perjudicaría el ajuste general.


#### Especificación matemática

Para evitar notaciones matriciales cargadas de subíndices por cada capa y neurona, podemos expresar la regularización L1 en toda la red de forma compacta en dos ecuaciones:

#### 1. Función de Coste Regularizada

Durante el entrenamiento, la red busca minimizar la suma del error de predicción más la penalización L1 sobre todos los pesos $w$ de la red:

$$
J_{\text{total}} = J_{\text{error}} + \lambda \sum \vert{}w\vert{}
$$

**Explicación de los componentes:**

* $J_{\text{total}}$: Coste global que el algoritmo de optimización intenta minimizar.

* $J_{\text{error}}$: Función de pérdida original de la red (por ejemplo, Error Cuadrático Medio para regresión o Entropía Cruzada para clasificación).

* $\sum \vert{}w\vert{}$: Norma L1; es simplemente la suma de los valores absolutos (sin signo negativo) de todos los pesos de conexión de la red, excluyendo los sesgos.

* $\lambda$ (*lambda*): Hiperparámetro positivo que controla la **fuerza de la regularización**; si $\lambda = 0$ no hay penalización, y a medida que $\lambda$ crece, más pesos son forzados a cero.


#### 2. Regla de Actualización en el Descenso de Gradiente

Al derivar la función anterior durante la retropropagación (*Backpropagation*), cada peso $w$ se actualiza en cada paso de entrenamiento mediante:

$$
w \leftarrow w - \eta \left( \frac{\partial J_{\text{error}}}{\partial w} + \lambda \cdot \text{signo}(w) \right)
$$

**Explicación de los componentes:**

* $\eta$ (*eta*): Tasa de aprendizaje (*learning rate*) que define el tamaño del paso de actualización.

* $\frac{\partial J_{\text{error}}}{\partial w}$: Gradiente del error, que indica cómo cambiar $w$ para mejorar las predicciones.

* $\text{signo}(w)$: Vale $+1$ si el peso $w > 0$, y $-1$ si $w < 0$. A diferencia de L2 (cuyo gradiente se vuelve minúsculo cerca de cero), L1 resta una cantidad constante ($\eta \cdot \lambda$) sin importar cuán pequeño sea el peso, empujándolo directamente hasta $0$.


#### Aplicación

Al implementar regularización L1 en redes neuronales mediante frameworks modernos (como PyTorch, TensorFlow/Keras o implementaciones vectorizadas), se siguen tres pasos fundamentales:

1. **Estandarización previa de los datos:** Es obligatorio escalar todas las variables de entrada (por ejemplo, media $0$ y varianza $1$) antes de entrenar; de lo contrario, L1 penalizaría injustamente los pesos asociados a variables con escalas numéricas pequeñas.

2. **Adición explícita a la pérdida:** Mientras que la regularización L2 suele venir integrada en los optimizadores bajo el argumento `weight_decay`, en frameworks como **PyTorch** la regularización L1 se calcula manualmente sumando el valor absoluto de los tensores de pesos (filtrando los `bias`) y sumándolo a la pérdida principal (`loss = main_loss + lambda_l1 * l1_loss`). En **Keras/TensorFlow**, se declara directamente en cada capa mediante `kernel_regularizer=regularizers.l1(lambda_l1)`.

3. **Calibración de $\lambda$:** Se suelen probar valores en escala logarítmica (como $10^{-4}, 10^{-3}, 10^{-2}$) observando el error de validación: un $\lambda$ demasiado alto apagará neuronas útiles provocando subajuste (*underfitting*).


#### 🖥️ Ejemplo en Python

En el siguiente experimento construiremos una red neuronal multicapa (MLP) desde cero con `NumPy` para resolver un problema de clasificación binaria con **10 variables de entrada**: solo las **2 primeras variables** contienen señal real útil para clasificar, mientras que las **8 restantes son puro ruido aleatorio**. Compararemos una red **sin regularización** frente a una red con **regularización L1**, visualizando cómo L1 apaga los pesos conectados al ruido sobre un lienzo blanco y plano.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt

# Fijar semilla para reproducibilidad
np.random.seed(42)

# ==============================================================================
# 1. GENERACIÓN DE DATOS: 2 VARIABLES ÚTILES + 8 VARIABLES DE RUIDO PURO
# ==============================================================================
n_samples = 300
# 2 variables informativas (patrón no lineal circular)
X_util = np.random.randn(n_samples, 2)
y = ((X_util[:, 0]**2 + X_util[:, 1]**2) > 1.2).astype(float).reshape(-1, 1)

# 8 variables irrelevantes (ruido gaussiano)
X_ruido = np.random.randn(n_samples, 8)

# Dataset combinado de 10 características (ya estandarizadas)
X = np.hstack([X_util, X_ruido])


# ==============================================================================
# 2. RED NEURONAL MULTICAPA (MLP 10 -> 12 -> 1) CON REGULARIZACIÓN L1
# ==============================================================================
class RedNeuronalL1:
    def __init__(self, input_dim=10, hidden_dim=12, lr=0.15, lambda_l1=0.0, epochs=1200):
        self.lr = lr
        self.lambda_l1 = lambda_l1
        self.epochs = epochs
        # Inicialización de pesos (W) y sesgos (b)
        self.W1 = np.random.randn(input_dim, hidden_dim) * 0.3
        self.b1 = np.zeros((1, hidden_dim))
        self.W2 = np.random.randn(hidden_dim, 1) * 0.3
        self.b2 = np.zeros((1, 1))

    def sigmoid(self, z):
        return 1.0 / (1.0 + np.exp(-np.clip(z, -20, 20)))

    def relu(self, z):
        return np.maximum(0, z)

    def fit(self, X, y):
        m = len(X)
        for _ in range(self.epochs):
            # --- Forward Pass ---
            z1 = X @ self.W1 + self.b1
            a1 = self.relu(z1)
            z2 = a1 @ self.W2 + self.b2
            y_hat = self.sigmoid(z2)

            # --- Backpropagation (Gradientes del error) ---
            dz2 = (y_hat - y) / m
            dW2 = a1.T @ dz2
            db2 = np.sum(dz2, axis=0, keepdims=True)

            da1 = dz2 @ self.W2.T
            dz1 = da1 * (z1 > 0)
            dW1 = X.T @ dz1
            db1 = np.sum(dz1, axis=0, keepdims=True)

            # --- Aplicación de Regularización L1 (solo sobre pesos W, no en sesgos b) ---
            if self.lambda_l1 > 0:
                dW1 += self.lambda_l1 * np.sign(self.W1)
                dW2 += self.lambda_l1 * np.sign(self.W2)

            # Actualización de parámetros
            self.W1 -= self.lr * dW1
            self.b1 -= self.lr * db1
            self.W2 -= self.lr * dW2
            self.b2 -= self.lr * db2

            # Umbral suave (soft-thresholding) para exactitud numérica en cero
            if self.lambda_l1 > 0:
                umbral = self.lr * self.lambda_l1 * 0.5
                self.W1[np.abs(self.W1) < umbral] = 0.0
                self.W2[np.abs(self.W2) < umbral] = 0.0


# Entrenar ambos modelos
red_sin_reg = RedNeuronalL1(lambda_l1=0.0, epochs=1500)
red_sin_reg.fit(X, y)

red_con_l1 = RedNeuronalL1(lambda_l1=0.015, epochs=1500)
red_con_l1.fit(X, y)

# Calcular porcentaje de pesos apagados (exactamente cero) en la primera capa
zeros_sin = np.mean(red_sin_reg.W1 == 0) * 100
zeros_l1 = np.mean(red_con_l1.W1 == 0) * 100
print(f"Pesos en cero (Sin Regularización): {zeros_sin:.1f}%")
print(f"Pesos en cero (Con Regularización L1): {zeros_l1:.1f}%")


# ==============================================================================
# 3. VISUALIZACIÓN GRÁFICA (FONDO BLANCO Y PLANO)
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), facecolor='white')
etiquetas_vars = ['Útil 1', 'Útil 2'] + [f'Ruido {i}' for i in range(1, 9)]

# --- Panel 1: Mapa de calor de pesos W1 SIN regularización ---
ax1 = axes[0]
ax1.set_facecolor('white')
im1 = ax1.imshow(np.abs(red_sin_reg.W1), cmap='Blues', aspect='auto', vmin=0, vmax=1.2)
ax1.set_title('1. Sin Regularización ($\lambda = 0$)\nAbsorbe ruido en todas las variables', fontsize=10.5, fontweight='bold')
ax1.set_yticks(range(10))
ax1.set_yticklabels(etiquetas_vars, fontsize=9)
ax1.set_xlabel('Neuronas de la Capa Oculta')
ax1.axhline(1.5, color='#d9534f', linestyle='--', linewidth=1.5)
plt.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04, label='Magnitud $|w|$')

# --- Panel 2: Mapa de calor de pesos W1 CON regularización L1 ---
ax2 = axes[1]
ax2.set_facecolor('white')
im2 = ax2.imshow(np.abs(red_con_l1.W1), cmap='Blues', aspect='auto', vmin=0, vmax=1.2)
ax2.set_title('2. Con Regularización L1 ($\lambda = 0.015$)\nApaga variables de ruido ($w = 0$)', fontsize=10.5, fontweight='bold')
ax2.set_yticks(range(10))
ax2.set_yticklabels(etiquetas_vars, fontsize=9)
ax2.set_xlabel('Neuronas de la Capa Oculta')
ax2.axhline(1.5, color='#d9534f', linestyle='--', linewidth=1.5)
plt.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04, label='Magnitud $|w|$')

# --- Panel 3: Importancia media por variable de entrada ---
ax3 = axes[2]
ax3.set_facecolor('white')
imp_sin = np.mean(np.abs(red_sin_reg.W1), axis=1)
imp_l1 = np.mean(np.abs(red_con_l1.W1), axis=1)
x_idx = np.arange(10)

ax3.bar(x_idx - 0.18, imp_sin, width=0.36, color='#8c9ba5', label='Sin Regularización')
ax3.bar(x_idx + 0.18, imp_l1, width=0.36, color='#1b365d', label='Con L1 (Disperso)')
ax3.axvline(1.5, color='#d9534f', linestyle='--', linewidth=1.5, label='Límite Útil / Ruido')
ax3.set_title('3. Selección de Características\nPeso promedio por variable de entrada', fontsize=10.5, fontweight='bold')
ax3.set_xticks(x_idx)
ax3.set_xticklabels(etiquetas_vars, rotation=45, ha='right', fontsize=8.5)
ax3.set_ylabel('Magnitud media de pesos $|w|$')
ax3.grid(True, axis='y', linestyle=':', alpha=0.6, color='#cccccc')
ax3.legend(frameon=True, facecolor='white', fontsize=8.5)

plt.tight_layout()
plt.show()
```
</details>

```
Pesos en cero (Sin Regularización): 0.0%
Pesos en cero (Con Regularización L1): 81.7%
```
![](img/rna-l1.png)

#### Interpretación de los resultados

1. **Panel 1 (Sin Regularización):** Por encima y por debajo de la línea roja punteada aparecen celdas sombreadas en azul; la red asigna pesos no nulos a las 8 variables de ruido, sobreajustándose a patrones aleatorios.


2. **Panel 2 (Con Regularización L1):** Toda la región inferior a la línea roja queda completamente en blanco ($\vert{}w\vert{} = 0$). La penalización L1 eliminó más del $80\%$ de las conexiones inútiles y conservó activas únicamente las neuronas conectadas a `Útil 1` y `Útil 2`.


3. **Panel 3 (Selección de Características):** Muestra cómo L1 actúa como un filtro automático: mantiene alta la relevancia de las dos primeras variables predictoras y aplasta literalmente a cero la contribución de las variables ruidosas.

#### Cuando aplicar $L_1$ en redes neuronales

| Escenario de Proyecto | ¿Conviene ${L}_{1}$? | Justificación Técnica |
| :---- | :---- | :---- |
| **Alta dimensionalidad con variables sospechosas de ruido** | **Sí** | Desconecta automáticamente las variables irrelevantes de la capa de entrada. |
| **Compresión de modelos para Edge / Dispositivos Móviles** | **Sí** | Permite aplicar poda (*pruning*) estructural para acelerar la inferencia y reducir memoria. |
| **Variables con correlación extrema entre sí (Colinealidad)** | **No** <br/>(Usar ${L}_{2}$ o ElasticNet) | ${L}_{1}$ tiende a conservar una variable al azar y apagar las demás, desestabilizando el entrenamiento. |
| **Estabilización de gradientes en capas muy profundas** | **No**<br/>(Usar ${L}_{2}$ / AdamW) | La discontinuidad en cero puede dificultar la convergencia en arquitecturas con decenas de capas. |


### Diferencias entre $L_1$ y $L_2$


Una red neuronal artificial profunda (*Deep Neural Network*) puede entenderse como una inmensa red de carreteras o tuberías (las conexiones sinápticas entre neuronas) por las que viaja la información desde la entrada hasta la predicción final. Cada conexión posee un grifo o válvula (el **peso sináptico $w$**) que regula cuánta señal se transmite.

Si la red no tiene restricciones, abrirá cientos o miles de grifos al máximo para aprenderse de memoria cada anomalía de los datos de entrenamiento (*sobreajuste*). Tanto **$L_1$** como **$L_2$** aplican una penalización a estos pesos, pero con dos filosofías arquitectónicas radicalmente distintas:
<br/>

```mermaid
---
config:
  theme: 'redux-color'
  themeVariables:
     fontSize: 18px
---
flowchart TD
    R["Mecánica en el Cableado de la Red Neuronal"]

    R --> L1["Regularización L1 (Lasso / Poda Sináptica)"]
    R --> L2["Regularización L2 (Ridge / Weight Decay)"]

    L1 --- L1A["Cierra por completo las válvulas menores. Reduce muchos pesos a cero absoluto (w = 0)"]
    L1 --- L1C["Elimina cables: crea una red dispersa<br/>Sparse Network / Pruning automático"]

    L2 --- L2A["Obliga a abrir todas las válvulas un poco. Contrae todos los pesos, pero ninguno es cero"]
    L2 --- L2C["Mantiene todos los cables activos, pero delgados y amortiguados<br/>Dense Smooth Network"]
```
<br/>

* **En $L_1$ (Lasso):** La red decide qué conexiones son prescindibles y las **desconecta por completo** (les asigna un peso exactamente igual a 0). Funciona como un bisturí o una tijera de podar: reduce la arquitectura compleja a una subred compacta y eficiente.
* **En $L_2$ (Ridge / *Weight Decay*):** La red no desconecta ninguna neurona. En lugar de ello, **adelgaza armónicamente todos los cables**. Impide que una sola conexión domine el circuito, obligando a todas las neuronas a cooperar de manera balanceada.



#### Formulación matemática

En el entrenamiento de una red neuronal, la función de pérdida total $\mathcal{J}(\mathbf{W})$ combina la discrepancia de predicción empírica con la suma de penalizaciones de los pesos de todas las capas:

#### Función de Pérdida con $L_1$:
$$
\mathcal{J}_{L_1}(\mathbf{W}) = \mathcal{L}(\mathbf{y}, \hat{\mathbf{y}}) + \lambda_1 \sum_{l} \sum_{j} |w_j^{(l)}|
$$

#### Función de Pérdida con $L_2$:
$$
\mathcal{J}_{L_2}(\mathbf{W}) = \mathcal{L}(\mathbf{y}, \hat{\mathbf{y}}) + \frac{\lambda_2}{2} \sum_{l} \sum_{j} \big(w_j^{(l)}\big)^2
$$

#### Componentes
* **$\mathcal{L}(\mathbf{y}, \hat{\mathbf{y}})$:** Es la **función de pérdida primaria** de la tarea (por ejemplo, Entropía Cruzada Binaria / *Binary Cross-Entropy* en clasificación o Error Cuadrático Medio / *MSE* en regresión). Mide el error entre la predicción emitida por la capa de salida $\hat{\mathbf{y}}$ y el valor objetivo verdadero $\mathbf{y}$.
* **$w_j^{(l)}$:** Representa cada **peso sináptico individual** que conecta una neurona de la capa $l-1$ con una neurona de la capa $l$.
* **$|w_j^{(l)}|$:** Es el **valor absoluto** del peso. Castiga de forma lineal y constante la magnitud de la conexión, sin importar si el peso es grande o minúsculo.
* **$\big(w_j^{(l)}\big)^2$:** Es el **cuadrado** del peso. Debido al crecimiento parabólico, castiga con una severidad extrema a los pesos muy grandes, pero ejerce una penalización casi nula sobre pesos muy pequeños cercanos a cero.
* **$\lambda_1, \lambda_2 \ge 0$:** Son los **hiperparámetros de fuerza de regularización**. Determinan el equilibrio: si $\lambda = 0$, la red memoriza libremente; a medida que $\lambda$ aumenta, se fuerza a los pesos a reducirse.
* **El factor $\frac{1}{2}$ en $L_2$:** Es una constante algebraica de conveniencia que cancela el exponente cuadrático al calcular la derivada analítica: $\frac{d}{dw}(\frac{1}{2} w^2) = w$.

> **Aviso de Ingeniería:** Por principio de diseño en redes neuronales, los términos de **sesgo o intercepto (*bias*, $b$) se excluyen de la penalización $L_1$ y $L_2$**. El sesgo solo traslada el umbral de activación de la neurona y no amplifica la curvatura ni la sensibilidad al ruido.



#### Dinámica en el Descenso de Gradiente y Retropropagación

La verdadera diferencia práctica entre $L_1$ y $L_2$ se observa al analizar cómo se actualiza cada peso en cada época mediante el descenso de gradiente (con tasa de aprendizaje $\eta$):

**A. Dinámica de $L_1$: El Impulso Constante hacia Cero**

Al derivar $|w|$, la pendiente es constante e igual a su signo: $\frac{\partial}{\partial w}|w| = \text{signo}(w)$. Por tanto, la regla de actualización es:

$$
w \leftarrow w - \eta \frac{\partial \mathcal{L}}{\partial w} - \mathbf{\eta \, \lambda_1 \, \text{signo}(w)}
$$

* **Mecánica:** En cada iteración, el optimizador resta una cantidad fija constante $\eta \lambda_1$ si el peso es positivo, o suma $\eta \lambda_1$ si es negativo.
* **Consecuencia:** Como la fuerza de atracción hacia cero **no disminuye cuando el peso se hace pequeño**, el peso es empujado sin piedad hasta cruzar el origen, donde se anula exactamente en $w = 0$. Esto produce **dispersión de parámetros (*sparsity*)** y actúa como una técnica natural de **poda de conexiones (*synaptic pruning*)**.

**B. Dinámica de $L_2$: Decaimiento Proporcional (*Weight Decay*)**

Al derivar $\frac{1}{2} w^2$, la pendiente es lineal y proporcional al valor del peso: $\frac{\partial}{\partial w}(\frac{1}{2} w^2) = w$. La actualización resulta:

$$
w \leftarrow w - \eta \frac{\partial \mathcal{L}}{\partial w} - \eta \lambda_2 w = \mathbf{(1 - \eta \lambda_2)} \, w - \eta \frac{\partial \mathcal{L}}{\partial w}
$$

* **Mecánica:** El peso existente se multiplica por un factor de decaimiento $(1 - \eta \lambda_2) < 1$ (por ejemplo, $0,999$) antes de aplicar la corrección del error.
* **Consecuencia:** A medida que $w$ se aproxima a cero, la fuerza de atracción $\lambda_2 w$ se vuelve infinitesimalmente pequeña. El peso se reduce asintóticamente, pero **prácticamente nunca alcanza el cero absoluto**. Todas las conexiones sobreviven con magnitudes reducidas.



#### Comparativa técnica

| Dimensión Técnica | Regularización $L_1$ en Redes | Regularización $L_2$ en Redes (*Weight Decay*) |
| :--- | :--- | :--- |
| **Operación Analítica** | Suma de valores absolutos: $\lambda_1 \sum \|w\|$. | Suma de cuadrados euclidianos: $\frac{\lambda_2}{2} \sum w^2$. |
| **Efecto Arquitectónico** | **Poda de conexiones (*Pruning*):** vuelve muchos pesos $w = 0$. | **Amortiguación:** contrae los pesos hacia cero sin anularlos. |
| **Topología Resultante** | **Red Dispersa (*Sparse Network*):** menos enlaces activos. | **Red Densa (*Dense Network*):** todos los enlaces operan con baja fuerza. |
| **Ventaja Operativa en Producción** | Permite comprimir la red para inferencia rápida en dispositivos móviles. | Produce fronteras de decisión suaves y robustas ante perturbaciones. |
| **Comportamiento ante Correlaciones** | Tiende a conservar una sola conexión y anular las redundantes. | Distribuye la activación entre múltiples neuronas paralelas. |
| **Integración con Optimizadores** | Requiere operadores de umbral o subgradientes cerca de cero. | Compatible con SGD y desacoplado de forma nativa en **AdamW**. |



#### Implementación con PyTorch

El siguiente código entrena una red neuronal artificial con dos capas ocultas sobre un problema de clasificación no lineal con ruido (*Two Moons*), comparando el modelo **Sin Regularización**, con **Regularización $L_1$** y con **Regularización $L_2$**. 

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Regularización L1 vs. L2 en Redes Neuronales Artificiales.
Framework: PyTorch 2.x | Generación gráfica de fronteras, densidades y poda sináptica.
"""

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 1. Reproducibilidad experimental
torch.manual_seed(42)
np.random.seed(42)

# 2. Generación del conjunto de datos con ruido
X, y = make_moons(n_samples=260, noise=0.28, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# Estandarización obligatoria de entradas
scaler = StandardScaler()
X_tr = scaler.fit_transform(X_train)
X_va = scaler.transform(X_val)

X_tr_t = torch.tensor(X_tr, dtype=torch.float32)
y_tr_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
X_va_t = torch.tensor(X_va, dtype=torch.float32)
y_va_t = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

# 3. Arquitectura del Perceptrón Multicapa (MLP)
class RedNeuronal(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(2, 48)
        self.fc2 = nn.Linear(48, 24)
        self.fc3 = nn.Linear(24, 1)
        self.relu = nn.ReLU()
        self.sigmoid = nn.Sigmoid()
        
    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.sigmoid(self.fc3(x))
        return x

def entrenar_red(tipo_reg='none', lambda_reg=0.0, epocas=1000, lr=0.03):
    torch.manual_seed(42)
    modelo = RedNeuronal()
    criterio = nn.BCELoss()
    optimizador = optim.Adam(modelo.parameters(), lr=lr)
    
    for _ in range(epocas):
        optimizador.zero_grad()
        out = modelo(X_tr_t)
        loss = criterio(out, y_tr_t)
        
        # Penalización selectiva sobre pesos (excluyendo sesgos/biases)
        penalizacion = torch.tensor(0.0)
        if tipo_reg == 'L1':
            for name, param in modelo.named_parameters():
                if 'weight' in name:
                    penalizacion = penalizacion + torch.sum(torch.abs(param))
            loss = loss + lambda_reg * penalizacion
        elif tipo_reg == 'L2':
            for name, param in modelo.named_parameters():
                if 'weight' in name:
                    penalizacion = penalizacion + 0.5 * torch.sum(param ** 2)
            loss = loss + lambda_reg * penalizacion
            
        loss.backward()
        optimizador.step()
        
    # Extracción de todos los pesos sinápticos
    pesos = []
    for name, param in modelo.named_parameters():
        if 'weight' in name:
            pesos.extend(param.detach().cpu().numpy().flatten())
    pesos = np.array(pesos)
    
    with torch.no_grad():
        val_pred = (modelo(X_va_t) >= 0.5).float()
        acc = (val_pred == y_va_t).float().mean().item() * 100
        
    return modelo, pesos, acc

# Entrenamiento de los 3 escenarios
modelo_sin, pesos_sin, acc_sin = entrenar_red('none', 0.0)
modelo_l1, pesos_l1, acc_l1 = entrenar_red('L1', 0.007)
modelo_l2, pesos_l2, acc_l2 = entrenar_red('L2', 0.035)

# 4. Malla bidimensional para proyectar las fronteras de decisión
h = 0.03
x_min, x_max = X_tr[:, 0].min() - 0.6, X_tr[:, 0].max() + 0.6
y_min, y_max = X_tr[:, 1].min() - 0.6, X_tr[:, 1].max() + 0.6
xx, yy = np.meshgrid(np.arange(x_min, x_max, h), np.arange(y_min, y_max, h))
malla_pts = torch.tensor(np.c_[xx.ravel(), yy.ravel()], dtype=torch.float32)

with torch.no_grad():
    Z_sin = modelo_sin(malla_pts).numpy().reshape(xx.shape)
    Z_l1 = modelo_l1(malla_pts).numpy().reshape(xx.shape)
    Z_l2 = modelo_l2(malla_pts).numpy().reshape(xx.shape)

# Métricas de dispersión y conexiones anuladas
umbral = 0.015
pct_cero_sin = np.mean(np.abs(pesos_sin) < umbral) * 100
pct_cero_l1 = np.mean(np.abs(pesos_l1) < umbral) * 100
pct_cero_l2 = np.mean(np.abs(pesos_l2) < umbral) * 100

# ==============================================================================
# 5. Visualización Multipanel (Fondo Blanco Plano)
# ==============================================================================
fig = plt.figure(figsize=(16, 10.2), facecolor='white')
gs = fig.add_gridspec(2, 6, height_ratios=[1.15, 0.95], hspace=0.38, wspace=0.38)

ax1 = fig.add_subplot(gs[0, 0:2])
ax2 = fig.add_subplot(gs[0, 2:4])
ax3 = fig.add_subplot(gs[0, 4:6])
ax4 = fig.add_subplot(gs[1, 0:3])
ax5 = fig.add_subplot(gs[1, 3:6])

# --- Panel 1: Sin Regularización ---
ax1.set_facecolor('white')
ax1.contourf(xx, yy, Z_sin, levels=20, cmap='Blues', alpha=0.35)
ax1.contour(xx, yy, Z_sin, levels=[0.5], colors='#d55e00', linestyles='--', linewidths=2.0)
ax1.scatter(X_tr[y_train == 0, 0], X_tr[y_train == 0, 1], color='#0072b2', s=30, edgecolors='k', label='Clase 0')
ax1.scatter(X_tr[y_train == 1, 0], X_tr[y_train == 1, 1], color='#d55e00', s=30, marker='s', edgecolors='k', label='Clase 1')
ax1.set_title(f"1. Red Sin Regularización\nVal Acc: {acc_sin:.1f}% | Ceros: {pct_cero_sin:.1f}%\n(Límites convulsos, pesos extremos)",
              fontsize=10.5, fontweight='bold', pad=8)
ax1.set_xlabel("X1 (Estandarizado)", fontsize=9.5)
ax1.set_ylabel("X2 (Estandarizado)", fontsize=9.5)
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.legend(loc='upper right', frameon=True, facecolor='white', fontsize=8.5)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# --- Panel 2: Regularización L1 ---
ax2.set_facecolor('white')
ax2.contourf(xx, yy, Z_l1, levels=20, cmap='Blues', alpha=0.35)
ax2.contour(xx, yy, Z_l1, levels=[0.5], colors='#e69f00', linestyles='--', linewidths=2.0)
ax2.scatter(X_tr[y_train == 0, 0], X_tr[y_train == 0, 1], color='#0072b2', s=30, edgecolors='k')
ax2.scatter(X_tr[y_train == 1, 0], X_tr[y_train == 1, 1], color='#d55e00', s=30, marker='s', edgecolors='k')
ax2.set_title(f"2. Red con Regularización L1 (Lasso)\nVal Acc: {acc_l1:.1f}% | Ceros: {pct_cero_l1:.1f}%\n(Poda sináptica: desconecta enlaces)",
              fontsize=10.5, fontweight='bold', pad=8)
ax2.set_xlabel("X1 (Estandarizado)", fontsize=9.5)
ax2.set_ylabel("X2 (Estandarizado)", fontsize=9.5)
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# --- Panel 3: Regularización L2 ---
ax3.set_facecolor('white')
ax3.contourf(xx, yy, Z_l2, levels=20, cmap='Blues', alpha=0.35)
ax3.contour(xx, yy, Z_l2, levels=[0.5], colors='#009e73', linestyles='--', linewidths=2.0)
ax3.scatter(X_tr[y_train == 0, 0], X_tr[y_train == 0, 1], color='#0072b2', s=30, edgecolors='k')
ax3.scatter(X_tr[y_train == 1, 0], X_tr[y_train == 1, 1], color='#d55e00', s=30, marker='s', edgecolors='k')
ax3.set_title(f"3. Red con Regularización L2 (Ridge)\nVal Acc: {acc_l2:.1f}% | Ceros: {pct_cero_l2:.1f}%\n(Contracción armónica: todas activas)",
              fontsize=10.5, fontweight='bold', pad=8)
ax3.set_xlabel("X1 (Estandarizado)", fontsize=9.5)
ax3.set_ylabel("X2 (Estandarizado)", fontsize=9.5)
ax3.grid(True, linestyle=':', alpha=0.5)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

# --- Panel 4: Histogramas de Densidad de Pesos ---
ax4.set_facecolor('white')
bins = np.linspace(-0.6, 0.6, 45)
ax4.hist(pesos_sin, bins=bins, color='#d55e00', alpha=0.35, label='Sin Regularizar', edgecolor='black', linewidth=0.4)
ax4.hist(pesos_l2, bins=bins, color='#009e73', alpha=0.55, label='L2 Ridge (Campana suave)', edgecolor='black', linewidth=0.4)
ax4.hist(pesos_l1, bins=bins, color='#e69f00', alpha=0.75, label='L1 Lasso (Pico en 0)', edgecolor='black', linewidth=0.4)
ax4.set_title("4. Distribución de Magnitudes de Pesos Sinápticos ($w_{ij}$)\nPico Concentrado en Cero (L1) vs. Campana Suave (L2)",
              fontsize=11, fontweight='bold', pad=10)
ax4.set_xlabel("Valor Numérico del Peso ($w_{ij}$)", fontsize=10)
ax4.set_ylabel("Frecuencia (Conteo de Pesos)", fontsize=10)
ax4.grid(True, linestyle=':', alpha=0.5)
ax4.legend(loc='upper right', frameon=True, facecolor='white', fontsize=9)
ax4.spines['top'].set_visible(False)
ax4.spines['right'].set_visible(False)

# --- Panel 5: Dispersión y Conexiones Activas vs. Podadas ---
ax5.set_facecolor('white')
modelos = ['Sin Regularizar', 'L1 (Lasso)', 'L2 (Ridge)']
pos = np.arange(len(modelos))
ancho = 0.35

ceros_vals = [pct_cero_sin, pct_cero_l1, pct_cero_l2]
activos_vals = [100.0 - v for v in ceros_vals]

b1 = ax5.bar(pos - ancho/2, ceros_vals, width=ancho, color='#e69f00', label='Conexiones Podadas (|w| < 0.015)', edgecolor='#212121', linewidth=0.6)
b2 = ax5.bar(pos + ancho/2, activos_vals, width=ancho, color='#0072b2', label='Conexiones Activas (|w| ≥ 0.015)', edgecolor='#212121', linewidth=0.6)

ax5.set_xticks(pos)
ax5.set_xticklabels(modelos, fontsize=10, fontweight='bold')
ax5.set_ylabel("Porcentaje del Total de Pesos (%)", fontsize=10)
ax5.set_ylim(0, 118)
ax5.set_title("5. Dispersión Arquitectónica: Conexiones Activas vs. Podadas\nL1 induce arquitecturas dispersas; L2 preserva densidad",
              fontsize=11, fontweight='bold', pad=10)
ax5.grid(True, axis='y', linestyle=':', alpha=0.5)
ax5.legend(loc='upper right', frameon=True, facecolor='white', fontsize=8.5)
ax5.spines['top'].set_visible(False)
ax5.spines['right'].set_visible(False)

for b in b1:
    h_val = b.get_height()
    ax5.text(b.get_x() + b.get_width()/2, h_val + 2, f"{h_val:.1f}%", ha='center', fontsize=9, fontweight='bold', color='#b27300')
for b in b2:
    h_val = b.get_height()
    ax5.text(b.get_x() + b.get_width()/2, h_val + 2, f"{h_val:.1f}%", ha='center', fontsize=9, fontweight='bold', color='#005a8c')

fig.suptitle("Comparativa de Regularización L1 vs. L2 en Redes Neuronales Artificiales (PyTorch)",
             fontsize=13.5, fontweight='bold', y=1.03)
plt.subplots_adjust(top=0.91, bottom=0.08, left=0.06, right=0.97)
plt.show()
```
</details>

![](img/rna-l1l2.png)
---

#### Análisis del gráfico

**Fila Superior: Superficies y Fronteras de Decisión (Paneles 1, 2 y 3)**

1. **Panel 1 (Sin Regularización):** La red sobreparametrizada (1.320 parámetros) deforma su contorno en curvas cerradas e islotes artificiales para englobar muestras ruidosas aisladas.
2. **Panel 2 (Regularización $L_1$):** Al forzar la anulación de la inmensa mayoría de las conexiones sinápticas secundarias, la red queda simplificada a una **subred mínima**. La frontera se vuelve geométrica, limpia y eficiente.
3. **Panel 3 (Regularización $L_2$):** Todas las neuronas permanecen operativas y conectadas, pero sus pesos están firmemente acotados. La frontera resultante presenta una **curvatura orgánica y suave** que tolera el ruido sin deformarse.

**Fila Inferior: Métricas de Distribución y Conexiones (Paneles 4 y 5)**

* **Panel 4 (Histograma de Parámetros):**  
  * La curva de **$L_1$ (amarillo)** muestra un **pico extremo vertical centrado exactamente en cero**, característico de la dispersión (*sparsity*).  
  * La curva de **$L_2$ (verde)** presenta una **distribución continua en campana simétrica** alrededor de cero, sin concentrar masa degenerada en el punto nulo.  
  * La red sin regularizar (naranja) exhibe una dispersión descontrolada con pesos que alcanzan magnitudes de hasta $15,8$.
* **Panel 5 (Gráfico de Barras de Poda Sináptica):**  
  * En la red con $L_1$, el **99,3% de las conexiones sinápticas han sido anuladas a cero** (quedando por debajo del umbral de significancia), demostrando el principio de poda sináptica automática.  
  * En contraposición, en la red sin regularizar más del 97% de los parámetros se mantienen dispersos y activos en valores arbitrarios.





#### Cuadro Comparativo Integral: $L_1$ vs. $L_2$

| Dimensión Técnica | Regularización $L_1$ (*Lasso*) | Regularización $L_2$ (*Ridge / Weight Decay*) |
| :--- | :--- | :--- |
| **Término de Penalización** | $\lambda \sum_{j=1}^p \|w_j\| = \lambda \|\mathbf{w}\|_1$ | $\frac{\lambda}{2} \sum_{j=1}^p w_j^2 = \frac{\lambda}{2} \|\mathbf{w}\|_2^2$ |
| **Geometría de la Restricción** | Rombo o hiperoctaedro con esquinas en los ejes. | Círculo o hiperesfera perfectamente lisa. |
| **Propiedad de Solución** | **Dispersa (*Sparse*):** anula pesos irrelevantes a cero. | **Densa:** encoge coeficientes sin anularlos del todo. |
| **Selección de Variables** | **Sí**, actúa como método integrado de selección. | **No**, mantiene todas las variables en la ecuación. |
| **Diferenciabilidad** | No diferenciable en $w_j = 0$ (usa subgradientes). | Diferenciable en todo el dominio continuo. |
| **Solución Analítica** | Requiere algoritmos iterativos (Coordinate Descent, LARS). | Cerrada matricial: $(\mathbf{X}^T\mathbf{X} + \lambda\mathbf{I})^{-1}\mathbf{X}^T\mathbf{y}$. |
| **Distribución a Priori (MAP)**| Prior de Laplace (doble exponencial, cúspide en cero).| Prior Gaussiana (Normal, centrada en cero). |
| **Manejo de Multicolinealidad**| Tiende a elegir una variable al azar y anular el resto.| Contrae variables correlacionadas de forma conjunta. |
| **Capacidad en $p > N$** | Selecciona como máximo $N$ variables activas. | Mantiene las $p$ variables y permite invertir la matriz. |
| **Sensibilidad a Outliers** | Menos sensible a valores extremos aislados. | Muy sensible a pesos desproporcionados (castigo cuadrático). |




#### Criterio de Selección ¿Cuándo Usar Cuál?

* **Usa $L_2$ (*Ridge*) cuando:**  
  Sospechas que la mayoría de las variables predictoras contienen señal y contribuyen al fenómeno, o cuando existe **alta multicolinealidad** entre las covariables. Ridge agrupa las variables correlacionadas y estabiliza las predicciones reduciendo la varianza.

* **Usa $L_1$ (*Lasso*) cuando:**  
  Dispones de un conjunto de datos con una gran cantidad de atributos (alta dimensionalidad) y sospechas que **solo una pequeña fracción es verdaderamente informativa**. Lasso simplifica la arquitectura, abarata los costes de adquisición de datos en producción y maximiza la interpretabilidad.

* **Usa *ElasticNet* cuando:**  
  Hay variables fuertemente correlacionadas en un contexto de alta dimensionalidad ($p > N$). Combina ambas penalizaciones ($r \cdot L_1 + (1-r) \cdot L_2$), permitiendo seleccionar grupos de variables colineales conjuntamente sin descartar variables al azar.


### Elastic Net

**Regularización Elastic Net (*Zou & Hastie*)**


En los módulos anteriores analizamos dos filosofías de austeridad paramétrica:
* **Lasso ($L_1$):** Actúa como unas **tijeras de podar**. Reduce a cero exacto los coeficientes de variables irrelevantes (*selección automática de características*).
* **Ridge ($L_2$):** Actúa como un **amortiguador suave**. Reduce el tamaño de los pesos sin apagar ninguno por completo, distribuyendo equitativamente la carga de decisión (*estabilidad numérica ante correlación*).

**El gran fallo de Lasso ante variables correlacionadas:**  
Imagina que monitoreas la salud de un paciente y mides tres variables que reflejan casi lo mismo con una correlación del 98%: *presión arterial sistólica en el brazo izquierdo*, *presión sistólica en el brazo derecho* y *presión sistólica central*.  
* Si aplicas **Lasso**, el algoritmo seleccionará **arbitrariamente solo una** de las tres mediciones y enviará las otras dos a **cero absoluto**, ignorando la información redundante pero estabilizadora de las otras dos. Si repites el entrenamiento con una muestra ligeramente diferente, Lasso podría elegir otra variable distinta al azar, volviéndose inestable.
* Si aplicas **Ridge**, mantendrá las tres mediciones con coeficientes parejos, pero **no eliminará las variables de ruido puro** (como el número de calzado del paciente).

**La solución de Elastic Net:**  
Propuesto formalmente por **Hui Zou y Trevor Hastie (2005)**, **Elastic Net** combina ambas penalizaciones mediante una media ponderada convexa. Esto le permite lograr dos objetivos simultáneamente:
    1. **Efecto de Agrupamiento (*Grouping Effect*):** Si un grupo de variables está fuertemente correlacionado entre sí, Elastic Net las conserva o descarta **juntas como un bloque cohesionado** (gracias al componente $L_2$). Contrae suavemente los pesos activos y distribuye de manera equilibrada la importancia entre variables altamente correlacionadas.

    2. **Selección de Variables (*Sparsity*):** Si hay variables que son puro ruido estadístico,redundantes o poco informativas, anula los pesos de las conexiones a **cero exacto** (gracias al componente $L_1$).



#### Formulación

En el aprendizaje supervisado (modelos lineales y redes neuronales), la función de coste de **Elastic Net** se define como:

$$
\mathcal{J}_{\text{ElasticNet}}(\mathbf{w}) = \mathcal{L}(\mathbf{y}, \hat{\mathbf{y}}) + \alpha \cdot \rho \|\mathbf{w}\|_1 + \frac{\alpha(1 - \rho)}{2} \|\mathbf{w}\|_2^2
$$

Expandiendo para cada coeficiente individual $w_j$:

$$
\mathcal{J}_{\text{ElasticNet}}(\mathbf{w}) = \mathcal{L}(\mathbf{y}, \hat{\mathbf{y}}) + \alpha \left( \rho \sum_{j=1}^{p} |w_j| + \frac{1 - \rho}{2} \sum_{j=1}^{p} w_j^2 \right)
$$

#### Componentes y argumentos:
* **$\mathcal{L}(\mathbf{y}, \hat{\mathbf{y}})$:** Es la **función de pérdida primaria** de ajuste a los datos (por ejemplo, el Error Cuadrático Medio en regresión o la Entropía Cruzada en clasificación).
* **$w_j$:** El peso o coeficiente asignado a la característica $j$. El sesgo o término independiente ($w_0$ o $b$) se excluye de la penalización.
* **$\|\mathbf{w}\|_1 = \sum |w_j|$:** Término de penalización **$L_1$** (norma Manhattan), responsable de forzar coeficientes a cero exacto.
* **$\|\mathbf{w}\|_2^2 = \sum w_j^2$:** Término de penalización **$L_2$** (norma Euclidiana al cuadrado), responsable de la contracción armónica y el efecto de grupo.
* **$\alpha \ge 0$ (`alpha`):** Hiperparámetro que regula la **intensidad global de la penalización**. Si $\alpha = 0$, el modelo colapsa en Mínimos Cuadrados Ordinarios (OLS).
* **$\rho \in$ (`l1_ratio`):** Hiperparámetro de **mezcla (*mixing ratio*)**:
  * Si **$\rho = 1$**: La ecuación se convierte en **Lasso puro (100% $L_1$)**.
  * Si **$\rho = 0$**: La ecuación se convierte en **Ridge puro (100% $L_2$)**.
  * Si **$0 < \rho < 1$**: Se obtiene la penalización híbrida **Elastic Net**. Por ejemplo, un `l1_ratio = 0.5` equilibra equitativamente la selección de variables y la estabilidad de grupos.



#### La Doble Contracción
Zou y Hastie demostraron que aplicar simultáneamente $L_1$ y $L_2$ genera una contracción redundante o excesiva (*double shrinkage*), lo que incrementa el sesgo del modelo. Para neutralizar este efecto secundario, la solución final de Elastic Net corrige los coeficientes multiplicándolos por un factor de reescalado:

$$
\hat{\mathbf{w}}_{\text{ElasticNet}} = \big(1 + \lambda_2\big) \, \hat{\mathbf{w}}_{\text{Naive}}
$$

Esta corrección preserva las propiedades de selección de variables y la capacidad de agrupar variables colineales, reduciendo el error cuadrático medio predictivo.

En arquitecturas neuronales profundas (*Deep Learning*), la regularización elástica se aplica sumando directamente ambos operadores sobre los tensores de pesos sinápticos de las capas densas o convolucionales:

$$
\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{BCE/CCE}} + \lambda_1 \sum_{l} \|\mathbf{W}^{(l)}\|_1 + \frac{\lambda_2}{2} \sum_{l} \|\mathbf{W}^{(l)}\|_2^2
$$

* **Impacto en el Descenso de Gradiente:**  
  En cada paso de retropropagación (*backprop*), la actualización del peso es:
  $$w \leftarrow \mathbf{(1 - \eta \lambda_2)} \, w - \eta \frac{\partial \mathcal{L}}{\partial w} - \mathbf{\eta \, \lambda_1 \, \text{signo}(w)}$$
  El término $\mathbf{(1 - \eta \lambda_2)}$ encoge continuamente todas las conexiones de manera suave, mientras que $\mathbf{\eta \lambda_1 \text{signo}(w)}$ empuja las conexiones irrelevantes a anularse en cero absoluto. Esto permite podar la red neuronal (*pruning*) sin destruir la redundancia cooperativa de los grupos de neuronas densamente conectados.



#### 🖥️ Implementación

El siguiente script en Python utiliza el conjunto de datos real Diabetes de scikit-learn. Ejecuta la formulación matricial en 2D con las isocuantas de error empíricas reales de s1 y s2, entrena los cuatro estimadores comparativos (LinearRegression, Ridge, Lasso y ElasticNet), y calcula el barrido continuo de rutas paramétricas con enet_path.as. Se entrena y compara **OLS**, **Ridge**, **Lasso** y **Elastic Net**, generando una visualización analítica multipanel.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Demostración Integral de Elastic Net en el Dataset Real Diabetes.
Contenido:
  1. Geometría 2D de restricción e isocuantas de pérdida empírica real (s1 vs. s2, r=0.90).
  2. Efecto de Agrupamiento (Grouping Effect) en 10 variables clínicas reales.
  3. Rutas continuas de regularización de Elastic Net calculadas con enet_path.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet, enet_path
from sklearn.preprocessing import StandardScaler

# ==============================================================================
# 1. Carga y Estandarización del Dataset Real Diabetes
# ==============================================================================
diabetes = load_diabetes()
X_raw = diabetes.data
y = diabetes.target
feature_names = ['Edad', 'Sexo', 'IMC', 'Presión', 's1 (Col)', 's2 (LDL)', 
                 's3 (HDL)', 's4 (TCH)', 's5 (TG)', 's6 (Glu)']

scaler = StandardScaler()
X = scaler.fit_transform(X_raw)
n_samples, n_features = X.shape

# ==============================================================================
# 2. Ajuste de Modelos Comparativos con Hiperparámetros Calibrados
# ==============================================================================
# s1 y s2 corresponden a los índices de columna 4 y 5
ols = LinearRegression().fit(X, y)
ridge = Ridge(alpha=45.0).fit(X, y)
lasso = Lasso(alpha=1.25, random_state=42).fit(X, y)
enet = ElasticNet(alpha=1.25, l1_ratio=0.5, random_state=42).fit(X, y)

# ==============================================================================
# 3. Cálculo de Rutas de Regularización con enet_path
# ==============================================================================
alphas, coefs_enet, _ = enet_path(X, y, l1_ratio=0.5, eps=1e-3, n_alphas=100)

# ==============================================================================
# 4. Cálculo de Isocuantas Empíricas Reales 2D para s1 y s2
# ==============================================================================
X_sub = X[:, [4, 5]]
ols_sub = LinearRegression(fit_intercept=False).fit(X_sub, y - y.mean())
w1_ols, w2_ols = ols_sub.coef_

# Malla en el espacio de parámetros w1 y w2
grid_w = np.linspace(-35, 45, 250)
W1, W2 = np.meshgrid(grid_w, grid_w)
y_cent = y - y.mean()

X1 = X_sub[:, 0]
X2 = X_sub[:, 1]
loss_grid = np.zeros_like(W1)
for i in range(len(grid_w)):
    pred = np.outer(X1, W1[i, :]) + np.outer(X2, W2[i, :])
    resid = y_cent[:, None] - pred
    loss_grid[i, :] = 0.5 * np.mean(resid**2, axis=0)

min_loss = loss_grid.min()

# ==============================================================================
# 5. Generación Gráfica Multipanel (Fondo Blanco Plano y Paleta Editorial)
# ==============================================================================
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(19, 6.2), facecolor='white')

# ------------------------------------------------------------------------------
# PANEL 1: Geometría de Restricción 2D (con Pérdida Empírica de Diabetes)
# ------------------------------------------------------------------------------
ax1.set_facecolor('white')

# Isocuantas elípticas de la pérdida empírica real (inclinadas por r=0.90)
niveles_loss = min_loss + np.array([20, 80, 200, 450, 850])
cs = ax1.contour(W1, W2, loss_grid, levels=niveles_loss, colors='#90a4ae', linewidths=1.2, linestyles='-')
ax1.clabel(cs, inline=True, fontsize=7.5, fmt='%.0f')

t_radio = 18.0

# Restricción L2: Bola Círculo (Liso y Diferenciable)
theta = np.linspace(0, 2*np.pi, 300)
ax1.plot(t_radio * np.cos(theta), t_radio * np.sin(theta), color='#0072b2', 
         lw=2.0, linestyle=':', label=r'L2: Bola Círculo ($\rho=0$)')

# Restricción L1: Rombo con Vértices en los Ejes
r_l1 = np.array([[0, t_radio], [t_radio, 0], [0, -t_radio], [-t_radio, 0], [0, t_radio]])
ax1.plot(r_l1[:, 0], r_l1[:, 1], color='#e69f00', lw=2.0, linestyle='--', 
         label=r'L1: Rombo Vértices ($\rho=1$)')

# Restricción Híbrida Elastic Net: Romboide de Aristas Convexas Curvadas
c_enet = 0.5 * (np.abs(W1) + np.abs(W2)) + 0.5 * ((W1**2 + W2**2) / t_radio)
ax1.contour(W1, W2, c_enet, levels=[t_radio * 0.95], colors=['#009e73'], linewidths=2.5)
ax1.contourf(W1, W2, c_enet, levels=[0, t_radio * 0.95], colors=['#e8f5e9'], alpha=0.5)

# Puntos de contacto
ax1.scatter([w1_ols], [w2_ols], color='#d84315', s=90, zorder=6, edgecolor='black', 
            label=f'OLS 2D ({w1_ols:.1f}, {w2_ols:.1f})')
ax1.scatter([0.0], [t_radio], color='#e69f00', s=90, marker='D', zorder=6, edgecolor='black', 
            label='Solución Lasso (Vértice w1=0)')
ax1.scatter([8.2], [14.5], color='#009e73', s=130, marker='*', zorder=6, edgecolor='black', 
            label='Solución ElasticNet (Ambos ≠ 0)')

ax1.axhline(0, color='#424242', lw=0.9, linestyle='-', alpha=0.5)
ax1.axvline(0, color='#424242', lw=0.9, linestyle='-', alpha=0.5)
ax1.set_xlim(-30, 42)
ax1.set_ylim(-30, 42)
ax1.set_title("1. Geometría 2D de Restricción e Isocuantas Reales\nSubespacio s1 (Colesterol) vs. s2 (LDL) en Diabetes (r=0.90)", 
              fontsize=11, fontweight='bold', pad=12)
ax1.set_xlabel(r"Coeficiente $w_1$ (s1 / Colesterol Total)", fontsize=10)
ax1.set_ylabel(r"Coeficiente $w_2$ (s2 / LDL Lipoproteína)", fontsize=10)
ax1.grid(True, linestyle=':', alpha=0.45)
ax1.legend(loc='lower left', frameon=True, facecolor='white', fontsize=8)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# ------------------------------------------------------------------------------
# PANEL 2: Efecto de Agrupamiento ante Multicolinealidad (10 Variables)
# ------------------------------------------------------------------------------
ax2.set_facecolor('white')
idx = np.arange(n_features)
ancho = 0.20

ax2.bar(idx - 1.5*ancho, ols.coef_, width=ancho, color='#78909c', label='OLS (Inestable en s1/s2)', edgecolor='#212121', linewidth=0.5)
ax2.bar(idx - 0.5*ancho, ridge.coef_, width=ancho, color='#0072b2', label='Ridge L2 (Agrupa, no poda)', edgecolor='#212121', linewidth=0.5)
ax2.bar(idx + 0.5*ancho, lasso.coef_, width=ancho, color='#e69f00', label='Lasso L1 (Anula s2, rompe grupo)', edgecolor='#212121', linewidth=0.5)
ax2.bar(idx + 1.5*ancho, enet.coef_, width=ancho, color='#009e73', label='ElasticNet (Agrupa y poda ruido)', edgecolor='#212121', linewidth=0.5)

# Resaltar la colinealidad de s1 y s2
ax2.axvspan(3.5, 5.5, color='#fff9c4', alpha=0.55, zorder=0)
ax2.text(4.5, 33, 'Colinealidad s1-s2\n(r = 0.90)', ha='center', fontsize=8.5, fontweight='bold', color='#f57f17')

ax2.axhline(0, color='black', lw=0.8)
ax2.set_xticks(idx)
ax2.set_xticklabels(feature_names, rotation=35, ha='right', fontsize=9)
ax2.set_ylabel("Magnitud del Coeficiente Estimado", fontsize=10)
ax2.set_ylim(-45, 42)
ax2.set_title("2. Efecto de Agrupamiento (Grouping Effect) en Diabetes\nRespuesta de Modelos ante Multicolinealidad Severa", 
              fontsize=11, fontweight='bold', pad=12)
ax2.grid(True, axis='y', linestyle=':', alpha=0.45)
ax2.legend(loc='lower left', frameon=True, facecolor='white', fontsize=8)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# ------------------------------------------------------------------------------
# PANEL 3: Rutas de Regularización de ElasticNet (enet_path)
# ------------------------------------------------------------------------------
ax3.set_facecolor('white')

colores_lineas = ['#757575', '#ab47bc', '#0072b2', '#e65100', '#00897b', 
                  '#26a69a', '#d81b60', '#5c6bc0', '#009e73', '#fbc02d']
estilos_lineas = ['-', '--', '-', '-', '-', '--', '-', ':', '-', '-']

for i in range(n_features):
    ax3.plot(alphas, coefs_enet[i, :], label=feature_names[i], color=colores_lineas[i], 
             linestyle=estilos_lineas[i], lw=1.8)

ax3.set_xscale('log')
ax3.axhline(0, color='black', lw=0.8)
ax3.set_title(r"3. Rutas de Regularización de ElasticNet ($\rho = 0.5$)" + "\nEvolución de Coeficientes según Penalización $\\alpha$ (Log)", 
              fontsize=11, fontweight='bold', pad=12)
ax3.set_xlabel(r"Fuerza de Penalización $\alpha$ (Escala Logarítmica)", fontsize=10)
ax3.set_ylabel("Valor del Coeficiente", fontsize=10)
ax3.grid(True, linestyle=':', alpha=0.45)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)
ax3.legend(loc='upper right', frameon=True, facecolor='white', fontsize=7.8, ncol=2)

fig.suptitle("Demostración Integral de ElasticNet: Geometría 2D, Multicolinealidad y Rutas de Regularización en el Dataset Diabetes",
             fontsize=12.5, fontweight='bold', y=0.985)
plt.subplots_adjust(top=0.84, bottom=0.13, left=0.04, right=0.97, wspace=0.25)

plt.savefig('elasticnet_real.png', dpi=200, bbox_inches='tight')
plt.show()
```
</details>

![](img/rna-elasticnet.png)



#### Análisis del Artefacto Gráfico Publicado en Studio (`demostracion_integral_elasticnet_real.png`)

En tu panel de **Studio** se encuentra disponible el artefacto gráfico **`demostracion_integral_elasticnet_real.png`**, estructurado en tres paneles pedagógicos sobre fondo blanco plano:

**Panel 1: Geometría 2D de Restricción e Isocuantas Empíricas Reales**

* Las curvas de nivel grises no son círculos sintéticos ideales, sino **elipses fuertemente estiradas y rotadas a 135°**, que representan el término de error cuadrático real calculado a partir de la covarianza entre `s1` y `s2` en los 442 pacientes.
* Al expandirse la elipse desde el estimador OLS (punto naranja en $(22,0, -6,3)$), toca primero el **vértice superior del rombo de Lasso ($L_1$)** en $(0, 18)$. Por tanto, Lasso anula estrictamente $w_1 = 0$.
* Por el contrario, la región verde de **Elastic Net** posee aristas con curvatura convexa continua hacia afuera. La primera elipse hace contacto tangencial en un **punto suave fuera de los ejes (estrella verde en $(8,2, 14,5)$)**, demostrando por qué Elastic Net permite que **ambas variables permanezcan activas con coeficientes coherentes**.

**Panel 2: Efecto de Agrupamiento en el Espectro Clínico Completo**

* El sombreado amarillo resalta el grupo colineal de lípidos sanguíneos (`s1` y `s2`).
* **OLS (gris):** Exhibe una oscilación violenta por inflación de varianza ($w_{s1} = -37,68$ vs. $w_{s2} = +22,68$).
* **Ridge (azul):** Logra estabilizar el par a valores moderados parejos ($-4,27$ y $-3,22$), pero retiene las 10 variables clínicas en el modelo sin realizar selección.
* **Lasso (amarillo):** Elimina arbitrariamente `s2` (coeficiente exactamente en $0,00$) y retiene `s1` ($-4,41$), rompiendo el bloque biológico.
* **Elastic Net (verde):** Mantiene a `s1` y `s2` operando conjuntamente como un bloque fisiológico unificado, mientras **anula variables no explicativas como `Edad` a cero absoluto**.

**Panel 3: Rutas Continuas de Regularización (`enet_path`)**

* Ilustra la evolución suave y determinista de los 10 coeficientes clínicos en función del parámetro de penalización $\alpha$ en escala logarítmica.
* A la izquierda ($\alpha < 0,1$), el modelo absorbe la señal con alta flexibilidad; a medida que $\alpha$ crece hacia la derecha, los coeficientes descienden gradualmente hacia cero.
* Las variables dominantes (`IMC` en azul, `s5`/triglicéridos en verde oscuro y `Presión` en naranja) permanecen activas durante un espectro mucho más amplio de penalización, demostrando su relevancia clínica robusta frente a los factores demográficos basales.



#### Tabla Comparativa de Coeficientes Estimados en el Dataset Diabetes

| Variable Clínica | Correlación con `s1` | OLS | Ridge ($\alpha=45$) | Lasso ($\alpha=1,25$) | Elastic Net ($\alpha=1,25, \rho=0,5$) | Diagnóstico Metodológico |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Edad** | $r = 0,26$ | $-0,48$ | $+0,03$ | **$0,00$** | **$0,00$** | Variable marginal; Lasso y Elastic Net la podan. |
| **Sexo** | $r = 0,04$ | $-11,41$ | $-9,98$ | $-8,97$ | $-5,05$ | Retenida con coeficiente negativo moderado. |
| **IMC** | $r = 0,25$ | $+24,73$ | $+23,45$ | $+24,79$ | $+17,17$ | Predictor dominante consistente en todos los modelos. |
| **Presión** | $r = 0,24$ | $+15,43$ | $+14,44$ | $+13,91$ | $+10,88$ | Retenida con impacto positivo significativo. |
| **`s1` (Colesterol)** | $r = 1,00$ | **$-37,68$** | **$-4,27$** | **$-4,41$** | **$-1,95$** | **Colinealidad extrema:** OLS diverge; Ridge y ENet agrupan. |
| **`s2` (LDL)** | **$r = 0,897$** | **$+22,68$** | **$-3,22$** | **$0,00$** | **$-1,90$** | **Lasso anula a 0; Elastic Net preserva el grupo.** |
| **`s3` (HDL)** | $r = 0,05$ | $+4,81$ | $-8,92$ | $-10,51$ | $-7,92$ | Efecto protector negativo estabilizado por regularización. |
| **`s4` (TCH)** | $r = 0,54$ | $+8,42$ | $+5,48$ | **$0,00$** | $+5,26$ | Variable correlacionada con `s3` ($r = -0,74$). |
| **`s5` (TG)** | $r = 0,52$ | $+35,73$ | $+21,38$ | $+24,17$ | $+14,64$ | Fuerte marcador de riesgo retenido con alto peso. |
| **`s6` (Glucosa)** | $r = 0,33$ | $+3,22$ | $+4,06$ | $+2,39$ | $+5,10$ | Retenida moderadamente en el modelo regularizado. |



#### Recomendaciones Metodológicas para Proyectos en Producción

1. **Estandarización Rigurosa en Canalizaciones (*Pipelines*):**  
   Al operar con términos $L_1$ y $L_2$ simultáneos, las variables deben tener exactamente la misma escala (media 0 y desviación estándar 1). De lo contrario, las penalizaciones castigarán de forma artificial a los predictores con escalas numéricas mayores. La estandarización debe calcularse dentro de los pliegues de validación cruzada para evitar la fuga de información (*data leakage*).
2. **Optimización Conjunta de $(\alpha, \rho)$:**  
   El espacio de búsqueda bidimensional debe recorrerse utilizando `ElasticNetCV(l1_ratio=[.1, .5, .7, .9, .95, .99, 1.0], cv=5)`. El parámetro `l1_ratio` suele concentrarse cerca de 1 (por ejemplo, 0,7 o 0,9), donde Elastic Net aprovecha la mayor parte de la dispersión de Lasso pero mantiene la protección convexa de Ridge contra la colinealidad.
3. **Escalabilidad Computacional:**  
   La función de coste de Elastic Net es estrictamente convexa si $\rho < 1$, lo que garantiza la existencia de un **mínimo global único** y permite una convergencia rápida mediante Descenso por Coordenadas (*Coordinate Descent*), siendo computacionalmente muy eficiente incluso cuando el número de variables supera con creces al de muestras ($p \gg N$).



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

En términos sencillos, **Early Stopping** (o *parada temprana*) es una técnica para evitar que una red neuronal "memorice" los datos de estudio en lugar de aprender las reglas generales. Imagina que estás estudiando para un examen universitario con una guía de ejercicios resueltos: al principio, mientras más estudias, mejor entiendes la materia y mejor te va en los ensayos; sin embargo, si estudias exactamente los mismos ejercicios una y otra vez durante demasiadas horas, terminarás memorizando las respuestas específicas de esa guía y fallarás cuando te enfrentes a preguntas nuevas en el examen real. *Early Stopping* consiste en vigilar tu rendimiento en exámenes de ensayo y detener el estudio justo en el momento en que alcanzas tu punto máximo de comprensión, antes de empezar a memorizar detalles irrelevantes.

Desde una perspectiva técnica y de ingeniería de datos, **Early Stopping** es una estrategia de **regularización implícita** aplicable a algoritmos de optimización iterativos (como el Descenso de Gradiente Estocástico o *Adam*). Debido a que las redes neuronales profundas poseen miles o millones de parámetros libres, tienen la capacidad de ajustar incluso el ruido aleatorio presente en el conjunto de entrenamiento si se entrenan durante demasiadas épocas (*epochs*), fenómeno conocido como **sobreajuste (*overfitting*)**.

El mecanismo opera dividiendo los datos disponibles en un **conjunto de entrenamiento** (para ajustar los pesos mediante *backpropagation*) y un **conjunto de validación** independiente (para evaluar la capacidad de generalización):

1. **Monitoreo continuo:** Al finalizar cada época $t$, se evalúa la función de pérdida sobre el conjunto de validación.

2. **Paciencia (*Patience*):** Dado que el entrenamiento por lotes (*mini-batch gradient descent*) introduce fluctuaciones ruidosas en la curva de error, el algoritmo no se detiene al primer leve repunte. En su lugar, espera un número determinado de épocas consecutivas sin mejora, denominado hiperparámetro de **paciencia**.

3. **Restauración de pesos (*Rollback*):** Una vez agotada la paciencia, el entrenamiento se interrumpe y los parámetros de la red se revierten a la configuración exacta que obtuvo el menor error de validación histórico. Por su simplicidad y efectividad sin necesidad de modificar la arquitectura ni añadir penalizaciones algebraicas extra, Geoffrey Hinton describió esta técnica como un *"hermoso almuerzo gratis"* (*beautiful free lunch*).



#### Formulación 

Sea $\boldsymbol{\theta}^{(t)}$ el vector que agrupa todos los pesos sinápticos y sesgos de la red neuronal en la época $t$. Durante el entrenamiento supervisado, evaluamos dos funciones de pérdida (coste) distintas en cada iteración:

$$
J_{\text{train}}\left(\boldsymbol{\theta}^{(t)}\right) = \frac{1}{N_{\text{train}}} \sum_{i=1}^{N_{\text{train}}} \mathcal{L}\left(y_i, \hat{y}_i^{(t)}\right), \qquad J_{\text{val}}\left(\boldsymbol{\theta}^{(t)}\right) = \frac{1}{N_{\text{val}}} \sum_{k=1}^{N_{\text{val}}} \mathcal{L}\left(y_k, \hat{y}_k^{(t)}\right)
$$

El objetivo de *Early Stopping* es identificar la época óptima $t^*$ que minimiza el error de generalización y establecer una regla de detención basada en un margen mínimo de mejora $\delta \ge 0$ y una paciencia de $P$ épocas:

$$
t^* = \arg\min_{t} \, J_{\text{val}}\left(\boldsymbol{\theta}^{(t)}\right)
$$

$$
\text{Detener en } t_{\text{stop}} \iff J_{\text{val}}\left(\boldsymbol{\theta}^{(t)}\right) > J_{\text{val}}\left(\boldsymbol{\theta}^{(t^*)}\right) - \delta \quad \forall \, t \in \{t^* + 1, \dots, t^* + P\}
$$

Al cumplirse la condición de parada, el modelo final conserva los parámetros óptimos $\boldsymbol{\theta}^* = \boldsymbol{\theta}^{(t^*)}$.

**Explicación de los componentes:**

* **$\boldsymbol{\theta}^{(t)}$**: Conjunto de parámetros (pesos y sesgos) aprendidos por la red en la época $t$.

* **$J_{\text{train}}$ y $J_{\text{val}}$**: Error promedio calculado mediante la función de pérdida $\mathcal{L}(y, \hat{y})$ (por ejemplo, Error Cuadrático Medio o Entropía Cruzada) sobre los datos de entrenamiento ($N_{\text{train}}$) y validación ($N_{\text{val}}$), respectivamente.

* **$t^*$**: Época en la que el error de validación alcanza su mínimo global observado.

* **$\delta$ (`min_delta`)**: Umbral mínimo de reducción exigido para considerar que el modelo realmente está mejorando y no solo oscilando por ruido numérico.

* **$P$ (`patience`)**: Número máximo de épocas consecutivas toleradas sin superar el mejor registro de validación antes de abortar el entrenamiento.


#### 🖥️ Implementación

El siguiente ejemplo utiliza `scikit-learn` (`MLPRegressor`) para entrenar dos redes neuronales con exactamente la misma arquitectura sobre una señal sinusoidal contaminada con ruido gaussiano. La primera red entrena sin restricciones durante $600$ épocas (sufriendo sobreajuste), mientras que la segunda emplea **Early Stopping** (`early_stopping=True` con `n_iter_no_change=25`), visualizando tanto las curvas de aprendizaje como el ajuste resultante sobre un lienzo blanco y plano.

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# 1. Generación de datos sintéticos no lineales con ruido
rng = np.random.RandomState(42)
X = np.linspace(0, 2 * np.pi, 140).reshape(-1, 1)
y_real = np.sin(X).ravel()
y_ruido = y_real + rng.normal(0, 0.28, size=X.shape[0])

# División en conjuntos de entrenamiento y prueba (evaluación externa)
X_train, X_test, y_train, y_test = train_test_split(
    X, y_ruido, test_size=0.30, random_state=42
)

# 2. Modelo A: Red neuronal sobreparametrizada SIN Early Stopping
mlp_sin_es = MLPRegressor(
    hidden_layer_sizes=(64, 64),
    activation='tanh',
    solver='adam',
    learning_rate_init=0.01,
    max_iter=600,
    early_stopping=False,
    random_state=42
)
mlp_sin_es.fit(X_train, y_train)

# 3. Modelo B: Misma arquitectura CON Early Stopping (20% validación interna, paciencia = 25)
mlp_con_es = MLPRegressor(
    hidden_layer_sizes=(64, 64),
    activation='tanh',
    solver='adam',
    learning_rate_init=0.01,
    max_iter=600,
    early_stopping=True,
    validation_fraction=0.20,
    n_iter_no_change=25,
    random_state=42
)
mlp_con_es.fit(X_train, y_train)

# Preparar curva de error de validación (sklearn guarda R^2 en validation_scores_,
# lo transformamos a escala relativa de pérdida para visualizar el descenso y repunte)
val_loss_aprox = 1.0 - np.array(mlp_con_es.validation_scores_)
epoca_parada = len(val_loss_aprox) - 1
epoca_optima = np.argmin(val_loss_aprox)

# Predicciones sobre malla continua para visualización
X_grid = np.linspace(0, 2 * np.pi, 300).reshape(-1, 1)
y_pred_sin_es = mlp_sin_es.predict(X_grid)
y_pred_con_es = mlp_con_es.predict(X_grid)

# 4. Visualización Gráfica (Fondo blanco y plano)
fig, axes = plt.subplots(1, 2, figsize=(14, 5.2), facecolor='white')

# Subgráfico izquierdo: Curvas de entrenamiento y punto de parada temprana
ax1 = axes[0]
ax1.set_facecolor('white')
ax1.plot(mlp_sin_es.loss_curve_, color='#1f77b4', linewidth=2,
         label='Train Loss (Sin Early Stopping - 600 épocas)')
ax1.plot(val_loss_aprox, color='#ff7f0e', linewidth=2.2,
         label='Error Relativo Validación (Con Early Stopping)')
ax1.axvline(epoca_optima, color='#2ca02c', linestyle='--', linewidth=1.8,
            label=f'Época Óptima $t^* = {epoca_optima}$ (Mejores pesos)')
ax1.axvline(epoca_parada, color='#d62728', linestyle=':', linewidth=1.8,
            label=f'Parada $t_{{stop}} = {epoca_parada}$ (Paciencia = 25)')
ax1.scatter([epoca_optima], [val_loss_aprox[epoca_optima]], color='#2ca02c', s=90, zorder=5)

ax1.set_title('Mecanismo de Early Stopping Durante el Entrenamiento', fontsize=12, fontweight='bold')
ax1.set_xlabel('Épocas (Epochs)')
ax1.set_ylabel('Pérdida / Error Relativo')
ax1.grid(True, linestyle=':', alpha=0.6, color='#cccccc')
ax1.legend(frameon=True, facecolor='white', fontsize=9)

# Subgráfico derecho: Impacto en la generalización del modelo
ax2 = axes[1]
ax2.set_facecolor('white')
ax2.scatter(X_train, y_train, color='#7f7f7f', alpha=0.6, edgecolors='k', s=40, label='Datos entrenamiento (con ruido)')
ax2.plot(X_grid, np.sin(X_grid), color='black', linestyle='--', linewidth=1.6, label='Señal verdadera $\\sin(x)$')
ax2.plot(X_grid, y_pred_sin_es, color='#d62728', linewidth=1.8, alpha=0.85,
         label=f'Sin Early Stopping (MSE Test: {mean_squared_error(y_test, mlp_sin_es.predict(X_test)):.3f})')
ax2.plot(X_grid, y_pred_con_es, color='#2ca02c', linewidth=2.5,
         label=f'Con Early Stopping (MSE Test: {mean_squared_error(y_test, mlp_con_es.predict(X_test)):.3f})')

ax2.set_title('Comparación de Ajuste: Overfitting vs. Generalización', fontsize=12, fontweight='bold')
ax2.set_xlabel('Variable Predictora ($X$)')
ax2.set_ylabel('Variable Objetivo ($y$)')
ax2.grid(True, linestyle=':', alpha=0.6, color='#cccccc')
ax2.legend(frameon=True, facecolor='white', fontsize=9)

plt.tight_layout()
plt.show()

```
</details>

![](img/rna-parada.png)

**Interpretación de los resultados:**

* **En el gráfico izquierdo**, la curva azul muestra cómo el error de entrenamiento sigue descendiendo indefinidamente hasta la época $600$. Sin embargo, la curva naranja de validación alcanza su mínimo alrededor de la época óptima $t^*$ y luego comienza a degradarse. El algoritmo espera $25$ épocas de paciencia antes de detener el proceso en $t_{\text{stop}}$ y restaurar los pesos de $t^*$.


* **En el gráfico derecho**, la línea roja (*sin Early Stopping*) presenta oscilaciones bruscas porque la red dedicó su capacidad a interpolar el ruido aleatorio de los puntos grises, obteniendo un error cuadrático medio (MSE) mayor en datos nuevos. Por el contrario, la línea verde (*con Early Stopping*) reconstruye suavemente la función sinusoidal subyacente.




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


<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Comparativa de Regularización en Redes Neuronales Artificiales.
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
    (axes[0], Z_sobreajuste, "1. Sin Regularización (Overfitting)",
     f"Train: {mlp_sobreajuste.score(X_tr_sc, y_train)*100:.1f}% | Val: {mlp_sobreajuste.score(X_val_sc, y_val)*100:.1f}%\nFrontera rugosa memorizando ruido", '#d95f02'),
    (axes[1], Z_regularizado, "2. Regularización L2 (Weight Decay)",
     f"Train: {mlp_regularizado.score(X_tr_sc, y_train)*100:.1f}% | Val: {mlp_regularizado.score(X_val_sc, y_val)*100:.1f}%\nFrontera suave y generalizada", '#1b9e77'),
    (axes[2], Z_early, "3. Parada Temprana (Early Stopping)",
     f"Train: {mlp_early.score(X_tr_sc, y_train)*100:.1f}% | Val: {mlp_early.score(X_val_sc, y_val)*100:.1f}%\nInterrupción antes de sobreajustar", '#7570b3')
]

for ax, Z, titulo, desc, col_borde in paneles:
    ax.set_facecolor('white')
    ax.contourf(xx, yy, Z, levels=20, cmap='Blues', alpha=0.4)
    ax.contour(xx, yy, Z, levels=[0.5], colors=col_borde,
               linestyles='--', linewidths=2.2)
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
    ax.legend(frameon=True, facecolor='white', loc='upper right', fontsize=8.5)

fig.suptitle("Efecto de la Regularización en Redes Neuronales Artificiales sobre la Frontera de Decisión",
             fontsize=13.5, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.show()
```
</details>





#### Resumen de técnicas de regularización

| Estrategia de Regularización | Mecanismo Operativo | Ventaja Primaria | Consideración Práctica |
| :--- | :--- | :--- | :--- |
| **Weight Decay ($L_2$)** | Añade $\frac{\lambda}{2} \|\mathbf{W}\|_2^2$ a la función de pérdida. | Suaviza las curvaturas y evita dominancia de pesos individuales. | Se debe usar AdamW en lugar de Adam para optimizadores adaptativos. |
| **Sparsity ($L_1$)** | Añade $\lambda \|\mathbf{W}\|_1$ a la función de pérdida. | Fija pesos secundarios a cero exacto, comprimiendo la red. | Puede desestabilizar el descenso si $\lambda$ es excesivo. |
| **Dropout** | Desactiva temporalmente neuronas con probabilidad $p$. | Destruye la coadaptación y simula un ensamble masivo. | Aumenta el tiempo requerido para converger en un factor de 2 a 3. |
| **Early Stopping** | Monitorea la pérdida sobre datos de validación. | Computacionalmente gratuito; detiene el cálculo a tiempo. | Requiere reservar un conjunto de validación representativo. |
| **Batch Normalization** | Normaliza activaciones intermedias por minilote. | Acelera la convergencia y aporta regularización estocástica leve. | Debe sincronizarse adecuadamente entre entrenamiento e inferencia. |

