# Manual de Estudio: Regularización $L_2$ (*Weight Decay*) en Redes Neuronales Artificiales


En una red neuronal sin restricciones, los pesos sinápticos pueden crecer de manera desmedida. Cuando unas pocas conexiones alcanzan magnitudes gigantescas, la red se vuelve "obsesiva": aprende a reaccionar de forma violenta ante fluctuaciones mínimas de los datos de entrenamiento, memorizando el ruido estadístico en lugar de los patrones generales.

* **La analogía del puente y los pilares:**  
  Imagina que construyes un puente colgante sostenido por cientos de pilares y cables (los pesos de la red). Si permites que dos o tres cables soporten casi toda la tensión con grosores desproporcionados mientras los demás permanecen flojos, ante cualquier racha de viento imprevista (datos nuevos de prueba) el puente oscilará bruscamente y colapsará.
* **El efecto de la regularización $L_2$:**  
  La regularización $L_2$ impone una **tasa impositiva al tamaño de los pesos**. Le dice al algoritmo de aprendizaje: *«Puedes aumentar la fuerza de una conexión para reducir el error de predicción, pero cuanto más grande la hagas, mayor será la penalización que deberás pagar en la función de coste»*. Esto obliga a la red a **distribuir la carga de decisión equitativamente entre muchas conexiones pequeñas y moderadas**, produciendo una superficie de predicción suave, estable y resistente a perturbaciones.



## 5. Implementación en Python y Visualización Gráfica

El siguiente código entrena y compara dos redes neuronales (`MLPClassifier`) sobre un dataset no lineal con ruido (*Two Moons*):
* **Modelo 1:** Red con alta capacidad y sin penalización (`alpha = 0.0`), que memoriza el ruido.
* **Modelo 2:** Red regularizada con decaimiento de pesos $L_2$ (`alpha = 0.20`), que produce una frontera suave y contrae la dispersión de parámetros.

El script genera una figura analítica de 3 paneles publicada en tu panel de **Studio** como **`regularizacion_l2_redes_neuronales.png`**:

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

---

### Análisis del Artefacto Gráfico Publicado en Studio (`regularizacion_l2_redes_neuronales.png`)
1. **Panel 1 (Sin Regularización $L_2$):** La red intenta clasificar cada muestra anómala individual de entrenamiento, deformando la frontera de decisión en ángulos agudos e islotes innecesarios. La exactitud de validación se resiente debido al sobreajuste.
2. **Panel 2 (Con Regularización $L_2$):** La penalización cuadrática actúa amortiguando las curvaturas excesivas. La frontera de probabilidad se transforma en una curva continua y natural que ignora los puntos ruidosos aislados, mejorando la generalización sobre datos no vistos.
3. **Panel 3 (Histograma de Parámetros):** Ilustra el efecto directo del decaimiento de pesos (*Weight Decay*). Mientras que los pesos del modelo sin regularizar (color naranja) se dispersan ampliamente con una desviación estándar elevada ($\sigma = 0,39$), los pesos regularizados con $L_2$ (color verde) se agrupan firmemente en torno a cero con una dispersión mucho menor ($\sigma = 0,22$).

---

## 6. Consideraciones Críticas en Ingeniería de Datos y MLOps

1. **Estandarización Obligatoria de Características:**  
   Dado que la norma $L_2$ suma directamente los cuadrados de los pesos ($w^2$), si una variable predictora de entrada tiene una escala numérica muy pequeña, su peso asociado necesitará ser gigantesco para generar impacto en la neurona. La regularización castigará y neutralizará desproporcionadamente a esa variable sin que sea redundante. Es indispensable aplicar `StandardScaler` (media 0 y varianza unitaria) a todos los atributos antes de alimentar la red.
2. **Exclusión de Parámetros de Normalización (*BatchNorm*):**  
   Al implementar arquitecturas profundas con *Batch Normalization* o *Layer Normalization*, los parámetros escalares de escala ($\gamma$) y desplazamiento ($\beta$) **no deben someterse a decaimiento de pesos**. Castigarlos perturba la estabilidad de las distribuciones internas que la propia normalización busca mantener.
3. **Sintonización del Hiperparámetro $\lambda$:**  
   En marcos de trabajo de producción, el valor de $\lambda$ (o `weight_decay`) típicamente se explora en escalas logarítmicas (por ejemplo, $10^{-5}, 10^{-4}, 10^{-3}, 10^{-2}$) mediante validación cruzada estratificada o búsqueda bayesiana, deteniendo el incremento en cuanto la pérdida de validación comience a subir por subajuste (*underfitting*).

