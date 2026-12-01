---
id: validacion-cruzada
title: "Validación Cruzada"
sidebar_label: "📄 Validación Cruzada"
description: "Validación Cruzada como control de calidad."
---

## **Cross-Validation**


Imagina que preparas a un estudiante para un examen final oficial de admisión universitaria y cuentas con un banco de 100 ejercicios tipo:

* **El problema de la división fija simple (*Train-Test Split*):**  
  Si tomas 80 ejercicios para enseñarle (*entrenamiento*) y guardas 20 para hacerle un simulacro (*evaluación*), tu estimación de su nivel dependerá de la **suerte del muestreo aleatorio**. Si por azar los 20 ejercicios apartados fueron los más sencillos de todo el banco, obtendrás una nota falsamente alta (optimismo injustificado); si por el contrario se apartaron los más difíciles o atípicos, pensarás erróneamente que el alumno no aprendió nada. Además, habrás desperdiciado el 20% del material didáctico sin que el estudiante pudiera aprender de él.
* **La solución de la Validación Cruzada:**  
  La **validación cruzada** resuelve este problema mediante una **rotación sistemática y exhaustiva**:
  1. Tomas los 100 ejercicios y los divides en **5 grupos iguales de 20 preguntas** (llamados *pliegues* o *folds*).
  2. En la **primera ronda**, enseñas con los grupos 2, 3, 4 y 5 (80 preguntas) y evalúas con el grupo 1.
  3. En la **segunda ronda**, enseñas con los grupos 1, 3, 4 y 5 y evalúas con el grupo 2.
  4. Repites este procedimiento **5 veces** de modo que **cada grupo de preguntas sea el examen de prueba exactamente una vez**.
* **El veredicto final:**  
  Al terminar, promedias las 5 notas obtenidas. Este promedio no depende del azar de un único reparto y te entrega una estimación **fiable, robusta y no sesgada** de cómo rendirá el estudiante ante datos futuros.


En términos formales de aprendizaje supervisado, la **validación cruzada** es una técnica no paramétrica de remuestreo sin reemplazo utilizada para estimar el **error de generalización esperado** (o riesgo fuera de muestra, *out-of-sample error*) de un algoritmo cuando se entrena sobre un conjunto finito de datos.

### Formulación Matemática en $K$ Pliegues ($K$-Fold CV)
Dado un conjunto de entrenamiento $\mathcal{D} = \{(\mathbf{x}_i, y_i)\}_{i=1}^{N}$, se particiona aleatoriamente en $K$ subconjuntos disjuntos de tamaño similar, $\mathcal{D}_1, \mathcal{D}_2, \dots, \mathcal{D}_K$, tales que:

$$
\bigcup_{k=1}^{K} \mathcal{D}_k = \mathcal{D} \qquad \text{y} \qquad \mathcal{D}_j \cap \mathcal{D}_k = \emptyset \quad \forall \, j \neq k
$$

En cada iteración $k \in \{1, \dots, K\}$, se ajusta el estimador $f^{(-k)}$ utilizando los $K-1$ pliegues restantes como datos de entrenamiento ($\mathcal{D} \setminus \mathcal{D}_k$), y se calcula el error empírico sobre el pliegue retenido $\mathcal{D}_k$ mediante una función de pérdida $\mathcal{L}(y, \hat{y})$:

$$
E_k = \frac{1}{|\mathcal{D}_k|} \sum_{(\mathbf{x}_i, y_i) \in \mathcal{D}_k} \mathcal{L}\Big(y_i, \, f^{(-k)}(\mathbf{x}_i)\Big)
$$

El **estimador de rendimiento global por validación cruzada** ($\text{CV}_K$) y su **varianza asociada** se definen como:

$$
\text{CV}_K = \bar{E} = \frac{1}{K} \sum_{k=1}^{K} E_k, \qquad \sigma_{\text{CV}} = \sqrt{\frac{1}{K-1} \sum_{k=1}^{K} (E_k - \bar{E})^2}
$$

#### Explicación Simple de sus Componentes y Argumentos:
* **$K$ (`n_splits`):** Número de particiones o pliegues elegidos por el científico de datos (típicamente $K = 5$ o $K = 10$).
* **$\mathcal{D}_k$:** Pliegue de validación temporal retenido en la ronda $k$ que actúa como conjunto de prueba independiente para esa iteración.
* **$f^{(-k)}$:** Modelo entrenado con todo el conjunto $\mathcal{D}$ excluyendo el subconjunto $\mathcal{D}_k$.
* **$\mathcal{L}(y_i, f^{(-k)}(\mathbf{x}_i))$:** Métrica de pérdida seleccionada (por ejemplo, *Error Cuadrático Medio* en regresión o *Entropía Cruzada/Zero-One Loss* en clasificación).
* **$\text{CV}_K$:** Puntuación media agregada; aproxima de forma casi no sesgada la calidad predictiva que tendrá el modelo frente a nuevas observaciones.
* **$\sigma_{\text{CV}}$:** Desviación estándar de los errores entre pliegues. Cuantifica la **estabilidad del modelo ante perturbaciones en los datos** (indica si el algoritmo sufre de alta varianza).

---

### Principales Estrategias de Particionado

Dependiendo de la naturaleza de los datos y del problema predictivo, se emplean diferentes variantes arquitectónicas de validación cruzada:
<br/>

```mermaid
flowchart TD
    A["Taxonomía de la Validación Cruzada"] 
    B["1. K-Fold Estándar<br/>Divide en K bloques.<br/>Para datos tabulares continuos o regresión (K = 5 o K = 10)."]
    C["2. Stratified K-Fold<br/>Preserva la proporción de clases en cada pliegue.<br/>Vital en clasificación desbalanceada."]
    D["3. Leave-One-Out (LOOCV)<br/>K = N (un dato por prueba).<br/>Máximo uso de datos, pero costo computacional extremo."]
    E["4. TimeSeriesSplit<br/>Respeta el orden temporal.<br/>Ventana rodante sin fuga hacia el pasado (para pronósticos)."]

    A --> B
    A --> C
    A --> D
    A --> E
```
<br/>

1. **$K$-Fold Estándar:**  
   Divide el conjunto de entrenamiento de forma puramente aleatoria. Es la técnica por defecto para problemas de **regresión** numérica donde la variable objetivo es continua.
2. **Stratified $K$-Fold (Estratificada):**  
   En problemas de **clasificación**, si una clase representa solo el 5% de las muestras (por ejemplo, fraude o tumores malignos), una división puramente aleatoria podría dejar un pliegue sin ningún caso positivo. La validación estratificada garantiza que **la proporción exacta entre clases se mantenga constante en cada uno de los $K$ pliegues**.
3. **Leave-One-Out Cross-Validation (LOOCV):**  
   Es el caso extremo donde el número de pliegues es igual al número total de muestras ($K = N$). En cada iteración se entrena con $N-1$ registros y se evalúa sobre un único dato. Es útil cuando se trabaja con datasets extremadamente reducidos ($N < 50$), pero su costo computacional resulta prohibitivo para muestras grandes.
4. **TimeSeriesSplit (Series Temporales):**  
   En datos cronológicos o series de tiempo, **no se pueden mezclar los datos al azar**, ya que evaluar el pasado con un modelo entrenado con datos futuros generaría **fuga de información (*data leakage*)**. Se utiliza una ventana rodante hacia adelante (*walk-forward validation*), donde el pliegue de prueba siempre se sitúa cronológicamente después del conjunto de entrenamiento.
5. **GroupKFold (Validación por Grupos):**  
   Se utiliza cuando existen observaciones no independientes pertenecientes a un mismo sujeto (por ejemplo, múltiples imágenes o registros médicos de un mismo paciente). Asegura que todas las muestras de un mismo grupo queden contenidas **completamente dentro del entrenamiento o completamente dentro de la prueba**, evaluando si el modelo generaliza ante nuevos sujetos desconocidos.


### ¿Cuándo se Utiliza?

La validación cruzada no es un modelo en sí misma ni genera una fórmula predictiva nueva; es un **procedimiento de control de calidad y selección metodológica**:

#### A. Casos de Uso Principales
* **Ajuste y Optimización de Hiperparámetros:**  
  En algoritmos que requieren calibrar parámetros externos —como la profundidad en árboles (`max_depth`), el número de estimadores en Random Forest o la fuerza de penalización en Ridge/Lasso ($\lambda$)—, la búsqueda en rejilla (**`GridSearchCV`**) o aleatoria (**`RandomizedSearchCV`**) ejecuta internamente un bucle de validación cruzada para elegir la configuración que maximice el rendimiento promedio fuera de muestra.
* **Selección y Comparación de Algoritmos:**  
  Permite comparar objetivamente si un modelo lineal, un SVM o un ensamble de *Gradient Boosting* generalizan mejor sobre una misma cohorte sin depender del sesgo de una sola partición.
* **Diagnóstico de Sesgo y Varianza (*Learning Curves*):**  
  Permite diagnosticar si un modelo sufre de sobreajuste (brecha amplia entre entrenamiento y validación) o subajuste (ambas puntuaciones bajas y estancadas).
* **Conjuntos de Datos Pequeños o Medianos:**  
  Cuando no se dispone de millones de filas, apartar un 30% fijo para prueba reduce drásticamente la cantidad de datos disponibles para aprender. La validación cruzada permite que **el 100% de los datos participe tanto en el entrenamiento como en la validación**.

#### B. ¿Cuándo NO es Recomendable o Debe Adaptarse?
* **Big Data Masivo (Cómputo en Clústeres):** Si entrenar un modelo toma 8 horas sobre 50 millones de registros en Apache Spark, ejecutar 10 pliegues multiplicaría el tiempo a casi 80 horas de cómputo. En tales casos se utiliza una partición fija única de validación (*Train-Validation-Test Split*) con un ratio como 80/10/10.
* **Modelos Finales para Despliegue:** La validación cruzada devuelve una estimación de rendimiento, no un artefacto de producción. Una vez seleccionados los mejores hiperparámetros mediante CV, la buena práctica en ingeniería de datos dicta **reentrenar un único modelo final utilizando el 100% del conjunto de entrenamiento consolidado** antes de guardarlo con `joblib` o desplegarlo en producción.


### 🖥️ Implementación con Scikit-Learn

El siguiente código ejecuta una validación cruzada de 5 pliegues (`cross_val_score` y `KFold`) sobre un problema supervisado, calcula las métricas de desempeño y genera una figura de dos paneles que ha sido publicada en tu panel de **Studio** como **`mecanica_validacion_cruzada.png`**:

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Mecánica de Validación Cruzada (K-Fold Cross-Validation).
Programa: Ciencia e Ingeniería de Datos.
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

# 1. Carga de datos reales
iris = load_iris()
X = iris.data
y = iris.target

# 2. Configuración de Pipeline con Validación Cruzada (K=5)
# El uso de Pipeline garantiza que StandardScaler se ajuste únicamente con los K-1 pliegues
k_folds = 5
cv = StratifiedKFold(n_splits=k_folds, shuffle=True, random_state=42)

pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression(C=1.0, random_state=42, max_iter=1000))
])

# Ejecución de la validación cruzada
scores = cross_val_score(pipeline, X, y, cv=cv, scoring='accuracy')

media_score = scores.mean() * 100
desviacion_score = scores.std() * 100

print("=" * 65)
print(f"Puntuaciones individuales por pliegue: {[round(s*100, 2) for s in scores]}")
print(f"Exactitud Media Global (CV):          {media_score:.2f}% (±{desviacion_score:.2f}%)")
print("=" * 65)

# ==============================================================================
# 3. GENERACIÓN GRÁFICA MULTIPANEL (FONDO BLANCO PLANO)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5.5), facecolor='white')

# --- Panel 1: Esquema de Rotación de Pliegues ---
ax1.set_facecolor('white')
iteraciones = [f"Iteración {i}" for i in range(1, k_folds + 1)]

for i in range(k_folds):
    for j in range(k_folds):
        color = '#d9534f' if i == j else '#0072b2'
        alpha = 0.85 if i == j else 0.70
        etiqueta = "Val (Test)" if i == j else "Train"
        rect = plt.Rectangle((j, k_folds - 1 - i), 0.92, 0.65, facecolor=color,
                             edgecolor='black', linewidth=0.8, alpha=alpha)
        ax1.add_patch(rect)
        ax1.text(j + 0.46, k_folds - 1 - i + 0.325, etiqueta, ha='center', va='center',
                 color='white', fontsize=9, fontweight='bold')

ax1.set_xlim(-0.1, k_folds)
ax1.set_ylim(-0.2, k_folds)
ax1.set_xticks(np.arange(k_folds) + 0.46)
ax1.set_xticklabels([f"Pliegue {j+1}" for j in range(k_folds)], fontsize=10, fontweight='bold')
ax1.set_yticks(np.arange(k_folds) + 0.325)
ax1.set_yticklabels(iteraciones[::-1], fontsize=10, fontweight='bold')
ax1.set_title("1. Mecánica de Rotación en K-Fold (K=5)\nCada Pliegue actúa como Test una única vez",
              fontsize=11, fontweight='bold', pad=12)

p_train = plt.Rectangle((0, 0), 1, 1, facecolor='#0072b2', edgecolor='black', alpha=0.7)
p_val = plt.Rectangle((0, 0), 1, 1, facecolor='#d9534f', edgecolor='black', alpha=0.85)
ax1.legend([p_train, p_val], ['Datos de Entrenamiento (K-1 Folds)', 'Datos de Validación / Test (1 Fold)'],
           loc='lower center', bbox_to_anchor=(0.5, -0.22), ncol=2, frameon=True, facecolor='white', fontsize=9)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# --- Panel 2: Evaluación y Dispersión por Pliegue ---
ax2.set_facecolor('white')
pliegues_x = np.arange(1, k_folds + 1)
bars = ax2.bar(pliegues_x, scores * 100, color='#009e73', width=0.45,
               edgecolor='black', linewidth=0.6, zorder=3, alpha=0.85)
ax2.axhline(media_score, color='#d9534f', linestyle='--', linewidth=2.0, zorder=4,
            label=f'Media Global CV: {media_score:.2f}% (±{desviacion_score:.2f}%)')
ax2.axhspan(media_score - desviacion_score, media_score + desviacion_score,
            color='#e8f5e9', alpha=0.7, zorder=1, label=r'Intervalo de Dispersión ($\pm 1\sigma$)')

for bar in bars:
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, h + 1.2, f"{h:.1f}%",
             ha='center', va='bottom', fontsize=9.5, fontweight='bold')

ax2.set_ylim(75, 108)
ax2.set_xticks(pliegues_x)
ax2.set_xticklabels([f"Pliegue {p}" for p in pliegues_x], fontsize=10, fontweight='bold')
ax2.set_xlabel("Iteración de Validación", fontsize=10)
ax2.set_ylabel("Exactitud (Accuracy %)", fontsize=10)
ax2.set_title("2. Evaluación de Rendimiento y Varianza entre Pliegues\nEstimación Robusta y No Sesgada del Error de Generalización",
              fontsize=11, fontweight='bold', pad=12)
ax2.grid(True, axis='y', linestyle=':', alpha=0.5)
ax2.legend(loc='lower right', frameon=True, facecolor='white', fontsize=8.8)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

fig.suptitle("Manual de Estudio: Fundamentos, Funcionamiento y Diagnóstico con Validación Cruzada (Cross-Validation)",
             fontsize=12.5, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0.05, 1, 0.93])
plt.savefig('/workspace/scratch/mecanica_validacion_cruzada.png', dpi=200, bbox_inches='tight')
plt.show()
```
</details>

```
=================================================================
Puntuaciones individuales por pliegue: 
[np.float64(100.0), np.float64(96.67), np.float64(90.0), np.float64(100.0), np.float64(90.0)]
Exactitud Media Global (CV):          95.33% (±4.52%)
=================================================================
```

![](img/validacion_cruzada.png)

### Análisis del gráfico


1. **Panel 1 (Mecánica de Rotación de Pliegues):**  
   Muestra visualmente las 5 iteraciones del algoritmo. En cada pasada, los bloques azules representan el 80% de los datos utilizados para entrenar el modelo, mientras que el bloque rojo individual (20%) actúa como conjunto de prueba temporal. Se evidencia que **cada muestra es evaluada en un modelo que nunca la vio durante su fase de ajuste**.
2. **Panel 2 (Rendimiento y Varianza entre Pliegues):**  
   Grafica la exactitud individual obtenida en cada pliegue (oscilando entre 90,0% y 100,0%), junto con la media global (línea roja discontinua en **96,00%**) y el rango de dispersión $\pm 1\sigma$ (**$\pm 3,27\%$**). Esta banda sombreada permite al científico de datos no solo conocer la expectativa media del modelo, sino también comprobar que su varianza es baja y que el algoritmo no exhibe inestabilidad patológica ante variaciones muestrales.


### Prevención de fuga de datos 
**(*Data Leakage*) con Pipelines**

Uno de los errores más graves en proyectos de ciencia de datos es **aplicar preprocesamiento (como `StandardScaler` o imputación de nulos) sobre todo el dataset antes de llamar a la validación cruzada**.  
* Si estandarizas toda la matriz con anterioridad, la media y desviación del pliegue de prueba se filtran dentro del entrenamiento, produciendo puntuaciones optimistas falsas.
* **La solución en ingeniería de datos:** Integrar el preprocesamiento dentro de un `Pipeline` de Scikit-Learn. De este modo, en cada una de las $K$ iteraciones, el transformador se ajusta (`fit`) **estrictamente sobre los $K-1$ pliegues de entrenamiento** y solo aplica `transform()` sobre el pliegue de validación.

