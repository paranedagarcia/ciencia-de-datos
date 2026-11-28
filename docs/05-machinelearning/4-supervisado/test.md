
## El Perceptron


El **perceptrón** es la unidad atómica y el bloque de construcción fundamental de las redes neuronales artificiales. Para comprender cómo opera, se puede utilizar la **analogía de un comité de decisión o un jurado con votos ponderados**:

* **Las Entradas (Los Testimonios o Factores):**  
  Imagina que debes tomar una decisión binaria: *¿Apruebas o rechazas un crédito bancario?* (salida: Sí / No). Para decidir, recibes distintas piezas de información del solicitante: su nivel de ingresos ($x_1$), su historial crediticio ($x_2$) y su nivel de endeudamiento actual ($x_3$).
* **Los Pesos Sinápticos (La Importancia de cada Testimonio):**  
  No todas las variables tienen el mismo valor predictivo. El perceptrón asigna a cada entrada un número real o **peso** ($w_1, w_2, w_3$). Un historial crediticio impecable tendrá un peso positivo muy alto, mientras que una deuda alta tendrá un peso fuertemente negativo.
* **La Suma y el Sesgo (El Nivel de Exigencia):**  
  El perceptrón multiplica cada dato por su importancia y suma todos los puntos. A esa suma se le agrega un valor fijo llamado **sesgo (*bias*, $b$)**. El sesgo representa qué tan estricto es el banco por defecto: si el banco es muy desconfiado, el umbral de exigencia será muy alto para activar una respuesta afirmativa.
* **La Función Escalón (El Martillazo del Juez):**  
  Si la suma acumulada supera el umbral fijado ($\ge 0$), el perceptrón se "enciende" y emite un **1** (Crédito Aprobado). Si no alcanza el umbral, permanece apagado y emite un **0** (o **-1**, según la convención).



Inventado en 1957 por **Frank Rosenblatt** en el *Cornell Aeronautical Laboratory* (inspirado en el modelo neurobiológico de McCulloch y Pitts de 1943), el **perceptrón** es un clasificador lineal supervisado basado en una **Unidad de Umbral Lógico** (*Threshold Logic Unit*, TLU o LTU).

```
                                    Mecánica del Perceptrón Simple (TLU)
                                                      │
         ┌────────────────────────────────────────────┴────────────────────────────────────────────┐
         ▼                                                                                         ▼
1. Combinador Lineal (Pre-activación):                                      2. Función de Activación (No Linealidad Discreta):
   z = w₁x₁ + w₂x₂ + ... + wₘxₘ + b = wᵀx + b                                y = φ(z) = Escalón de Heaviside (1 si z ≥ 0, 0 en otro caso)
```

Formalmente, la operación matemática del perceptrón se divide en dos fases analíticas:

#### Paso 1: Combinación Lineal (*Pre-activación*)
$$
z = \sum_{i=1}^{m} w_i x_i + b = \mathbf{w}^T \mathbf{x} + b
$$

#### Paso 2: Función de Activación por Umbral (*Heaviside Step Function*)
$$
\hat{y} = \phi(z) = \begin{cases} 1 & \text{si } z \ge 0 \\ 0 & \text{si } z < 0 \end{cases} \qquad \Big(\text{o bien } \{-1, +1\} \text{ si se utiliza la función signo}\Big)
$$

#### Explicación Simple de sus Componentes y Argumentos:
* **$\mathbf{x} = [x_1, x_2, \dots, x_m]^T$:** Vector con las $m$ características continuas o binarias de entrada de la muestra.
* **$\mathbf{w} = [w_1, w_2, \dots, w_m]^T$:** Vector de **pesos sinápticos**, que determina la orientación perpendicular del hiperplano de separación en el espacio dimensional.
* **$b$ (*bias* o sesgo):** Término independiente constante que traslada el hiperplano fuera del origen de coordenadas. Comúnmente se formula de manera compacta como un peso adicional $w_0 = b$ asociado a una entrada constante ficticia $x_0 = 1$, de modo que $z = \tilde{\mathbf{w}}^T \tilde{\mathbf{x}}$.
* **$z$:** Entrada neta escalar (*net input* o pre-activación).
* **$\phi(\cdot)$:** Función de activación de umbral discreto. Convierte una combinación lineal de valores continuos en una clase discreta (clasificación binaria).
* **$\hat{y}$:** Etiqueta o clase predicha por la neurona.

---

### Aprendizaje del Perceptrón

A diferencia de las redes neuronales modernas que emplean funciones continuas diferenciables optimizadas por descenso de gradiente (como ReLU o Sigmoide), la función escalón del perceptrón tiene derivada nula en casi todos sus puntos y no es diferenciable en $z = 0$. Por esta razón, Rosenblatt diseñó una **regla de actualización guiada por el error** basada en la regla de Hebb (*"las células que disparan juntas, se conectan con mayor fuerza"*):

$$w_j^{(t+1)} = w_j^{(t)} + \Delta w_j, \qquad b^{(t+1)} = b^{(t)} + \Delta b$$

Donde los incrementos se calculan instancia a instancia según:

$$\Delta w_j = \eta \cdot (y - \hat{y}) \cdot x_j, \qquad \Delta b = \eta \cdot (y - \hat{y})$$

* **$y$:** Etiqueta verdadera de la muestra ($y \in \{0, 1\}$ o $\{-1, +1\}$).
* **$\hat{y}$:** Etiqueta predicha por el perceptrón.
* **$\eta > 0$ (`learning_rate`):** Tasa de aprendizaje, un escalar que modula la velocidad de giro y desplazamiento del hiperplano.

### Mecánica de Castigo y Recompensa (*Reward-Punishment*):
1. **Predicción Correcta ($y = \hat{y}$):** El error $(y - \hat{y}) = 0$. Los pesos permanecen inalterados (recompensa por acierto).
2. **Falso Negativo ($y = 1, \hat{y} = 0$):** El error es positivo. El peso se incrementa en dirección a $x_j$, girando el hiperplano para acercar la muestra al semiplano activo.
3. **Falso Positivo ($y = 0, \hat{y} = 1$):** El error es negativo. El peso se decrementa en dirección a $-x_j$, alejando la región activa de esa muestra.

---

### Teorema de Convergencia y la Limitación Fundamental del XOR

```
       Linealmente Separable (Compuerta AND)            Linealmente No Separable (Compuerta XOR)
                  x₂                                               x₂
                  ▲                                                ▲
              1   │   ● (Clase 0)    ■ (Clase 1)               1   │   ■ (Clase 1)    ● (Clase 0)
                  │         \                                      │
                  │          \  Hiperplano Separador               │      Imposible separar con
                  │           \ w₁x₁ + w₂x₂ + b = 0                │      una sola línea recta
              0   │   ● (0,0)  \     ● (Clase 0)               0   │   ● (Clase 0)    ■ (Clase 1)
                  └───┴──────────────┴──────► x₁                   └───┴──────────────┴──────► x₁
                      0              1                                 0              1
              (Resuelto por el Perceptrón)                    (Fallo de Minsky & Papert, 1969)
```

1. **Teorema de Convergencia de Rosenblatt:**  
   Si un conjunto de entrenamiento es **linealmente separable** (es decir, existe al menos un hiperplano plano capaz de dividir perfectamente ambas clases sin error), el algoritmo del perceptrón **tiene garantizado converger a una solución sin errores en un número finito de pasos**.
2. **La Limitación de Minsky y Papert (1969):**  
   En su célebre monografía *Perceptrons*, Marvin Minsky y Seymour Papert demostraron matemáticamente que una sola neurona TLU es incapaz de modelar funciones lógicas que no sean linealmente separables, siendo el caso más paradigmático la compuerta **XOR (Disyunción Exclusiva)**.  
   * Una compuerta **AND** o **OR** se puede resolver con un solo hiperplano.  
   * La compuerta **XOR** requiere al menos dos rectas divisorias combinadas.
3. **El Salto hacia el Perceptrón Multicapa (MLP):**  
   Esta limitación histórica provocó el primer "invierno de la inteligencia artificial", el cual se superó al descubrir que **apilando múltiples perceptrones en capas sucesivas (capa oculta + capa de salida)** y sustituyendo la función escalón discontinua por funciones continuas y diferenciables (como la sigmoide o tanh), las redes neuronales pueden aprender representaciones intermedias y modelar cualquier función no lineal mediante el algoritmo de **retropropagación (*backpropagation*)**.

---

### Implementación

El siguiente código implementa la clase `Perceptron` en NumPy puro con la regla de Rosenblatt exacta. Entrena el modelo para resolver la compuerta lógica **AND** en dos dimensiones y exporta el gráfico comparativo a tu panel de Studio:

```python
"""
Módulo Académico: Implementación del Perceptrón Simple de Rosenblatt desde Cero.
Programa: Ciencia e Ingeniería de Datos.
"""

import numpy as np
import matplotlib.pyplot as plt

class PerceptronSimple:
    """Clasificador Perceptrón basado en la Unidad de Umbral Lógico (TLU)."""
    def __init__(self, learning_rate=0.1, n_epochs=50):
        self.eta = learning_rate
        self.n_epochs = n_epochs
        self.w_ = None
        self.b_ = None
        self.errores_ = []

    def fit(self, X, y):
        """Ajusta los pesos según la regla de aprendizaje de Rosenblatt."""
        np.random.seed(42)
        n_samples, n_features = X.shape
        # Inicialización de pesos y sesgo en cero o valores pequeños
        self.w_ = np.zeros(n_features)
        self.b_ = 0.0

        for epoch in range(1, self.n_epochs + 1):
            errores = 0
            for xi, target in zip(X, y):
                # Cálculo de la salida predicha y_hat = phi(w^T x + b)
                prediccion = self.predict(xi)
                error = target - prediccion
                
                # Actualización de parámetros si hubo fallo
                if error != 0:
                    update = self.eta * error
                    self.w_ += update * xi
                    self.b_ += update
                    errores += int(error != 0)
            
            self.errores_.append(errores)
            # Detener si se alcanza convergencia perfecta (Teorema de Rosenblatt)
            if errores == 0:
                print(f"Convergencia perfecta alcanzada en la época {epoch}.")
                break
        return self

    def net_input(self, X):
        """Calcula la pre-activación lineal z = w^T x + b."""
        return np.dot(X, self.w_) + self.b_

    def predict(self, X):
        """Aplica la función escalón Heaviside: 1 si z >= 0, sino 0."""
        return np.where(self.net_input(X) >= 0.0, 1, 0)

# ==============================================================================
# Conjunto de Entrenamiento: Compuerta Lógica AND (Linealmente Separable)
# ==============================================================================
X = np.array([
    [0.0, 0.0],
    [0.0, 1.0],
    [1.0, 0.0],
    [1.0, 1.0]
])
y = np.array()

# Entrenamiento del modelo
ppn = PerceptronSimple(learning_rate=0.2, n_epochs=20)
ppn.fit(X, y)

print("Parámetros aprendidos:")
print(f"  Pesos (w1, w2): {ppn.w_}")
print(f"  Sesgo (b):      {ppn.b_:.4f}")
print("Predicciones finales:")
for xi, yi in zip(X, y):
    print(f"  Entrada: {xi.astype(int)} -> Real: {yi} | Predicho: {ppn.predict(xi)}")
```

---

## 6. Análisis del Artefacto Gráfico Publicado en Studio

En tu panel de **Studio** se encuentra disponible el artefacto gráfico **`demostracion_perceptron_simple.png`**, estructurado en dos paneles analíticos sobre fondo blanco plano:

```
      Panel 1: Arquitectura de la Neurona               Panel 2: Frontera de Decisión Lineal
  ┌──────────────────────────────────────────┐       ┌──────────────────────────────────────────┐
  │   [x₁] ──(w₁)──►                         │       │   x₂                                     │
  │                  ┌───┐     ┌──────┐      │       │   1.0 ┼   ● (0,1)        ■ (1,1) (Activo)│
  │   [x₂] ──(w₂)──► │ ∑ │─z─► │ φ(z) │─► ŷ  │       │       │            \                 │
  │                  └───┘     └──────┘      │       │   0.5 ┼             \  Hiperplano    │
  │   [xm] ──(wm)──►   ▲                     │       │       │              \ wᵀx + b = 0   │
  │                    │                     │       │   0.0 ┼   ● (0,0)     ● (1,0)        │
  │                   [b] (Sesgo)            │       │       └───┴──────────┴──────► x₁     │
  └──────────────────────────────────────────┘       └──────────────────────────────────────────┘
```

1. **Panel 1 (Arquitectura y Flujo Operacional de la TLU):**  
   Ilustra cómo el vector de entradas ($x_1, x_2, \dots, x_m$) ingresa a través de los enlaces ponderados sinápticos ($w_1, w_2, \dots, w_m$) junto con el nodo de sesgo ($b$). El núcleo del nodo realiza la **suma ponderada** $z = \mathbf{w}^T\mathbf{x} + b$ y luego la transmite a la **función de activación de umbral** $\phi(z)$, que determina el disparo binario hacia la salida $\hat{y} \in \{0, 1\}$.
2. **Panel 2 (Geometría de Separabilidad Lineal en la Compuerta AND):**  
   Muestra el plano bidimensional de características $(x_1, x_2)$:
   * La **línea discontinua naranja** representa el hiperplano discriminante aprendido ($\mathbf{w}^T\mathbf{x} + b = 0$), que actúa como una frontera estricta.
   * Los tres puntos azules en $(0,0), (0,1)$ y $(1,0)$ caen en el semiplano inferior inactivo ($\hat{y} = 0$).
   * El punto verde en $(1,1)$ queda aislado en la región superior activa ($\hat{y} = 1$).  
   Esto evidencia visualmente la condición de **separabilidad lineal exacta** que requiere el perceptrón de Rosenblatt para converger.

