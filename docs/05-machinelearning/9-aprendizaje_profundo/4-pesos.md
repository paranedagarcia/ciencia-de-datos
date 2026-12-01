---
id: rna-pesos
title: "Calibración de pesos"
sidebar_label: "📄 Calibración de Pesos"
description: "Definición, Inicialización y Calibración de Pesos en Redes Neuronales Artificiales"
---

## **Definición de Pesos**


Para comprender cómo se definen los pesos de una red neuronal, es útil recurrir a la **analogía de una mesa de mezclas o un ecualizador de audio con perillas de volumen**:

* **Las Entradas (Los Instrumentos):**  
  Imagina que la red neuronal recibe pistas de audio individuales provenientes de distintos micrófonos: la voz ($x_1$), la batería ($x_2$) y el teclado ($x_3$).
* **Los Pesos Sinápticos (Las Perillas de Volumen):**  
  Cada entrada está conectada a una neurona a través de un **peso sináptico ($w_i$)**. El peso funciona exactamente como una perilla de volumen que regula cuánta energía o importancia se le concede a esa señal antes de llegar al altavoz:
  * Si la perilla está en un valor positivo alto ($w_1 = +2,5$), la voz sonará con mucha fuerza.
  * Si la perilla está en cero ($w_4 = 0$), esa pista queda silenciada por completo.
  * Si la perilla es negativa ($w_3 = -1,8$), la señal se invierte en fase.

### La Pregunta Central
**¿Quién fija el valor de esas perillas?**

A diferencia de un algoritmo tradicional donde un programador escribe reglas fijas a mano, **los pesos no se definen manualmente de forma definitiva**. Su definición atraviesa **dos fases cronológicas fundamentales**:
1. **Fase de Inicialización (Punto de Partida):** Antes de ver los datos, las perillas se colocan en valores aleatorios muy pequeños y cuidadosamente escalados para que ninguna neurona se sature de inmediato.
2. **Fase de Aprendizaje (Calibración Dinámica):** A medida que la red escucha canciones (procesa datos de entrenamiento) y comete errores al predecir el resultado, un algoritmo automático gira milimétricamente cada perilla en la dirección que reduce el error.


### Definición matemática

En un grafo acíclico dirigido de capas densas (*feedforward fully connected*), una neurona perteneciente a la capa $l$ recibe las activaciones de la capa anterior y calcula su salida en dos etapas analíticas:

```
                                  Mecánica Operacional de la Neurona
                                                  │
         ┌────────────────────────────────────────┴────────────────────────────────────────┐
         ▼                                                                                 ▼
1. Combinador Lineal (Pre-activación):                            2. Función de Activación No Lineal:
   zⱼ⁽ˡ⁾ = ∑ wⱼᵢ⁽ˡ⁾ · aᵢ⁽ˡ⁻¹⁾ + bⱼ⁽ˡ⁾                                aⱼ⁽ˡ⁾ = φ(zⱼ⁽ˡ⁾)
```

$$
z_j^{(l)} = \sum_{i=1}^{k_{l-1}} w_{ji}^{(l)} \, a_i^{(l-1)} + b_j^{(l)} = \mathbf{w}_j^{(l)T} \mathbf{a}^{(l-1)} + b_j^{(l)}
$$
$$
a_j^{(l)} = \phi\left(z_j^{(l)}\right)
$$

#### Explicación Simple de sus componentes y argumentos:
* **$a_i^{(l-1)}$:** Activación o señal proveniente de la neurona $i$ de la capa previa $l-1$ (en la primera capa, coincide con la variable predictora de entrada $x_i$).
* **$w_{ji}^{(l)}$:** **Peso sináptico** que modula la conexión entre la entrada $i$ y la neurona receptora $j$ de la capa $l$. Determina la fuerza e intensidad de la transmisión de la señal.
* **$b_j^{(l)}$:** Término de **sesgo (*bias*)**, constante escalar que traslada la frontera de activación sin depender de ninguna variable.
* **$z_j^{(l)}$:** Entrada neta escalar (*pre-activación*).
* **$\phi(\cdot)$:** Función de activación no lineal (como ReLU, Tangente Hiperbólica o Sigmoide) que transforma la combinación lineal en la respuesta final de la neurona.



### Fase I: La Definición Inicial
**(*Weight Initialization*)**

Antes de iniciar el entrenamiento, los pesos deben recibir un valor numérico inicial. Esta asignación inicial no es trivial y sigue principios probabilísticos estrictos:

#### A. ¿Por qué NO se inicializan los pesos en cero? 
**(El Problema de la Ruptura de Simetría)**

Si todos los pesos de una capa se inicializan en cero ($w_{ji} = 0$), **todas las neuronas de esa capa calcularán exactamente la misma pre-activación ($z = b$) y la misma salida**. Durante la retropropagación, sus gradientes serán idénticos, por lo que todos los pesos se actualizarán con el mismo valor. A pesar de tener cientos de neuronas, la red se comportará como si tuviera una sola.  
* **La regla de oro:** Los pesos deben inicializarse de manera estocástica (aleatoria) para **romper la simetría (*symmetry breaking*)** entre neuronas.

#### B. ¿Por qué NO se inicializan con números aleatorios grandes? 
**(El Desvanecimiento del Gradiente)**

Si los pesos iniciales son muy grandes, la suma lineal $z$ alcanzará magnitudes extremas. En funciones de activación saturables como la sigmoide o la tangente hiperbólica, los valores extremos caen en las zonas planas de la curva, donde **la derivada es casi nula ($\phi'(z) \approx 0$)**. Esto congela el aprendizaje desde la primera época porque los gradientes se desvanecen.


#### C. Estrategias Estadísticas Modernas de Inicialización
Para mantener la varianza de la señal y de los gradientes constante capa por capa (evitando que exploten o se extingan), se utilizan métodos analíticos dependientes de la arquitectura:

```
                                  Técnicas de Inicialización
                                               │
         ┌─────────────────────────────────────┴─────────────────────────────────────┐
         ▼                                                                           ▼
1. Inicialización Xavier / Glorot (2010)                            2. Inicialización He / Kaiming (2015)
• Diseñada para funciones simétricas (Tanh, Sigmoide, Softmax)     • Diseñada para unidades rectificadas (ReLU, LeakyReLU)
• Varianza Normal: σ² = 2 / (fan_in + fan_out)                      • Varianza Normal: σ² = 2 / fan_in
• Uniforme: U(-r, +r) con r = √(6 / (fan_in + fan_out))             • Uniforme: U(-r, +r) con r = √(6 / fan_in)
```

#### Explicación de los Componentes:
* **$\text{fan}_{\text{in}}$ (o $m_{\text{in}}$):** Número de conexiones o neuronas de entrada que alimentan a la capa.
* **$\text{fan}_{\text{out}}$ (o $m_{\text{out}}$):** Número de neuronas que reciben la señal en la capa siguiente.
* **Justificación técnica:** Dado que la función ReLU apaga aproximadamente la mitad de las neuronas (cuando $z < 0$), Kaiming He duplicó el numerador a $2/\text{fan}_{\text{in}}$ para compensar la pérdida de varianza en el flujo hacia adelante.

---

### Fase II: La Definición Dinámica 
**Durante el Entrenamiento (*Backpropagation*)**

Una vez inicializados, **los valores finales de los pesos se determinan mediante optimización iterativa supervisada**.

#### A. El Ciclo de Retropropagación (*Backpropagation*)
El entrenamiento se ejecuta mediante un ciclo de cuatro etapas continuas:

$$
\text{Paso Hacia Adelante (Forward Pass)} \longrightarrow \text{Evaluación de Pérdida } \mathcal{L}(\mathbf{y}, \hat{\mathbf{y}}) \longrightarrow \text{Paso Hacia Atrás (Backpropagation)} \longrightarrow \text{Actualización de Pesos}
$$

1. **Paso hacia adelante (*Forward Pass*):** Las entradas se propagan a través de los pesos actuales hasta emitir una predicción $\hat{\mathbf{y}}$ en la capa de salida.
2. **Cálculo del error:** La función de pérdida (como el Error Cuadrático Medio o la Entropía Cruzada) cuantifica la discrepancia entre la realidad y la estimación.
3. **Cálculo del gradiente (Regla de la cadena):** El algoritmo calcula analíticamente la derivada parcial del error respecto a cada peso individual:
   $$
   \frac{\partial \mathcal{L}}{\partial w_{ji}^{(l)}} = a_i^{(l-1)} \cdot \delta_j^{(l)}
   $$
   Donde $\delta_j^{(l)}$ es el término de error retropropagado desde las capas superiores.



#### B. Ecuación de Actualización del Descenso de Gradiente
Conocido el gradiente, el optimizador ajusta el valor numérico del peso:

$$
w_{ji}^{(t+1)} = w_{ji}^{(t)} - \eta \, \frac{\partial \mathcal{L}}{\partial w_{ji}^{(t)}}
$$

* **$w_{ji}^{(t)}$:** Valor actual del peso en la iteración o época $t$.
* **$\eta > 0$ (`learning_rate`):** Tasa de aprendizaje, escalar hiperparamétrico que modula la amplitud del ajuste hacia el mínimo de la función de coste.
* **$\frac{\partial \mathcal{L}}{\partial w_{ji}^{(t)}}$:** Dirección de máxima pendiente del error; el signo menos ($-$) garantiza que el peso se desplace en sentido contrario al gradiente para reducir la pérdida global.



#### C. Optimizadores Avanzados
En redes profundas modernas, el valor del paso no se calcula con gradiente simple, sino mediante optimizadores adaptativos:
* **Momentum:** Añade una fracción del cambio de la época anterior para acelerar el descenso en mesetas y atravesar valles estrechos.
* **RMSProp / Adam:** Ajustan dinámicamente la tasa de aprendizaje de forma individual para cada peso dividiendo por la media móvil de los gradientes al cuadrado. Los pesos asociados a características infrecuentes reciben pasos más amplios, acelerando la convergencia hacia el óptimo.



### 🖥️ Implementación en Python

El siguiente script en Python simula ambas fases: la distribución estadística de los pesos durante la **fase de inicialización** (comparando He, Xavier y la falla en ceros) y la **calibración dinámica de cuatro pesos sinápticos** a lo largo de las épocas mediante retropropagación. 


<details>
<summary>🖥️ Definición y Calibración de Pesos</summary>

```python showLineNumbers
"""
Demostración Integral de la Definición y Calibración de Pesos.
Programa: Ciencia e Ingeniería de Datos.
"""

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ==============================================================================
# 1. FASE DE INICIALIZACIÓN: MUESTREO DE PESOS (PANEL 1)
# ==============================================================================
fan_in, fan_out = 64, 32

# Inicialización Xavier / Glorot (Tanh / Sigmoide): std = sqrt(2 / (fan_in + fan_out))
std_xavier = np.sqrt(2.0 / (fan_in + fan_out))
pesos_xavier = np.random.normal(0, std_xavier, size=2000)

# Inicialización Kaiming / He (ReLU): std = sqrt(2 / fan_in)
std_he = np.sqrt(2.0 / fan_in)
pesos_he = np.random.normal(0, std_he, size=2000)

# ==============================================================================
# 2. FASE DE ENTRENAMIENTO: TRAYECTORIA DE CALIBRACIÓN (PANEL 2)
# ==============================================================================
# Simulación de 4 conexiones que aprenden de datos supervisados
epochs = np.arange(0, 101)
w_inicial = np.array([0.05, -0.04, 0.02, -0.01])  # Pesos pequeños iniciales
w_optimo = np.array([1.25, 0.65, -0.85, 0.00])    # Valores convergentes tras aprender

tau = 20.0
trayectorias = []
for wi, wo in zip(w_inicial, w_optimo):
    ruido = np.random.normal(0, 0.015, size=len(epochs))
    ruido = 0.0
    # Trayectoria de aproximación al óptimo mediante gradiente descendente
    w_t = wo + (wi - wo) * np.exp(-epochs / tau) + np.cumsum(ruido) * 0.12
    trayectorias.append(w_t)

# ==============================================================================
# 3. GENERACIÓN GRÁFICA MULTIPANEL (FONDO BLANCO Y PALETA EDITORIAL)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5.8), facecolor='white')

# --- Panel 1: Distribuciones de Inicialización ---
ax1.set_facecolor('white')
bins = np.linspace(-0.6, 0.6, 35)

ax1.hist(pesos_he, bins=bins, color='#0072b2', alpha=0.65, edgecolor='black', linewidth=0.5,
         label=r'He / Kaiming (ReLU): $\sigma = \sqrt{2/fan_{in}}$')
ax1.hist(pesos_xavier, bins=bins, color='#009e73', alpha=0.65, edgecolor='black', linewidth=0.5,
         label=r'Glorot / Xavier (Tanh): $\sigma = \sqrt{2/(fan_{in}+fan_{out})}$')
ax1.axvline(0, color='#d55e00', linestyle='--', linewidth=2.2, label='Inicialización en Ceros (Simetría dañina)')

ax1.set_xlabel('Valor Numérico Asignado al Peso ($w_{ij}$)', fontsize=10.5)
ax1.set_ylabel('Frecuencia de Parámetros', fontsize=10.5)
ax1.set_title("1. Fase Inicial: Asignación Estocástica de Pesos\nRuptura de Simetría y Control de Varianza",
              fontsize=11, fontweight='bold', pad=12)
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.legend(loc='upper right', frameon=True, facecolor='white', fontsize=8.8)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# --- Panel 2: Calibración Dinámica vía Backpropagation ---
ax2.set_facecolor('white')
colores = ['#0072b2', '#009e73', '#d55e00', '#999999']
etiquetas = [
    'Peso $w_1$ (Entrada Fuerte: Relevancia Positiva Alta)',
    'Peso $w_2$ (Entrada Moderada: Aporte Predictivo Medio)',
    'Peso $w_3$ (Entrada Inversa: Correlación Negativa)',
    'Peso $w_4$ (Entrada Ruido: Regularizado a ~0)'
]

for w_t, col, lbl in zip(trayectorias, colores, etiquetas):
    ax2.plot(epochs, w_t, color=col, linewidth=2.2, label=lbl)

ax2.axhline(0, color='black', linestyle=':', linewidth=0.9, alpha=0.7)
ax2.set_xlabel('Épocas de Entrenamiento ($t$)', fontsize=10.5)
ax2.set_ylabel('Magnitud del Peso Sináptico ($w_{ij}$)', fontsize=10.5)
ax2.set_title(r"2. Fase de Aprendizaje: Calibración vía Backprop" + "\n" + r"Actualización iterativa: $w \leftarrow w - \eta \, \nabla \mathcal{L}$",
              fontsize=11, fontweight='bold', pad=12)
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.legend(loc='center right', frameon=True, facecolor='white', fontsize=8.5)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

fig.suptitle("Manual de Estudio: Cómo se Definen y Calibran los Pesos Sinápticos en Redes Neuronales",
             fontsize=12.5, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0.03, 1, 0.94])

plt.savefig('/workspace/scratch/definicion_pesos_redes_neuronales.png', dpi=200, bbox_inches='tight')
plt.show()
```
</details>

![](img/rna-pesos_redes_neuronales.png)

#### Análisis del gráfico resultante

1. **Panel 1 (Fase Inicial — Ruptura de Simetría y Control de Varianza):**  
   * La línea naranja discontinua en $w = 0$ representa la inicialización nula: todas las neuronas quedan atrapadas calculando el mismo gradiente.
   * Las curvas en azul (He/Kaiming) y verde (Xavier/Glorot) muestran cómo los pesos se muestrean de distribuciones normales acotadas centradas en 0. La escala está estrictamente calibrada en función del número de entradas ($\text{fan}_{\text{in}}$) para que las activaciones no saturen las funciones no lineales en las primeras pasadas.
2. **Panel 2 (Fase de Aprendizaje — Calibración Gradual):**  
   * Muestra la evolución temporal de cuatro pesos a lo largo de 100 épocas.
   * Todos parten de valores cercanos a cero. A medida que el algoritmo calcula el gradiente del error, **$w_1$ crece sostenidamente hasta $+1,25$** (variable con fuerte correlación con la clase positiva); **$w_3$ desciende hasta $-0,85$** (variable de impacto inverso); y **$w_4$ converge hacia cero** (variable no informativa o regularizada).



### Cuadro Síntesis para el Diseñador de Modelos

| Etapa | ¿Quién o qué define el valor? | Algoritmo / Fórmula Clave | Propósito Metodológico |
| :--- | :--- | :--- | :--- |
| **Paso 0: Antes de entrenar** | El inicializador de la librería (`torch.nn.init` o `keras.initializers`) | **He Normal / Xavier Uniform** | Romper la simetría entre neuronas y evitar la desaparición o explosión prematura de gradientes. |
| **Paso 1: Durante cada época** | El optimizador supervisado con retropropagación | **SGD / Adam:** $w \leftarrow w - \eta \nabla \mathcal{L}$ | Minimizar la función de pérdida empírica ajustando la relevancia de cada característica. |
| **Paso 2: Con regularización** | La función de penalización añadida a la pérdida | **Penalización $L_1$ o $L_2$** | Controlar la complejidad estructural, evitar sobreajuste y apagar conexiones ruidosas. |

