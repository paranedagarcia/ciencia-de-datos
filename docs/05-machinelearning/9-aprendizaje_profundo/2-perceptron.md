---
id: perceptron
title: "El Perceptron"
sidebar_label: "📄 El Perceptron"
description: "El Perceptron es "
hide_title: true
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

:::info[Ejecutar simulación]
Descarga: [perceptron_pyscript.html](/files/perceptron_pyscript.html)

En una carpeta, y luego accede a ella:
```
cd c:\proyectos\perceptron-lab
python -m http.server 8000
```

Luego abre http://localhost:8000/perceptron_pyscript.html en tu navegador (requiere conexión a internet la primera vez para cargar PyScript y NumPy).
:::

<iframe
  src="/ciencia-de-datos/files/backpropagation.html"
  title="Demo interactiva"
  width="100%"
  height="680"
  style={{ border: 0 }}
  allowFullScreen
/>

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



