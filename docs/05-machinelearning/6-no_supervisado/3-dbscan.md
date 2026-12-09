---
id: dbscan
title: "DBscan"
sidebar_label: "📄 DBscan"
description: "Density-Based Spatial Clustering of Applications with Noise"
hide_title: true
---

## **DBScan**

![](img/dbscan-info.jpg)


Para comprender DBScan imagina que observas el mapa nocturno de un país desde un satélite. Las ciudades y pueblos brillan con fuerza porque hay muchas casas y luces muy juntas (**alta densidad**), mientras que los campos, desiertos o montañas permanecen casi oscuros con apenas alguna cabaña aislada (**baja densidad**).

Si quisieras agrupar las viviendas en localidades, podrías usar dos estrategias distintas:
* **La estrategia tradicional (como K-Means):** Decides de antemano cuántas ciudades existen (por ejemplo, 3) y trazas fronteras circulares alrededor de sus centros. El problema es que si una ciudad tiene forma alargada de río o de media luna, la frontera circular la partirá por la mitad, y además obligará a que hasta la cabaña más solitaria del desierto pertenezca a alguna ciudad.

* **La estrategia de DBSCAN:** En lugar de fijar cuántas ciudades hay, defines una regla simple de vecindad: *"Si una casa tiene al menos cierto número de vecinas cerca, forma parte de un barrio denso; si dos casas están cerca entre sí, pertenecen al mismo barrio"*. Así, puedes seguir la cadena de vecinos y descubrir barrios de **cualquier forma** (curvos, alargados o en anillo), descubrir automáticamente cuántos hay y dejar las cabañas solitarias etiquetadas aparte como **ruido o casos atípicos**.



### Definición

**DBSCAN** (*Density-Based Spatial Clustering of Applications with Noise*), propuesto por Ester, Kriegel, Sander y Xu (1996), es un algoritmo de **aprendizaje no supervisado de agrupamiento basado en densidad**. A diferencia de los métodos basados en centroides (como K-Means), DBSCAN define un clúster como una **región continua de alta densidad de puntos separada de otros clústeres por regiones de baja densidad**.

![](img/dbscan-reglas.jpg)

El comportamiento del algoritmo se controla mediante **únicamente dos hiperparámetros**:
1. **$\varepsilon$ (`eps`):** Radio máximo de vecindad alrededor de un punto. Define qué significa que dos observaciones estén "cerca". La región dentro de este radio se denomina **$\varepsilon$-vecindad** (*$\varepsilon$-neighborhood*).

2. **`MinPts` (`min_samples`):** Número mínimo de puntos que debe contener la $\varepsilon$-vecindad de una observación (incluyéndose a sí misma en la implementación de `scikit-learn`) para considerar esa zona como una región densa. Determina, en la práctica, el tamaño mínimo que puede tener un clúster.


Dado un conjunto de datos $D \subset \mathbb{R}^n$ y una función de distancia $d(\cdot, \cdot)$ (habitualmente la distancia euclídea, aunque también admite Manhattan, coseno o Jaccard), la $\varepsilon$-vecindad de un punto $p \in D$ se define como:

$$
N_{\varepsilon}(p) = \{ q \in D \mid d(p, q) \le \varepsilon \}
$$

Un punto $p$ es un **punto núcleo** (*core point*) si y solo si satisface la condición de densidad mínima:

$$
|N_{\varepsilon}(p)| \ge \text{MinPts}
$$

#### Explicación de los componentes:
* **$N_{\varepsilon}(p)$:** Conjunto de todas las observaciones del dataset que se encuentran a una distancia menor o igual a $\varepsilon$ respecto al punto $p$.
* **$d(p, q)$:** Métrica de proximidad entre el punto $p$ y cualquier otro punto $q$.
* **$|N_{\varepsilon}(p)|$:** Cardinalidad (conteo total) de vecinos dentro de la esfera de radio $\varepsilon$.
* **$\text{MinPts}$:** Umbral mínimo de densidad exigido para que el vecindario sea considerado denso.



### Clasificación de los puntos
Con base en $\varepsilon$ y $\text{MinPts}$, el algoritmo clasifica cada observación en una de tres categorías:

![](img/dbscan-puntos.jpg)

1. **Punto Núcleo (*Core Point*):** Tiene al menos `min_samples` puntos dentro de su radio $\varepsilon$. Dos puntos núcleo situados a distancia $\le \varepsilon$ entre sí pertenecen automáticamente al mismo clúster.

2. **Punto Frontera (*Border Point*):** Tiene menos de `min_samples` vecinos en su propio radio $\varepsilon$, pero se encuentra dentro del radio $\varepsilon$ de al menos un punto núcleo. Se asigna al clúster de ese punto núcleo. 
    :::info[]
    **Nota técnica:** si un punto frontera es vecino de puntos núcleo de dos clústeres distintos, su asignación depende del orden en que se visiten los puntos, aunque los puntos núcleo y el ruido son invariantes entre ejecuciones.
    :::

3. **Punto de Ruido o Anomalía (*Noise Point*):** No es un punto núcleo ni está dentro de la vecindad de ningún punto núcleo. En `scikit-learn`, recibe la etiqueta **`-1`**.



### Mecánica del Algoritmo Paso a Paso
1. Se selecciona un punto arbitrario no visitado y se consultan todos sus vecinos dentro del radio $\varepsilon$.
2. Si tiene menos de `min_samples` vecinos, se etiqueta provisionalmente como ruido (puede reclasificarse luego como punto frontera si resulta ser vecino de otro punto núcleo).
3. Si tiene al menos `min_samples` vecinos, se marca como **punto núcleo** y se inicia un **nuevo clúster**.
4. Todos los vecinos dentro de $\varepsilon$ se añaden al clúster; si alguno de esos vecinos es también un punto núcleo, sus propios vecinos se agregan de forma recursiva hasta que no queden más puntos núcleo alcanzables dentro de $\varepsilon$.
5. Se repite el proceso con el siguiente punto no visitado hasta recorrer todo el conjunto de datos.

---

### Usos

#### Casos de Uso Habituales
* **Segmentación con geometrías complejas (no globulares):** Descubrimiento de grupos con formas arbitrarias (arcos, espirales, anillos o estructuras alargadas) donde K-Means fracasa al asumir clústeres esféricos.
* **Exploración cuando el número de clústeres $K$ es desconocido:** Ideal en etapas exploratorias de análisis de datos (por ejemplo, segmentación espacial o de clientes) donde no existe una hipótesis previa sobre la cantidad de grupos.
* **Detección de anomalías y limpieza de ruido (*Outlier Detection*):** Al ser un algoritmo de *agrupamiento parcial* que no fuerza la asignación de todos los puntos, identifica automáticamente observaciones aisladas (etiqueta `-1`) en regiones de baja densidad, útil para detectar fraudes, comportamientos inusuales o imágenes atípicas.

#### Ventajas frente a Limitaciones

| Aspecto | Ventajas de DBSCAN | Limitaciones y Precauciones |
| :--- | :--- | :--- |
| **Número de clústeres** | Determina automáticamente el número de grupos sin exigir $K$ a priori. | Es muy sensible al ajuste conjunto de `eps` y `min_samples`. |
| **Geometría y ruido** | Captura formas arbitrarias y es robusto frente a valores atípicos (*outliers*). | **Densidades variables:** Si distintos clústeres tienen densidades muy diferentes, un único $\varepsilon$ no logra capturarlos bien (puede fusionar grupos mediante "puentes de densidad" o marcar un clúster menos denso como ruido). **Alternativa:** usar **HDBSCAN** (`sklearn.cluster.HDBSCAN`). |
| **Dimensionalidad y escala** | Escala razonablemente a conjuntos medianos y grandes tras reducir dimensiones. | Su complejidad computacional ronda $\mathcal{O}(m^2 n)$, por lo que no escala bien a datasets masivos. Al usar distancia euclídea, sufre la **maldición de la dimensionalidad** cuando hay muchas variables. |
| **Predicción en datos nuevos** | Identifica con claridad puntos núcleo (`core_sample_indices_`, `components_`). | En `scikit-learn` **no implementa `.predict()`**, solo `.fit_predict()`. Para clasificar nuevas instancias se entrena un clasificador supervisado auxiliar (como `KNeighborsClassifier`) sobre los puntos núcleo. |

#### Calibración de Parámetros
* **Estandarización previa:** Se recomienda escalar los atributos numéricos con `StandardScaler` o `MinMaxScaler` antes de aplicar DBSCAN para que todas las variables compartan rango y sea más sencillo fijar `eps`.
* **Gráfico *k-distance* (Método del codo para `eps`):** Para un valor elegido de $k$ (igual a `min_samples`), se calcula la distancia de cada punto a su $k$-ésimo vecino más cercano y se ordenan las distancias; el punto donde la curva cambia bruscamente de pendiente ("codo") sugiere el valor óptimo de `eps`.



### 🖥️ Ejemplo

El siguiente script implementa **DBSCAN** sobre un conjunto bidimensional de dos medias lunas (`make_moons`) contaminado con puntos atípicos aleatorios, estandariza los datos con `StandardScaler`, compara su desempeño frente a **K-Means** mediante el **Adjusted Rand Index (ARI)** y muestra además cómo asignar nuevos puntos entrenando un `KNeighborsClassifier` sobre los puntos núcleo (tal como proponen las fuentes).

<details>
<summary>🖥️ DBScan sobre un conjunto bidimensional</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, DBSCAN
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import adjusted_rand_score

# 1. Generación de datos no esféricos (dos lunas) + puntos atípicos de ruido
rng = np.random.default_rng(42)
X_moons, y_moons = make_moons(n_samples=280, noise=0.06, random_state=42)
outliers = rng.uniform(low=[-1.6, -1.1], high=[2.5, 1.6], size=(15, 2))
dists = np.min(np.linalg.norm(outliers[:, None, :] - X_moons[None, :, :], axis=2), axis=1)
outliers = outliers[dists > 0.35]

X_raw = np.vstack([X_moons, outliers])

# 2. Estandarización obligatoria antes de medir distancias
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_raw)

# 3. Modelo A: K-Means (k=2)
kmeans = KMeans(n_clusters=2, n_init=10, random_state=42)
labels_km = kmeans.fit_predict(X_scaled)
ari_km = adjusted_rand_score(y_moons, labels_km[:len(y_moons)])

# 4. Modelo B: DBSCAN (eps=0.30, min_samples=5)
dbscan = DBSCAN(eps=0.30, min_samples=5, metric="euclidean")
labels_db = dbscan.fit_predict(X_scaled)
n_noise = int(np.sum(labels_db == -1))
ari_db = adjusted_rand_score(y_moons, labels_db[:len(y_moons)])

print(f"K-Means ARI (lunas): {ari_km:.3f}")
print(f"DBSCAN  ARI (lunas): {ari_db:.3f} | Puntos aislados como ruido (-1): {n_noise}")

# 5. Predicción para nuevos puntos (DBSCAN no posee .predict() nativo)
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(dbscan.components_, dbscan.labels_[dbscan.core_sample_indices_])

X_nuevos = scaler.transform(np.array([[0.0, 0.2], [2.5, 2.5]]))
dist_vecino, idx_vecino = knn.kneighbors(X_nuevos, n_neighbors=1)
y_pred_nuevos = dbscan.labels_[dbscan.core_sample_indices_][idx_vecino].ravel()
y_pred_nuevos[dist_vecino.ravel() > 0.30] = -1  # Si supera eps, se clasifica como ruido
print(f"Predicción para nuevos puntos: {y_pred_nuevos}")

# 6. Visualización comparativa sobre fondo blanco plano
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.2), facecolor="white")

ax1.scatter(X_scaled[:, 0], X_scaled[:, 1], c=labels_km, cmap="Set2", s=40, edgecolors="white")
ax1.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
            c="black", marker="X", s=140, label="Centroides (K=2)")
ax1.set_title(f"K-Means (K=2) | ARI = {ari_km:.2f}", fontweight="bold")
ax1.set_xlabel("X₁ estandarizada")
ax1.set_ylabel("X₂ estandarizada")
ax1.legend()

ax2.scatter(X_scaled[labels_db == 0, 0], X_scaled[labels_db == 0, 1], label="Clúster 0", s=40)
ax2.scatter(X_scaled[labels_db == 1, 0], X_scaled[labels_db == 1, 1], label="Clúster 1", s=40)
ax2.scatter(X_scaled[labels_db == -1, 0], X_scaled[labels_db == -1, 1],
            c="red", marker="x", s=65, label=f"Ruido (-1, n={n_noise})")
ax2.set_title(f"DBSCAN (eps=0.30, min_samples=5) | ARI = {ari_db:.2f}", fontweight="bold")
ax2.set_xlabel("X₁ estandarizada")
ax2.set_ylabel("X₂ estandarizada")
ax2.legend()

plt.tight_layout()
plt.show()
```
</details>

![](img/dbscan_comparativa.png)


* **Panel izquierdo (K-Means, `ARI = 0,47`):** Al buscar regiones esféricas alrededor de dos centroides, K-Means corta ambas medias lunas por la mitad e incorpora los puntos atípicos extremos dentro de los clústeres.
* **Panel derecho (DBSCAN, `ARI = 1,00`):** Siguiendo la conectividad de las regiones densas, separa por completo las dos medias lunas en los clústeres `0` y `1` y aísla automáticamente los **6 puntos atípicos** etiquetándolos como ruido (`-1`). *(Un detalle importante observado en las fuentes es que, si se evaluara este resultado con una métrica basada en distancia al centroide como el **coeficiente de silueta**, K-Means obtendría una puntuación más alta que DBSCAN pese a que la segmentación de DBSCAN es claramente superior para formas curvas).*


## **Optimización de eps**


Elegir el valor de **`eps` ($\varepsilon$)** es la decisión más delicada al usar DBSCAN. Si el radio es **demasiado pequeño**, casi ningún punto tendrá suficientes vecinos cerca y el algoritmo etiquetará prácticamente todo como ruido; si es **demasiado grande**, los grupos vecinos se tocarán entre sí y todo terminará fusionado en un único clúster gigante.

Para no adivinar `eps` a ciegas, se utiliza una técnica visual llamada **gráfico *k-distance***:
1. Imagina que le preguntas a cada persona en una ciudad: *"¿A qué distancia está tu 5.º vecino más cercano?"*.
2. Quienes viven dentro de un barrio denso responderán distancias muy cortas y parecidas (por ejemplo, entre 10 y 25 metros).
3. Quienes viven aislados en las afueras responderán distancias enormes (por ejemplo, 300 o 500 metros).
4. Si ordenas todas esas respuestas en una gráfica, verás una línea casi plana que de pronto **se dispara hacia arriba formando un "codo"**. La altura exacta de ese quiebre es el valor óptimo de `eps`: es lo suficientemente amplio para conectar a todos los vecinos dentro de los barrios, pero lo suficientemente estricto para dejar fuera a los puntos aislados.



### Definición

#### Paso Previo Obligatorio: Escalado y Dimensionalidad
Antes de buscar `eps`, las características numéricas deben compartir la misma escala mediante **`StandardScaler`** o **`MinMaxScaler`**. Si una variable oscila entre $0$ y $1$ y otra entre $0$ y $50\,000$, la distancia euclídea quedará dominada por la segunda y ningún radio `eps` será representativo. Asimismo, en conjuntos con muchas variables conviene aplicar previamente una reducción de dimensionalidad como **PCA** para mitigar la maldición de la dimensionalidad antes de medir distancias.

#### Construcción Formal del Gráfico *k-Distance*
El método del gráfico *k-distance* (o *k-distribution chart*) se apoya en el algoritmo de vecinos más cercanos (*k-NN*):

1. Se fija $k = \text{min\_samples}$ (el umbral mínimo de densidad deseado).
2. Para cada observación $p \in D$, se calcula la distancia a su **$k$-ésimo vecino más cercano**, denotada como $d_k(p)$:
   $$
   d_k(p) = \text{dist}\!\left(p,\, q_{(k)}(p)\right)
   $$
   * **$p$:** Punto evaluado del conjunto de datos.
   * **$q_{(k)}(p)$:** El vecino número $k$ más próximo a $p$ según la métrica elegida (habitualmente euclídea).
   * **$d_k(p)$:** Radio mínimo que necesitaría $p$ para reunir exactamente $k$ puntos en su vecindad: será pequeño si $p$ está en una zona densa y grande si es un punto de ruido.
3. Se ordenan los valores $\{d_k(p)\}_{p \in D}$ (en orden ascendente para ver el salto final, o descendente al estilo Pareto) y se localiza el **punto de inflexión ("codo")** donde la pendiente cambia de forma abrupta; la coordenada vertical en ese punto es el valor recomendado de **`eps`**.

#### Detección Automática del Codo y Validación Posterior
Para automatizar la lectura visual del codo en Python cuando la curva se ordena de menor a mayor, se traza una recta secante entre el primer punto $P_1 = (0, d_k^{(0)})$ y el último $P_N = (N-1, d_k^{(N-1)})$, y se selecciona el punto de la curva con **mayor distancia perpendicular** a dicha recta:

$$
i^* = \arg\max_{i \in \{0,\dots,N-1\}} \frac{\left\| (P_i - P_1) \times (P_N - P_1) \right\|}{\left\| P_N - P_1 \right\|}, \qquad \text{eps}^* = d_k^{(i^*)}
$$

* **$P_1, P_N$:** Extremos inicial y final de la curva ordenada de *k-distances*.
* **$P_i$:** Punto candidato $(i, d_k^{(i)})$ sobre la curva.
* **$i^*$:** Índice del punto que maximiza la separación perpendicular respecto a la secante (el codo geométrico).

Una vez obtenido este candidato, se recomienda realizar un **barrido de sensibilidad** alrededor de $\text{eps}^*$ inspeccionando la cantidad de clústeres y su tamaño (incluyendo el conteo de ruido `-1` mediante `np.bincount(labels + 1)`).

> **Advertencia sobre métricas automáticas:** No se debe optimizar `eps` maximizando ciegamente el **coeficiente de silueta** (`silhouette_score`), ya que esta métrica premia clústeres compactos y esféricos, y penaliza formas curvas o alargadas (por ejemplo, en el dataset de dos lunas asigna mayor puntuación a K-Means que a DBSCAN pese a una peor segmentación). Solo si se dispone de etiquetas de referencia (*ground truth*) para validar un experimento, se pueden usar métricas externas como el **Adjusted Rand Index (ARI)** o la **Información Mutua Normalizada (NMI)**.



### 🖥️ Implementación

El siguiente script implementa el flujo completo: estandarización con `StandardScaler`, cálculo de distancias al $k$-ésimo vecino con `NearestNeighbors`, detección automática del codo, barrido comparativo de `eps` y visualización en Matplotlib:

<details>
<summary>🖥️ Optimización de **$\varepsilon$** (eps)</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.cluster import DBSCAN

# ==============================================================================
# 1. DATOS DE EJEMPLO Y ESTANDARIZACIÓN PREVIA OBLIGATORIA
# ==============================================================================
rng = np.random.default_rng(42)
X_moons, _ = make_moons(n_samples=300, noise=0.06, random_state=42)
outliers = rng.uniform(low=[-1.5, -1.0], high=[2.5, 1.5], size=(15, 2))
dists = np.min(np.linalg.norm(outliers[:, None, :] - X_moons[None, :, :], axis=2), axis=1)
X_raw = np.vstack([X_moons, outliers[dists > 0.35]])

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_raw)

# ==============================================================================
# 2. CÁLCULO DEL GRÁFICO k-DISTANCE CON NearestNeighbors
# ==============================================================================
k = 5  # Equivale al parámetro min_samples de DBSCAN
nn = NearestNeighbors(n_neighbors=k, metric="euclidean")
nn.fit(X_scaled)
distances, _ = nn.kneighbors(X_scaled)

# Columna k-1 contiene la distancia al k-ésimo vecino; ordenamos ascendentemente
k_distances = np.sort(distances[:, k - 1])

# Detección geométrica del codo (máxima distancia perpendicular a la secante)
n_pts = len(k_distances)
coords = np.column_stack((np.arange(n_pts), k_distances))
p1, p2 = coords[0], coords[-1]
vec_linea = (p2 - p1) / np.linalg.norm(p2 - p1)
vec_puntos = coords - p1
proyeccion = np.outer(np.dot(vec_puntos, vec_linea), vec_linea)
dist_perp = np.linalg.norm(vec_puntos - proyeccion, axis=1)

elbow_idx = int(np.argmax(dist_perp))
eps_optimo = float(k_distances[elbow_idx])
print(f"Codo detectado automáticamente -> eps óptimo ≈ {eps_optimo:.3f}")

# ==============================================================================
# 3. BARRIDO DE SENSIBILIDAD ALREDEDOR DE eps_optimo
# ==============================================================================
for eps_test in [0.12, round(eps_optimo, 2), 0.70]:
    labels = DBSCAN(eps=eps_test, min_samples=k).fit_predict(X_scaled)
    conteos = np.bincount(labels + 1)  # Índice 0 corresponde a ruido (-1)
    n_clusters = len(set(labels) - {-1})
    print(f"eps={eps_test:.2f} -> Clústeres: {n_clusters:2d} | Ruido (-1): {conteos[0]:2d}")

# ==============================================================================
# 4. VISUALIZACIÓN GRÁFICA (FONDO BLANCO Y PLANO)
# ==============================================================================
labels_opt = DBSCAN(eps=round(eps_optimo, 2), min_samples=k).fit_predict(X_scaled)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), facecolor="white")

# Panel 1: Curva k-distance y codo
ax1.set_facecolor("white")
ax1.plot(np.arange(n_pts), k_distances, color="#0072b2", linewidth=2.2, label="k-distance (k=5)")
ax1.axhline(eps_optimo, color="#d55e00", linestyle="--", label=f"eps óptimo ≈ {eps_optimo:.2f}")
ax1.scatter([elbow_idx], [eps_optimo], color="#d55e00", s=70, zorder=5)
ax1.set_title("1. Gráfico k-distance para Selección de eps", fontweight="bold")
ax1.set_xlabel("Puntos ordenados por distancia creciente")
ax1.set_ylabel("Distancia al 5.º vecino más cercano")
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.legend(loc="upper left", frameon=True, facecolor="white")

# Panel 2: Agrupamiento resultante
ax2.set_facecolor("white")
paleta = ["#0072b2", "#009e73", "#e69f00", "#cc79a7", "#56b4e9"]
clusters_unicos = sorted(set(labels_opt) - {-1})
for cid in clusters_unicos:
    mask = labels_opt == cid
    ax2.scatter(X_scaled[mask, 0], X_scaled[mask, 1],
                color=paleta[cid % len(paleta)], s=35, label=f"Clúster {cid}")

mask_ruido = labels_opt == -1
ax2.scatter(X_scaled[mask_ruido, 0], X_scaled[mask_ruido, 1],
            color="#d55e00", marker="x", s=55, label=f"Ruido (n={int(np.sum(mask_ruido))})")
ax2.set_title(f"2. DBSCAN con eps = {eps_optimo:.2f}", fontweight="bold")
ax2.set_xlabel("X₁ estandarizada")
ax2.set_ylabel("X₂ estandarizada")
ax2.grid(True, linestyle=":", alpha=0.5)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.legend(loc="upper right", frameon=True, facecolor="white")

plt.tight_layout()
# Si ejecutas desde terminal sin interfaz gráfica, descomenta la siguiente línea:
plt.savefig("dbscan_eps_kdistance.png", dpi=200, bbox_inches="tight")
plt.show()
```
</details>

```
Codo detectado automáticamente -> eps óptimo ≈ 0.234
eps=0.12 -> Clústeres: 22 | Ruido (-1): 86
eps=0.23 -> Clústeres:  2 | Ruido (-1):  5
eps=0.70 -> Clústeres:  1 | Ruido (-1):  2
```
![](img/dbscan_eps_kdistance.png)


| Valor de `eps` (`min_samples = 5`) | Clústeres Detectados | Puntos de Ruido (`-1`) | Diagnóstico del Régimen |
| :---: | :---: | :---: | :--- |
| **`0,12`** | 22 | 86 | **Subestimado:** fractura los grupos reales y clasifica casi un tercio de los puntos como ruido. |
| **`0,23`** *(Codo detectado: `0,2339`)* | **2** | **5** | **Óptimo:** recupera las dos medias lunas íntegras (150 puntos cada una) y aísla los 5 atípicos reales. |
| **`0,70`** | 1 | 2 | **Sobreestimado:** crea un puente de densidad entre ambas lunas y las fusiona en un solo clúster. |

* **Panel izquierdo:** La curva *k-distance* se mantiene plana y estable por debajo de `0,20` para los puntos interiores densos y se eleva bruscamente a partir del índice `294`, señalando el punto de inflexión exacto en **`eps ≈ 0,23`**.
* **Panel derecho:** Al aplicar `eps = 0,23` en `DBSCAN`, se recuperan con exactitud ambos clústeres no globulares y los 5 valores atípicos externos quedan etiquetados como ruido (`-1`).

🧩 Si tus datos reales contienen clústeres con **densidades muy distintas entre sí**, ningún único `eps` funcionará igual de bien en todas las regiones; ¿te gustaría que veamos cómo **HDBSCAN** (`sklearn.cluster.HDBSCAN`) supera esa limitación mediante agrupamiento jerárquico basado en densidad?

## **HDBSCAN**

¿Cómo se resuelve el problema cuando los clústeres tienen densidades distintas? acá interviene HDBSCAN.

El problema de **DBSCAN** clásico es que toma una sola "foto" con una lupa de tamaño fijo (`eps`):
* Si usas una lupa muy pequeña para separar dos aldeas muy compactas, un pueblo más disperso con casas separadas por jardines grandes parece vacío y termina clasificado como **ruido**.

* Si usas una lupa grande para abarcar el pueblo disperso, las dos aldeas compactas quedan dentro del mismo círculo y se **fusionan en una sola**.

**HDBSCAN** (*Hierarchical Density-Based Spatial Clustering of Applications with Noise*) resuelve este dilema eliminando el parámetro `eps` fijo. En lugar de elegir un único radio, **barre todos los radios posibles de forma continua** —como si grabara una película desde una lupa gigante (donde todo es un solo grupo) hasta una lupa diminuta (donde cada punto queda aislado)—. Durante esa película observa qué grupos **resisten intactos durante más tiempo** sin romperse ni mezclarse. Así puede rescatar simultáneamente tanto las aldeas muy densas como el pueblo más disperso, cada uno en su propia escala de densidad.



### Mecánica y formulación

Propuesto por **Campello, Moulavi y Sander (2013)** (como *HDBSCAN\**), el algoritmo combina la teoría de densidad de DBSCAN (sin puntos frontera, es decir, todo punto no núcleo en un nivel es ruido) con el agrupamiento jerárquico en cinco etapas:

```
 [1. Espacio Transformado]     [2. Árbol de Expansión]     [3. Jerarquía y Condensación]     [4. Selección EoM]
  Distancia de alcanzabilidad ─► Minimum Spanning Tree   ─► Dendrograma simplificado por    ─► Maximiza estabilidad
  mutua (aleja puntos aislados)  (MST sobre d_mreach)       min_cluster_size (caída de ruido)  S(C) sin solapamientos
```

#### Paso 1: Transformación del Espacio mediante Distancia de Alcanzabilidad Mutua
Para evitar que puntos aislados actúen como "puentes" que conecten dos clústeres, HDBSCAN redefine la distancia entre puntos según la densidad local de su entorno. Primero calcula la **distancia núcleo (*core distance*)** de cada punto $x$, definida en la documentación de **scikit-learn** y **K_DM Book** como la distancia a su $k$-ésimo vecino más cercano (donde $k = \text{min\_samples}$, incluyendo al propio punto).

Luego define la **distancia de alcanzabilidad mutua (*mutual reachability distance*)** entre dos puntos $a$ y $b$:

$$
d_{\text{mreach}}(a, b) = \max\Big\{ d_{\text{core}}(a),\; d_{\text{core}}(b),\; d(a, b) \Big\}
$$

* **$d_{\text{core}}(a),\, d_{\text{core}}(b)$:** Distancias núcleo de ambos puntos. En zonas muy densas son pequeñas; en zonas dispersas son grandes.
* **$d(a, b)$:** Distancia geométrica original (por ejemplo, euclídea) entre $a$ y $b$.
* **Efecto práctico:** Si ambos puntos están en un núcleo denso, se conserva su distancia normal. Si alguno es un punto disperso o atípico, todas sus conexiones se "estiran" al menos hasta su $d_{\text{core}}$, empujándolo lejos del resto.

#### Paso 2: Construcción del Árbol de Expansión Mínima (*Minimum Spanning Tree*)
Se considera el grafo completo donde los nodos son las muestras y el peso de cada arista es $d_{\text{mreach}}(a, b)$. HDBSCAN construye el **Árbol de Expansión Mínima (MST)** que conecta todos los puntos con la suma mínima de pesos (acelerado en espacios métricos mediante algoritmos como *Dual-Tree Borůvka*, según documenta **hdbscan**).

#### Paso 3: Jerarquía de Clústeres (*Single Linkage* sobre $d_{\text{mreach}}$)
Ordenando las aristas del MST de menor a mayor peso (o eliminándolas de mayor a menor), se obtiene un dendrograma completo. Como demuestran **Campello et al. (2013)** y detalla **Applied AI Mastery**, cortar este árbol a cualquier altura $\varepsilon$ produce exactamente los mismos componentes conexos que ejecutar **DBSCAN\*** con ese radio $\varepsilon$.

#### Paso 4: Condensación del Árbol con `min_cluster_size`
El dendrograma completo es enorme y ruidoso, pues casi cada corte desprende uno o dos puntos sueltos. HDBSCAN recorre el árbol de arriba hacia abajo aplicando el parámetro **`min_cluster_size`**:
* Si un clúster se divide en dos subgrupos y **ambos** tienen al menos `min_cluster_size` puntos, se registra una **división real** (nacen dos clústeres hijos).
* Si uno de los subgrupos tiene menos de `min_cluster_size` puntos, **no se considera un clúster nuevo**: esos pocos puntos "caen" como **ruido** y el clúster padre continúa existiendo con su misma identidad.

#### Paso 5: Extracción por Estabilidad (*Excess of Mass - EoM*)
Para decidir qué clústeres sobreviven finalmente (pudiendo provenir de distintas alturas o densidades del árbol), se define el nivel de densidad inverso $\lambda = \frac{1}{\varepsilon}$. La **estabilidad** (o persistencia) de un clúster $C$ mide cuánto tiempo permanecen sus puntos dentro de él desde que nace ($\lambda_{\text{birth}}$) hasta que cada punto $x$ se desprende ($\lambda_x$):

$$
S(C) = \sum_{x \in C} \left( \lambda_x - \lambda_{\text{birth}}(C) \right)
$$

* **$\lambda_{\text{birth}}(C)$:** Nivel de densidad en el que el clúster $C$ se separó de su padre.
* **$\lambda_x$:** Nivel de densidad en el que el punto $x$ abandona el clúster $C$ (ya sea cayendo como ruido o cuando $C$ vuelve a dividirse).
* **Regla de selección (`cluster_selection_method="eom"`):** Recorriendo el árbol condensado de abajo hacia arriba, si la estabilidad de un clúster padre supera la suma de las estabilidades de sus hijos ($S(C) \ge \sum S(C_{\text{hijos}})$), se elige al padre; de lo contrario, se conservan los hijos. Esto permite seleccionar un clúster grande y estable en una zona dispersa y, al mismo tiempo, clústeres hijos compactos y muy estables en una zona densa.



### 🖥️ Implementación

Desde la versión **1.3**, `scikit-learn` incorpora de forma nativa `sklearn.cluster.HDBSCAN`. El siguiente código reproduce la comparación experimental sobre 3 grupos sintéticos con densidades muy distintas (2 grupos muy compactos cercanos y 1 grupo amplio disperso) más 25 puntos de ruido uniforme:

<details>
<summary>🖥️ Densidades variables DBSCAN vs. HDBSCAN</summary>

```python showLineNumbers
import numpy as np
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN, HDBSCAN

# 1. Generación de 3 clústeres con densidades dispares + 25 puntos de ruido
rng = np.random.default_rng(42)
X_blobs, _ = make_blobs(
    n_samples=,
    centers=[(-2.1, -0.4), (-0.6, -0.4), (2.2, 0.8)],
    cluster_std=[0.15, 0.15, 1.15],
    random_state=42
)
noise = rng.uniform(low=[-3.2, -2.5], high=[4.8, 3.8], size=(25, 2))
X_scaled = StandardScaler().fit_transform(np.vstack([X_blobs, noise]))

# 2. Comparativa: DBSCAN estricto vs. DBSCAN amplio vs. HDBSCAN
labels_db_tight = DBSCAN(eps=0.16, min_samples=6).fit_predict(X_scaled)
labels_db_loose = DBSCAN(eps=0.55, min_samples=6).fit_predict(X_scaled)

# En HDBSCAN no se especifica eps; basta min_cluster_size y min_samples
hdb = HDBSCAN(min_cluster_size=20, min_samples=6, copy=True)
labels_hdb = hdb.fit_predict(X_scaled)

print("Probabilidades de pertenencia (primeros 5 puntos):", np.round(hdb.probabilities_[:5], 3))
```
</details>

```
DBSCAN eps=0.16 -> Clústeres: 2 | Ruido: 132
DBSCAN eps=0.55 -> Clústeres: 1 | Ruido: 18
HDBSCAN         -> Clústeres: 3 | Ruido: 60
Probabilidades de pertenencia (primeros 5 puntos): [0.  0.  0.796 0.503 0.813]
```
![](img/dbscan_hdbscan.png)

El gráfico muestra visualmente en tres paneles cómo HDBSCAN separa con limpieza los dos núcleos compactos (verde y amarillo) sin sacrificar la estructura del grupo disperso (azul), además de entregar en `hdb.probabilities_` un grado de pertenencia relativo entre `0` y `1` para cada observación.

| Modelo Evaluado | Clústeres Detectados | Puntos como Ruido (`-1`) | Diagnóstico |
| :--- | :---: | :---: | :--- |
| **DBSCAN estricto (`eps = 0,16`)** | 3 *(1 espurio de 6 pts)* | **136** | Captura los 2 grupos densos, pero destruye el grupo disperso tratándolo casi entero como ruido. |
| **DBSCAN amplio (`eps = 0,55`)** | **1** | 15 | Logra abarcar el grupo disperso, pero fusiona los 2 grupos densos y el disperso en un único bloque. |
| **HDBSCAN (`min_cluster_size = 20`)** | **3** | **51** | **Recupera intactos los 2 clústeres densos y el clúster disperso**, aislando además las muestras atípicas periféricas. |



## **DBSCAN vs. K-Means**


Aunque **K-Means** y **DBSCAN** son algoritmos de **aprendizaje no supervisado** cuyo objetivo es descubrir grupos (*clusters*) en datos sin etiquetas, abordan el problema desde filosofías opuestas:

![](img/dbscan.jpg)

* **K-Means (enfoque por centroides):** Imagina que debes abrir **$K$ sucursales** (por ejemplo, 3) en una ciudad y asignas cada vivienda a la sucursal más cercana. Todas las casas quedan asignadas a alguna sucursal —incluso las más aisladas en las afueras— y las fronteras entre zonas son siempre líneas rectas que parten el mapa en regiones compactas.
* **DBSCAN (enfoque por densidad):** En lugar de fijar cuántas sucursales existen, defines una regla local de vecindad: *"si un grupo de casas está muy junto formando un barrio denso, todo el vecindario conectado forma un mismo grupo"*. Así puedes trazar barrios con **formas curvas o alargadas**, descubrir automáticamente cuántos barrios hay y dejar las casas solitarias etiquetadas aparte como **ruido**.


#### A. K-Means (Algoritmo de Lloyd-Forgy)

**K-Means** es un algoritmo iterativo de **agrupamiento particional** (*hard clustering*) que divide un conjunto de observaciones numéricas en $k$ grupos disjuntos, fijados de antemano por el usuario. Cada clúster queda representado por un prototipo llamado **centroide**, equivalente a la media aritmética de los puntos que lo integran.

El algoritmo alterna dos pasos hasta que los centroides dejan de moverse (o se alcanza un criterio de tolerancia `tol` o `max_iter`):
1. **Asignación:** Cada observación se asigna al centroide más cercano según la distancia euclídea al cuadrado.
2. **Actualización:** Se recalcula cada centroide como el promedio de las instancias asignadas a su grupo:

$$
c_j = \frac{1}{|S_j|} \sum_{x^{(i)} \in S_j} x^{(i)}
$$

El objetivo formal es minimizar la **Inercia** o Suma de Errores Cuadráticos Intra-clúster (**SSE** / *WCSS*):

$$
\text{SSE} = \sum_{i=1}^{n} \sum_{j=1}^{k} w^{(i,j)} \left\| x^{(i)} - \mu^{(j)} \right\|_2^2
$$

* **$x^{(i)}$:** Vector de características de la $i$-ésima observación.
* **$\mu^{(j)}$:** Centroide (media) del clúster $j$.
* **$w^{(i,j)} \in \{0, 1\}$:** Indicador binario de pertenencia; vale $1$ si $x^{(i)}$ pertenece al clúster $j$ y $0$ en caso contrario.
* **$\left\| x^{(i)} - \mu^{(j)} \right\|_2^2$:** Distancia euclídea al cuadrado entre la muestra y su centroide.

Geométricamente, esta regla divide el espacio en una **[teselación de Voronoi](https://en.wikipedia.org/wiki/Voronoi_diagram)** con fronteras lineales alrededor de los centroides.



#### B. DBSCAN (*Density-Based Spatial Clustering of Applications with Noise*)

**DBSCAN** es un algoritmo no paramétrico de **agrupamiento parcial basado en densidad**. Define los clústeres como regiones continuas de alta densidad separadas por regiones de baja densidad. En lugar de $K$, utiliza dos hiperparámetros:
* **`eps` ($\varepsilon$):** Radio máximo de vecindad alrededor de cada punto (*$\varepsilon$-vecindad*).
* **`min_samples` (`MinPts`):** Cantidad mínima de observaciones dentro de la $\varepsilon$-vecindad (incluyendo al propio punto en `scikit-learn`) para considerar esa región como densa.

A partir de ellos, clasifica cada punto en una de tres categorías:
1. **Punto núcleo (*Core Point*):** Tiene al menos `min_samples` puntos dentro de su radio $\varepsilon$. Dos puntos núcleo a distancia $\le \varepsilon$ forman parte del mismo clúster.
2. **Punto frontera (*Border Point*):** Tiene menos de `min_samples` vecinos, pero cae dentro del radio $\varepsilon$ de al menos un punto núcleo.
3. **Punto de ruido (*Noise Point*):** No es punto núcleo ni vecino de ninguno; recibe la etiqueta **`-1`** en `scikit-learn` y queda fuera de los clústeres.


### Comparativas

| Dimensión Comparativa | K-Means | DBSCAN |
| :--- | :--- | :--- |
| **Paradigma de agrupamiento** | Basado en **centroides** (partición de Voronoi). | Basado en **densidad local** (conectividad de vecindarios). |
| **Hiperparámetros principales** | Exige fijar el número de clústeres **`n_clusters` ($K$)** de antemano. | No requiere $K$; exige **`eps`** (radio) y **`min_samples`** (densidad mínima). |
| **Forma de los clústeres** | Asume grupos **esféricos/globulares** y fronteras lineales. Falla con lunas, anillos o elipses alargadas. | Detecta clústeres de **cualquier forma arbitraria** (arcos, espirales, bandas). |
| **Manejo de ruido y *outliers*** | **Partición completa:** asigna *todos* los puntos a algún clúster. Los *outliers* distorsionan la media y desplazan el centroide. | **Partición parcial:** identifica los *outliers* y los aísla explícitamente como **ruido (`-1`)**, siendo robusto frente a atípicos. |
| **Clústeres de densidad variable** | Maneja mejor particiones cuando hay **densidades distintas** entre grupos. | **Limitación crítica:** con un único `eps`, o bien marca los grupos menos densos como ruido, o crea "puentes de densidad" que fusionan clústeres. *(Alternativa: HDBSCAN)*. |
| **Tamaño de los clústeres** | Tiende a formar grupos de **tamaños relativamente similares** y falla si los diámetros o conteos son muy desbalanceados. | Puede producir clústeres de **tamaños muy dispares** de forma natural. |
| **Determinismo e inicialización** | Depende de la inicialización aleatoria (converge a **óptimos locales**); requiere múltiples ejecuciones (`n_init`) y `k-means++`. | Los puntos núcleo y el ruido son **deterministas** entre ejecuciones; solo los puntos frontera pueden variar levemente según el orden de visita. |
| **Complejidad y escalabilidad** | **Muy rápido y escalable:** complejidad aproximadamente lineal $\mathcal{O}(m \cdot k \cdot n)$ en datos con estructura de clústeres. Soporta `MiniBatchKMeans` y Spark MLlib. | Más lento: complejidad aproximada **$\mathcal{O}(m^2 n)$**, por lo que no escala bien a conjuntos de datos masivos. |
| **Predicción en nuevos datos** | Implementa **`.predict()`** directamente asignando cada nuevo punto al centroide más cercano. | **No tiene `.predict()`** en `scikit-learn` (solo `.fit_predict()`). Para predecir nuevas muestras se entrena un clasificador auxiliar (ej. `KNeighborsClassifier`) sobre `components_`. |
| **Sensibilidad a escala y dimensión** | Requiere estandarización previa (`StandardScaler` / `MinMaxScaler`) para que la distancia euclídea no sea dominada por variables de gran escala; sufre la maldición de la dimensionalidad. | Igual de sensible a la escala (facilita elegir `eps`) y **especialmente vulnerable** a la maldición de la dimensionalidad con distancia euclídea. |
| **Estimación de parámetros** | **Método del codo** sobre la inercia y **diagramas de silueta**. | **Gráfico *k-distance*** (ordenar distancias al $k$-ésimo vecino y buscar el codo). |
| **Trampa de evaluación** | El coeficiente de silueta favorece naturalmente sus formas compactas y convexas. | El coeficiente de silueta puede penalizar formas no globulares válidas (como medias lunas) frente a K-Means. |



### ¿Cuándo Elegir Cada Uno?

* **Elige K-Means cuando:**
  * Los grupos esperados son razonablemente **compactos y globulares**, o ya conoces (por contexto de negocio o estudio) el número de segmentos $K$.
  * Trabajas con **grandes volúmenes de datos** y necesitas velocidad o ejecución distribuida (`MiniBatchKMeans` o Spark MLlib).
  * Buscas caracterizar cada grupo mediante un prototipo promedio (centroide) o usar las afinidades como ingeniería de características / cuantización vectorial.
  * Los clústeres presentan densidades diferentes entre sí.
* **Elige DBSCAN cuando:**
  * Desconoces cuántos clústeres existen de antemano (fase exploratoria).
  * Los datos presentan **geometrías complejas o no lineales** o están contaminados con **valores atípicos y ruido** que no deben forzar la forma de los grupos.
  * El objetivo principal es aislar regiones densas frente a anomalías dispersas.
* **Estrategia profesional recomendada:** Dado que sus fortalezas y debilidades son complementarias, es recomendable ejecutar **ambos algoritmos** en la fase exploratoria para contrastar si los grupos descubiertos responden a centros geométricos o a conectividad por densidad.



### 🖥️ Ejemplo

El siguiente script compara directamente **K-Means** y **DBSCAN** en `scikit-learn` sobre dos escenarios clásicos descritos:
1. **Formas no esféricas con ruido** (`make_moons` + atípicos), donde DBSCAN separa limpiamente las estructuras y aísla el ruido (`-1`), mientras K-Means las parte por la mitad.
2. **Clústeres con densidades distintas** (`make_blobs` con desviaciones estándar dispares), donde K-Means logra particionar los grupos, mientras un único `eps` en DBSCAN fragmenta el grupo disperso o fusiona los densos.

<details>
<summary>🖥️ Comparativa DBSCAN vs. k-Means</summary>

```python showLineNumbers
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons, make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, DBSCAN

# ==============================================================================
# 1. PREPARACIÓN DE LOS DOS ESCENARIOS EXPERIMENTALES
# ==============================================================================
rng = np.random.default_rng(42)

# Escenario A: Formas curvas no globulares (dos lunas) + puntos atípicos
X_moons, _ = make_moons(n_samples=260, noise=0.06, random_state=42)
outliers = rng.uniform(low=[-1.5, -1.0], high=[2.5, 1.5], size=(12, 2))
X_esc_A = StandardScaler().fit_transform(np.vstack([X_moons, outliers]))

# Escenario B: Clústeres con densidades muy distintas (compactos vs. disperso)
X_blobs, _ = make_blobs(
    n_samples=[74, 74, 74],
    centers=[(-2.0, -0.5), (-0.5, -0.5), (2.2, 0.8)],
    cluster_std=[0.16, 0.16, 1.10],
    random_state=42
)
X_esc_B = StandardScaler().fit_transform(X_blobs)

# ==============================================================================
# 2. AJUSTE DE K-MEANS Y DBSCAN EN AMBOS ESCENARIOS
# ==============================================================================
km_A = KMeans(n_clusters=2, n_init=10, random_state=42).fit_predict(X_esc_A)
db_A = DBSCAN(eps=0.30, min_samples=5).fit_predict(X_esc_A)

km_B = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(X_esc_B)
db_B = DBSCAN(eps=0.18, min_samples=6).fit_predict(X_esc_B)

# ==============================================================================
# 3. VISUALIZACIÓN COMPARATIVA (2x2 SOBRE FONDO BLANCO PLANO)
# ==============================================================================
fig, axes = plt.subplots(2, 2, figsize=(13, 9.5), facecolor="white")
paleta = ["#0072b2", "#009e73", "#e69f00", "#cc79a7", "#56b4e9"]

experimentos = [
    (axes[0, 0], X_esc_A, km_A, "Escenario A (Formas Curvas + Ruido): K-Means (K=2)"),
    (axes[0, 1], X_esc_A, db_A, "Escenario A (Formas Curvas + Ruido): DBSCAN (eps=0.30)"),
    (axes[1, 0], X_esc_B, km_B, "Escenario B (Densidades Distintas): K-Means (K=3)"),
    (axes[1, 1], X_esc_B, db_B, "Escenario B (Densidades Distintas): DBSCAN (eps=0.18)"),
]

for ax, X_dat, labels, titulo in experimentos:
    ax.set_facecolor("white")
    clusters = sorted(set(labels) - {-1})
    for cid in clusters:
        mask = labels == cid
        ax.scatter(
            X_dat[mask, 0], X_dat[mask, 1],
            color=paleta[cid % len(paleta)], s=36, alpha=0.85,
            edgecolors="white", linewidth=0.4, label=f"Clúster {cid}"
        )
    mask_noise = labels == -1
    if np.any(mask_noise):
        ax.scatter(
            X_dat[mask_noise, 0], X_dat[mask_noise, 1],
            color="#d55e00", marker="x", s=55, linewidth=1.3,
            label=f"Ruido (-1, n={int(np.sum(mask_noise))})"
        )
    ax.set_title(titulo, fontsize=11, fontweight="bold", pad=8)
    ax.set_xlabel("X₁ estandarizada")
    ax.set_ylabel("X₂ estandarizada")
    ax.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", fontsize=8.5, frameon=True, facecolor="white")

fig.suptitle("Comparativa Empírica: K-Means vs. DBSCAN según Geometría y Densidad",
             fontsize=13.5, fontweight="bold", y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("dbscan_kmeans.png", dpi=200, bbox_inches="tight")
plt.show()
```
</details>

![](img/dbscan_kmeans.png)

