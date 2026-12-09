---
id: pca
title: "PCA"
sidebar_label: "📄 PCA"
description: "Análisis de Componentes Principales}"
hide_title: true
---

## **PCA**

El **análisis de componentes principales** (PCA, por sus siglas en inglés) es una técnica que nos ayuda a simplificar datos complejos. Imagina que tienes una tabla con muchas columnas (características) y quieres entenderla mejor o visualizarla. PCA toma esas muchas columnas y las combina en unas pocas nuevas columnas (llamadas "componentes principales") que capturan la mayor parte de la información original. Así, puedes ver patrones o agrupar datos más fácilmente, eliminando el "ruido" y quedándote con lo más importante. Es como resumir un libro largo en unas pocas frases clave.

Imagina que tienes una nube de puntos flotando en una habitación (tres dimensiones) y quieres tomarle una fotografía plana (dos dimensiones) para entender su forma, pero sin perder los detalles importantes. Si colocas la cámara justo encima de un objeto alargado, su sombra en el suelo se verá como un pequeño punto aplastado donde casi no se distingue nada; en cambio, si iluminas desde un costado formando un ángulo adecuado, la sombra proyectada en la pared será amplia y revelará toda su estructura.

El **Análisis de Componentes Principales (PCA, *Principal Component Analysis*)** hace exactamente eso con los datos:
1. **Busca los ángulos de máxima dispersión:** Encuentra las nuevas direcciones (ejes perpendiculares entre sí) a lo largo de las cuales los datos están más estirados o varían más.

2. **Descarta lo redundante:** Ordena esas nuevas direcciones de la más informativa a la menos informativa y conserva únicamente las primeras, eliminando las dimensiones que aportan poca variación o ruido.

Es un algoritmo fundamental dentro de las técnicas de **aprendizaje no supervisado** (*unsupervised learning*) y un componente clave del preprocesamiento de datos.

El objetivo primordial de PCA es la **reducción de dimensionalidad** (Dimensionality Reduction). Esto implica tomar un conjunto de datos con un gran número de variables (*features* o atributos) y encontrar una nueva representación que resuma sus características esenciales utilizando **un número significativamente menor de atributos**. A diferencia de simplemente borrar columnas originales, PCA **combina las variables originales** en un conjunto menor de **variables sintéticas, linealmente no correlacionadas** llamadas **componentes principales**, logrando resumir la información de decenas o cientos de columnas en unas pocas.


### Definición y Formulación

Introducido originalmente por Karl Pearson (1901) y formalizado estadísticamente por Harold Hotelling (1933) —también conocido en procesamiento de señales como la **Transformada de Karhunen-Loève**—, **PCA** es un algoritmo de **aprendizaje no supervisado** para la reducción lineal de dimensionalidad y extracción de características.

Dado un conjunto de datos con $d$ variables posiblemente correlacionadas, PCA aplica una transformación ortogonal para proyectar las observaciones sobre un subespacio de dimensión $k \le d$ cuyos nuevos ejes (componentes principales) son **estadísticamente incorrelacionados** entre sí. Esta proyección cumple simultáneamente dos criterios matemáticos equivalentes:
* **Maximiza la varianza conservada** de los datos proyectados.
* **Minimiza el error cuadrático medio de reconstrucción** al intentar recuperar los datos originales desde el subespacio reducido.

#### A. Formulación mediante Matriz de Covarianza y Autovectores
Asumiendo una matriz de datos centrada $\mathbf{X}$ (con media cero por columna) de $N$ observaciones y $d$ variables, su matriz de covarianza muestral es $\hat{\Sigma} = \frac{1}{N}\mathbf{X}^T\mathbf{X}$. Para encontrar el primer eje principal $\mathbf{u}_1$ (vector unitario), se resuelve el problema de optimización restringida:

$$
\mathbf{u}_1 = \arg\max_{\mathbf{u}} \left(\mathbf{u}^T \hat{\Sigma}\, \mathbf{u}\right) \qquad \text{sujeto a} \quad \mathbf{u}^T \mathbf{u} = 1
$$

Al aplicar multiplicadores de Lagrange e igualar el gradiente a cero, se obtiene la ecuación característica de autovalores y autovectores:

$$
\hat{\Sigma}\,\mathbf{u}_j = \lambda_j\,\mathbf{u}_j
$$

#### Explicación de los componentes:
* **$\hat{\Sigma}$:** Matriz simétrica de covarianza (o de correlación si las variables fueron estandarizadas previamente) que mide cómo varían conjuntamente cada par de atributos.
* **$\mathbf{u}_j$ (*autovector* o eje principal):** Vector unitario que define la **dirección** del $j$-ésimo componente principal en el espacio original; todos los $\mathbf{u}_j$ son ortogonales entre sí ($\mathbf{u}_i^T \mathbf{u}_j = 0$ para $i \ne j$).
* **$\lambda_j$ (*autovalor*):** Escalar no negativo que representa la **magnitud de la varianza** de los datos proyectados sobre la dirección $\mathbf{u}_j$.

Ordenando los autovalores de mayor a menor ($\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d$), la **proporción de varianza explicada** por el $j$-ésimo componente principal es:

$$
\text{Varianza Explicada}_j = \frac{\lambda_j}{\sum_{i=1}^{d} \lambda_i}
$$

Finalmente, seleccionando los $k$ autovectores asociados a los $k$ mayores autovalores para formar la matriz de proyección $\mathbf{W}_k = [\mathbf{u}_1, \dots, \mathbf{u}_k] \in \mathbb{R}^{d \times k}$, los datos reducidos se obtienen mediante la transformación lineal:

$$
\mathbf{Z} = \mathbf{X}\,\mathbf{W}_k
$$

#### B. Implementación Numérica mediante SVD (Scikit-Learn)
En la práctica, librerías como `scikit-learn` no calculan explícitamente la matriz de covarianza, sino que aplican la **Descomposición en Valores Singulares (SVD)** sobre la matriz centrada $\mathbf{X}$:

$$
\mathbf{X} = \mathbf{U}\,\mathbf{\Sigma}\,\mathbf{V}^T
$$

Las columnas de $\mathbf{V}$ (filas de $\mathbf{V}^T$) contienen directamente los vectores unitarios de los componentes principales en orden decreciente de importancia, y los valores singulares $\sigma_j$ en $\mathbf{\Sigma}$ equivalen a $\sqrt{N\,\lambda_j}$.



### Pasos del algoritmo

```
 [1. Estandarización] ──► [2. Matriz Covarianza / SVD] ──► [3. Ordenar Autovalores] ──► [4. Proyección Z = X·W_k]
  (Media 0, Var 1)         (Extraer ejes ortogonales)       (Elegir k o % varianza)       (Variables incorrelacionadas)
```

1. **Estandarización obligatoria (`StandardScaler`):** PCA es **altamente sensible a la escala de las variables**. Si una variable mide ingresos en miles y otra tasas entre $0$ y $1$, la primera dominará la varianza total y sesgará los componentes principales. Estandarizar ($\mu = 0, \sigma = 1$) equivale a extraer los componentes desde la **matriz de correlación** y otorga igual peso inicial a todas las variables.

2. **Selección del número de componentes ($k$):**
   * **Varianza acumulada:** Fijar un umbral mínimo de información retenida, típicamente el **95 %** (en `scikit-learn`, basta pasar `PCA(n_components=0.95)`).
   * **Gráfico de sedimentación (*Scree Plot*):** Graficar la varianza individual o acumulada por componente y elegir el punto del **"codo"** donde la ganancia marginal deja de crecer rápidamente.
   * **Visualización:** Fijar `n_components=2` o `3` para proyectar datos multidimensionales en gráficos planos o tridimensionales.

3. **Limitaciones y variantes:**
   * **Linealidad:** PCA solo captura relaciones lineales. Para estructuras curvas complejas, se utilizan variantes no lineales como **Kernel PCA** (`KernelPCA`) o métodos de variedades como **t-SNE** e **Isomap**.
   * **Sensibilidad a *outliers* y ruido:** Dado que maximiza la varianza cuadrática, los valores atípicos extremos o variables puramente ruidosas con gran amplitud pueden distorsionar los ejes principales.
   * **Variantes de escala:** Para matrices masivas se emplea **`PCA(..., svd_solver="randomized")`** (complejidad $\mathcal{O}(m \times d^2) + \mathcal{O}(d^3)$ en lugar de $\mathcal{O}(m \times n^2) + \mathcal{O}(n^3)$) o **`IncrementalPCA`**, que procesa los datos por mini-lotes sin cargar todo el dataset en RAM.



### Casos de Uso Principales

| Caso de Uso | Descripción del Problema | Beneficio de Aplicar PCA |
| :--- | :--- | :--- |
| **Visualización de Alta Dimensionalidad** | Datasets con decenas de atributos (ej. Breast Cancer con 30 variables requeriría 420 gráficos de dispersión pareados) son imposibles de inspeccionar directamente. | Proyecta los datos a **2 o 3 componentes** para visualizar agrupamientos y separabilidad de clases en un único gráfico. |
| **Aceleración y Compresión para ML** | Entrenar modelos sobre cientos de píxeles o atributos consume mucha memoria y tiempo (maldición de la dimensionalidad). | En **MNIST** ($784$ píxeles), retener el 90 %–95 % de varianza reduce la dimensión a $154$–$236$ atributos, acelerando el entrenamiento de Regresión Logística casi **5 veces** sin perder exactitud. |
| **Eliminación de Multicolinealidad** | Variables geométricas o financieras altamente correlacionadas generan inestabilidad en modelos lineales y redundancia. | Produce componentes **mutuamente ortogonales (correlación cero)**, eliminando la redundancia lineal antes de modelar. |
| **Filtrado de Ruido (*Denoising*)** | Señales financieras, imágenes o sensores contaminados con ruido aleatorio de baja varianza. | Al proyectar a $k$ componentes principales y reconstruir con `inverse_transform()`, se conserva la señal estructural y se filtra el ruido. |
| **Extracción de Características en Imágenes (*Eigenfaces*)** | En reconocimiento facial (ej. *Labeled Faces in the Wild*, ~3,000 píxeles por rostro), los píxeles individuales carecen de sentido aislados. | Descompone cada rostro en una combinación ponderada de **~150 *eigenfaces*** (retiene >90 % de varianza), reduciendo la dimensión ~20 veces y mejorando la clasificación. |
| **Detección de Anomalías** | Identificar muestras atípicas que no siguen la estructura normal de los datos. | Al comprimir y reconstruir con `inverse_transform()`, los registros anómalos exhiben un **error de reconstrucción** significativamente mayor al normal. |



### 🖥️ Ejemplo
El siguiente código aplica el flujo estándar recomendado en `scikit-learn` (`StandardScaler` + `PCA`) sobre el dataset clínico real **Breast Cancer Wisconsin** ($569$ biopsias, $30$ variables morfológicas), generando tanto el análisis de varianza acumulada como la proyección bidimensional:

<details>
<summary>🖥️ PCA en breast cancer</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 1. Carga y estandarización obligatoria (media 0, desviación estándar 1)
cancer = load_breast_cancer()
X_scaled = StandardScaler().fit_transform(cancer.data)
y = cancer.target  # 0: Maligno, 1: Benigno

# 2. Ajuste completo de PCA para inspeccionar la varianza explicada
pca_full = PCA()
X_pca = pca_full.fit_transform(X_scaled)
var_ratio = pca_full.explained_variance_ratio_
cum_var = np.cumsum(var_ratio)

# Calcular cuántos componentes retienen al menos el 95% de la varianza
n_95 = int(np.argmax(cum_var >= 0.95) + 1)
print(f"PC1 explica: {var_ratio[0]*100:.2f}% | PC2 explica: {var_ratio[1]*100:.2f}%")
print(f"Componentes necesarios para >= 95% de varianza: {n_95} de {X_scaled.shape} ({cum_var[n_95-1]*100:.2f}%)")

# 3. Visualización gráfica (Scree/Acumulada + Proyección 2D sobre fondo blanco plano)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.2), facecolor="white")

# Panel 1: Varianza explicada individual y acumulada
comps = np.arange(1, 16)
ax1.set_facecolor("white")
ax1.bar(comps, var_ratio[:15] * 100, color="#bdbdbd", alpha=0.85, label="Varianza individual (%)")
ax1.plot(comps, cum_var[:15] * 100, color="#0072b2", marker="o", linewidth=2.2, label="Varianza acumulada (%)")
ax1.axhline(95, color="#d55e00", linestyle="--", linewidth=1.6, label="Umbral 95%")
ax1.axvline(n_95, color="#009e73", linestyle=":", linewidth=1.8)
ax1.set_title("1. Varianza Explicada (Primeros 15 Componentes)", fontweight="bold")
ax1.set_xlabel("Componente Principal")
ax1.set_ylabel("Varianza Explicada (%)")
ax1.set_ylim(0, 108)
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.spines[["top", "right"]].set_visible(False)
ax1.legend(loc="center right", frameon=True, facecolor="white")

# Panel 2: Proyección 2D (PC1 vs PC2)
ax2.set_facecolor("white")
for clase, nombre, col in zip([0, 1], ["Maligno (0)", "Benigno (1)"], ["#d55e00", "#0072b2"]):
    mask = (y == clase)
    ax2.scatter(X_pca[mask, 0], X_pca[mask, 1], color=col, alpha=0.72, s=38,
                edgecolors="white", linewidth=0.4, label=nombre)

ax2.set_title(f"2. Proyección 2D (PC1 + PC2 = {cum_var[1]*100:.1f}% de varianza)", fontweight="bold")
ax2.set_xlabel(f"PC1 ({var_ratio[0]*100:.1f}% varianza)")
ax2.set_ylabel(f"PC2 ({var_ratio[1]*100:.1f}% varianza)")
ax2.grid(True, linestyle=":", alpha=0.5)
ax2.spines[["top", "right"]].set_visible(False)
ax2.legend(loc="upper right", frameon=True, facecolor="white")

plt.tight_layout()
plt.savefig("pca_plot.png")
plt.show()
```
</details>


* **Compresión de 30 a 10 dimensiones (Panel izquierdo):** Los primeros **10 componentes principales** bastan para capturar el **95,2 %** de toda la variabilidad de las 30 mediciones morfológicas originales, descartando 20 dimensiones redundantes.
* **Separabilidad visual en 2D (Panel derecho):** Reduciendo el espacio de 30 variables a tan solo 2 componentes (`PC1 = 44,3 %` y `PC2 = 19,0 %`, sumando **63,2 %** de varianza total), las biopsias **malignas** y **benignas** ya muestran una separación clara sin que PCA haya utilizado las etiquetas de diagnóstico durante la transformación.


## **Operación**


Cuando PCA crea `PC1` y `PC2`, no inventa datos de la nada: cada componente principal es una **combinación lineal (una receta ponderada)** de las 30 variables originales. El atributo **`pca.components_`** guarda exactamente las proporciones de esa receta.

* **Si un peso tiene una magnitud grande** (ya sea muy positiva o muy negativa), esa variable original participa con mucha fuerza en la definición de ese eje.
* **Si un peso es cercano a cero**, esa variable prácticamente no aporta información a ese componente.
* **Regla clave sobre el signo:** El signo global de un componente es arbitrario (multiplicar todo un eje por `-1` representa exactamente la misma dirección en sentido opuesto). Lo que importa para interpretar son:
  1. La **magnitud absoluta** (`abs(peso)`) para saber qué variables dominan.
  2. La **comparación de signos dentro del mismo componente**: variables con el **mismo signo** varían juntas, mientras que variables con **signos opuestos** representan un contraste.


### Definición de componentes

Tras ajustar `pca.fit(X_scaled)` en `scikit-learn`, el atributo `pca.components_` almacena la transpuesta de la matriz de proyección ($\mathbf{W}_d^T$), con dimensiones `(n_components, n_features)`. Para el dataset *Breast Cancer Wisconsin* con 2 componentes y 30 atributos, su forma es `(2, 30)`: **cada fila** corresponde a un componente principal ordenado por varianza explicada y **cada columna** corresponde a una característica morfológica original.


### 🖥️ Implementación

El siguiente código empaqueta `pca.components_` en un `DataFrame` de Pandas etiquetado con `cancer.feature_names`, ordena las variables por su **magnitud absoluta** en `PC1` y `PC2`, y genera tanto el **mapa de calor completo** ($2 \times 30$) como el ranking de las 8 variables con mayor peso en cada componente:

<details>
<summary>🖥️ Variables de mayor peso</summary>

```python showLineNumbers
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 1. Carga y estandarización obligatoria
cancer = load_breast_cancer()
X_scaled = StandardScaler().fit_transform(cancer.data)
feature_names = cancer.feature_names

# 2. Ajuste de PCA (2 componentes)
pca = PCA(n_components=2, random_state=42)
pca.fit(X_scaled)

# 3. Inspección tabular de pca.components_ (forma: 2 x 30)
df_comp = pd.DataFrame(
    pca.components_,
    columns=feature_names,
    index=["PC1", "PC2"]
)

# Ordenar por peso absoluto descendente para cada componente
top_pc1 = df_comp.loc["PC1"].reindex(df_comp.loc["PC1"].abs().sort_values(ascending=False).index)[:8]
top_pc2 = df_comp.loc["PC2"].reindex(df_comp.loc["PC2"].abs().sort_values(ascending=False).index)[:8]

print("Top 8 variables en PC1:\n", top_pc1.round(4))
print("\nTop 8 variables en PC2:\n", top_pc2.round(4))

# 4. Visualización: Mapa de calor completo + Rankings PC1 y PC2 (fondo blanco plano)
fig = plt.figure(figsize=(15, 7.6), facecolor="white")
gs = fig.add_gridspec(2, 2, height_ratios=[0.95, 1.35], hspace=0.45, wspace=0.35)

ax_hm = fig.add_subplot(gs[0, :])
ax_pc1 = fig.add_subplot(gs)
ax_pc2 = fig.add_subplot(gs)

# Mapa de calor (2 x 30)
vmax = np.max(np.abs(pca.components_))
im = ax_hm.imshow(pca.components_, cmap="RdBu_r", aspect="auto", vmin=-vmax, vmax=vmax)
ax_hm.set_yticks()
ax_hm.set_yticklabels(["PC1 (44,3% var.)", "PC2 (19,0% var.)"], fontweight="bold")
ax_hm.set_xticks(range(len(feature_names)))
ax_hm.set_xticklabels(feature_names, rotation=42, ha="right", fontsize=8.5)
ax_hm.set_title("1. Mapa de calor de pca.components_ (30 variables)", fontweight="bold")
fig.colorbar(im, ax=ax_hm, fraction=0.016, pad=0.012, label="Peso")

# Top 8 PC1
s1 = top_pc1.iloc[::-1]
ax_pc1.barh(s1.index, s1.values, color="#0072b2")
ax_pc1.set_title("2. Top 8 pesos en PC1 (mismo signo)", fontweight="bold")
ax_pc1.set_xlabel("Peso en pca.components_")
ax_pc1.spines[["top", "right"]].set_visible(False)

# Top 8 PC2
s2 = top_pc2.iloc[::-1]
colores_pc2 = ["#0072b2" if v >= 0 else "#d55e00" for v in s2.values]
ax_pc2.barh(s2.index, s2.values, color=colores_pc2)
ax_pc2.axvline(0, color="#222222", linewidth=0.9)
ax_pc2.set_title("3. Top 8 pesos en PC2 (signos mixtos)", fontweight="bold")
ax_pc2.set_xlabel("Peso en pca.components_")
ax_pc2.spines[["top", "right"]].set_visible(False)

plt.tight_layout()
plt.show()
```
</details>

![](img/pca_breast_cancer_components.png)

#### Interpretación Clínica de PC1 y PC2 

| Componente | Varianza Explicada | Variables con Mayor Peso Absoluto | Patrón de Signos e Interpretación |
| :--- | :---: | :--- | :--- |
| **PC1** | **44,27 %** | `mean concave points` (`+0,261`), `mean concavity` (`+0,258`), `worst concave points` (`+0,251`), `mean compactness` (`+0,239`), `worst perimeter` (`+0,237`) | **Todos los pesos tienen el mismo signo.** Refleja la correlación positiva global entre las mediciones morfológicas: a mayor tamaño e irregularidad de los núcleos, mayor es el valor de PC1 (eje de **severidad/tamaño global**). |
| **PC2** | **18,97 %** | `mean fractal dimension` (`+0,367`), `fractal dimension error` (`+0,280`), `worst fractal dimension` (`+0,275`) frente a `mean radius` (`-0,234`), `mean area` (`-0,231`), `worst radius` (`-0,220`) | **Signos mixtos.** Contrasta la **complejidad del contorno** (dimensión fractal y errores de compacidad, con peso positivo) frente al **tamaño físico** del núcleo (radio y área, con peso negativo). |

:::info
**Nota de lectura:** Aunque existen 30 variables en la mezcla, casi todas contribuyen de algún modo en `PC1` y `PC2` —razón por la cual los ejes de PCA pierden parte de la interpretabilidad directa frente a las variables originales—; aun así, agrupar los pesos de mayor magnitud permite bautizar con claridad el significado físico de cada componente.
:::
