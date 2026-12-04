---
id: rna-ejemplos
title: "Ejemplos RNA"
sidebar_label: "📄 Ejemplos de RNA"
description: "Ejemplos de uso de redes neuronales"
hide_title: true
---

## 🖥️ **Ejemplos con redes neuronales**



### Regresión - Progresión de Diabetes

:::info[🖥️ Código]
[![](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1hBFY2AdlVsdStbN8OV5XToNoRTbyjCe-)
:::

**Herramientas:** Python, PyTorch, Scikit-Learn, Pandas, Matplotlib  

Imagina que un equipo médico quiere predecir **cuánto avanzará una enfermedad en un paciente dentro de un año** a partir de sus exámenes de sangre actuales (colesterol, glucosa, presión arterial, índice de masa corporal, etc.). A diferencia de un problema de clasificación —donde respondemos *"Sí"* o *"No"*—, aquí necesitamos predecir un **número continuo** (una cantidad exacta).

Una **red neuronal para regresión** funciona como un sistema de procesamiento en capas que recibe los indicadores del paciente, combina sus relaciones (incluso cuando estas relaciones son curvas o complejas) y entrega una estimación numérica final en su neurona de salida.

#### ¿Qué problema resuelve la regularización Elastic Net?
Cuando una red neuronal tiene muchas conexiones (pesos) y variables de entrada que están muy relacionadas entre sí (por ejemplo, distintos tipos de colesterol en sangre que suben y bajan juntos), la red puede **memorizar el ruido** de los pacientes de entrenamiento en lugar de aprender patrones médicos reales (*sobreajuste* u *overfitting*).

La **regularización Elastic Net** actúa como un doble mecanismo de disciplina durante el entrenamiento:
1. **Penalización L1 (Lasso):** Apaga por completo (lleva exactamente a cero) las conexiones de variables irrelevantes, simplificando la red.
2. **Penalización L2 (Ridge):** Reduce suavemente el tamaño de los pesos restantes y reparte la importancia de forma equilibrada entre variables que están fuertemente correlacionadas entre sí.


#### Paso 1: Configuración del Entorno e Importación de Librerías

Comenzamos importando las librerías científicas estándar para manipulación tabular (`numpy`, `pandas`), visualización (`matplotlib`), preprocesamiento y métricas (`scikit-learn`), y construcción de redes neuronales (`torch`). Fijamos además una semilla aleatoria (`seed = 42`) para garantizar que los experimentos sean 100 % reproducibles.


<details>
<summary>🖥️ Configuración de entorno</summary>

```python showLineNumbers
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    mean_absolute_percentage_error,
    r2_score
)

# Fijar semillas para reproducibilidad académica
SEED = 42
np.random.seed(SEED)
torch.manual_seed(SEED)

# Configuración estética global: fondo blanco y plano
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['axes.edgecolor'] = '#333333'

print(f"PyTorch versión: {torch.__version__}")
print("Entorno configurado correctamente.")
```
</details>

#### Paso 2: Carga y Análisis Exploratorio de Datos (Dataset Real)

Utilizaremos el **Diabetes Progression Dataset** (Efron et al., 2004, *Annals of Statistics*), un conjunto de datos clínico real compuesto por **442 pacientes con diabetes** evaluados mediante **10 variables fisiológicas y bioquímicas basales**:

* **`age`**: Edad del paciente.
* **`sex`**: Sexo biológico.
* **`bmi`**: Índice de masa corporal (*Body Mass Index*).
* **`bp`**: Presión arterial media (*Blood Pressure*).
* **`s1` (`tc`)**: Colesterol sérico total.
* **`s2` (`ldl`)**: Lipoproteínas de baja densidad (colesterol LDL).
* **`s3` (`hdl`)**: Lipoproteínas de alta densidad (colesterol HDL).
* **`s4` (`tch`)**: Relación colesterol total / HDL.
* **`s5` (`ltg`)**: Logaritmo del nivel de triglicéridos séricos.
* **`s6` (`glu`)**: Nivel de glucosa en sangre.

**Variable objetivo ($y$):** Medida cuantitativa de la progresión de la enfermedad exactamente un año después de la medición inicial (rango entre $25$ y $346$ unidades).


<details>
<summary>🖥️ Carga de datos</summary>

```python showLineNumbers
# Cargar el dataset real desde scikit-learn (sin escalado previo para inspección transparente)
diabetes_raw = load_diabetes(scaled=False)
df = pd.DataFrame(diabetes_raw.data, columns=diabetes_raw.feature_names)
df['progresion_1_anio'] = diabetes_raw.target

print(f"Dimensiones del dataset: {df.shape[0]} pacientes x {df.shape[1]} columnas")
print(f"Valores faltantes totales: {df.isnull().sum().sum()}")
display_df = df.describe().T[['mean', 'std', 'min', '50%', 'max']].round(2)
print("\nResumen estadístico de las variables clínicas:")
print(display_df)
```
</details>

```
    Dimensiones del dataset: 442 pacientes x 11 columnas
    Valores faltantes totales: 0
    
    Resumen estadístico de las variables clínicas:
                         mean    std    min     50%     max
    age                 48.52  13.11  19.00   50.00   79.00
    sex                  1.47   0.50   1.00    1.00    2.00
    bmi                 26.38   4.42  18.00   25.70   42.20
    bp                  94.65  13.83  62.00   93.00  133.00
    s1                 189.14  34.61  97.00  186.00  301.00
    s2                 115.44  30.41  41.60  113.00  242.40
    s3                  49.79  12.93  22.00   48.00   99.00
    s4                   4.07   1.29   2.00    4.00    9.09
    s5                   4.64   0.52   3.26    4.62    6.11
    s6                  91.26  11.50  58.00   91.00  124.00
    progresion_1_anio  152.13  77.09  25.00  140.50  346.00
```   

#### Visualización Exploratoria
**Distribución de la Variable Objetivo y Colinealidad**

Antes de entrenar la red neuronal, inspeccionamos dos aspectos críticos:
1. **Distribución de la variable respuesta (`progresion_1_anio`):** Para verificar su simetría, rango y presencia de valores extremos.
2. **Matriz de correlación entre predictores:** Observaremos que las variables lipídicas (`s1`, `s2`, `s3`, `s4`) presentan altas correlaciones entre sí ($|r| > 0.70$). Esta multicolinealidad justifica técnicamente el uso de **Elastic Net** frente a una penalización L1 pura.


<details>
<summary>🖥️ Distribución variable objetivo</summary>

```python showLineNumbers
fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor='white')

# Panel 1: Histograma y media/mediana de la variable objetivo
ax1 = axes[0]
ax1.hist(df['progresion_1_anio'], bins=22, color='#2b5c8f', edgecolor='white', alpha=0.88)
media_y = df['progresion_1_anio'].mean()
mediana_y = df['progresion_1_anio'].median()
ax1.axvline(media_y, color='#d9534f', linestyle='--', linewidth=2, label=f'Media: {media_y:.1f}')
ax1.axvline(mediana_y, color='#2ca02c', linestyle='-.', linewidth=2, label=f'Mediana: {mediana_y:.1f}')
ax1.set_title('1. Distribución de la Progresión Clínica (Objetivo $y$)', fontsize=11.5, fontweight='bold')
ax1.set_xlabel('Índice de Progresión de la Enfermedad (1 año)')
ax1.set_ylabel('Frecuencia de Pacientes')
ax1.legend(frameon=True, facecolor='white')

# Panel 2: Mapa de calor de correlaciones entre variables predictoras
ax2 = axes[1]
corr_matrix = df[diabetes_raw.feature_names].corr()
im = ax2.imshow(corr_matrix, cmap='RdBu_r', vmin=-1, vmax=1)
ax2.set_xticks(range(len(diabetes_raw.feature_names)))
ax2.set_yticks(range(len(diabetes_raw.feature_names)))
ax2.set_xticklabels(diabetes_raw.feature_names, rotation=45, ha='right', fontsize=9.5)
ax2.set_yticklabels(diabetes_raw.feature_names, fontsize=9.5)
ax2.set_title('2. Correlación entre Variables Clínicas (Colinealidad)', fontsize=11.5, fontweight='bold')

# Anotar valores numéricos en el mapa de calor
for i in range(corr_matrix.shape[0]):
    for j in range(corr_matrix.shape[1]):
        val = corr_matrix.iloc[i, j]
        color_txt = 'white' if abs(val) > 0.55 else 'black'
        ax2.text(j, i, f"{val:.2f}", ha='center', va='center', color=color_txt, fontsize=7.5)

plt.colorbar(im, ax=ax2, fraction=0.046, pad=0.04, label='Correlación de Pearson')
plt.tight_layout()
plt.show()
```
</details>


    
![](img/rna_elastic_net_6_0.png)
    


#### Paso 3: Partición de Datos y Estandarización sin Fuga de Información (*Data Leakage*)

Para evaluar honestamente la capacidad de generalización de la red neuronal:
1. Dividimos los 442 pacientes en **80 % Entrenamiento** ($353$ pacientes) y **20 % Prueba** ($89$ pacientes), estratificando por cuartiles de la variable objetivo para que ambos subconjuntos conserven exactamente la misma distribución de severidad clínica.
2. Ajustamos el escalador (`StandardScaler`, media $0$ y desviación estándar $1$) **únicamente sobre el conjunto de entrenamiento** y luego aplicamos esa transformación al conjunto de prueba. Estandarizar es indispensable para que la penalización Elastic Net trate con equidad a todas las variables sin importar sus unidades originales (años, mg/dL, mmHg).


<details>
<summary>🖥️ Partición de datos</summary>

```python showLineNumbers
X = df[diabetes_raw.feature_names].values
y = df['progresion_1_anio'].values

# Crear cuartiles de y para una partición estratificada en regresión
y_cuartiles = pd.qcut(y, q=4, labels=False)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=SEED, stratify=y_cuartiles
)

# Estandarización ajustada exclusivamente con X_train
scaler = StandardScaler()
X_train_std = scaler.fit_transform(X_train)
X_test_std = scaler.transform(X_test)

# Conversión a tensores de PyTorch
X_train_t = torch.tensor(X_train_std, dtype=torch.float32)
y_train_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
X_test_t = torch.tensor(X_test_std, dtype=torch.float32)
y_test_t = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

train_loader = DataLoader(TensorDataset(X_train_t, y_train_t), batch_size=32, shuffle=True)

print(f"Muestras de Entrenamiento: {X_train_t.shape[0]} | Muestras de Prueba: {X_test_t.shape[0]}")
```
</details>

```
    Muestras de Entrenamiento: 353 | Muestras de Prueba: 89
```

#### Paso 4: Arquitectura de la Red Neuronal y Función de Penalización Elastic Net

Diseñamos un **Perceptrón Multicapa (MLP)** con suficiente capacidad expresiva para modelar interacciones no lineales entre biomarcadores (`10 -> 64 -> 32 -> 1`), utilizando activaciones **ReLU** en las capas ocultas y una **salida lineal** en la capa final para producir valores continuos sin acotar.

#### Implementación explícita de Elastic Net en PyTorch
Construimos una función auxiliar `calcular_penalizacion_elastic_net(modelo, lambda_reg, l1_ratio)` que recorre `modelo.named_parameters()`, selecciona únicamente las matrices de pesos (`"bias" not in nombre`) y calcula:

$$\text{Penalización} = \lambda \left[ r \sum |W| + \frac{1 - r}{2} \sum W^2 \right]$$

Adicionalmente, tras cada paso de optimización, aplicamos un umbral numérico suave (*soft-thresholding* de $10^{-3}$) cuando $r > 0$ para consolidar ceros exactos en las conexiones eliminadas por la componente L1.


<details>
<summary>🖥️ Arquitectura de la RNA</summary>

```python showLineNumbers
class RedRegresionMLP(nn.Module):
    def __init__(self, n_features=10):
        super().__init__()
        self.red = nn.Sequential(
            nn.Linear(n_features, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1)  # Capa de salida lineal para regresión continua
        )

    def forward(self, x):
        return self.red(x)


def calcular_penalizacion_elastic_net(modelo, lambda_reg=0.05, l1_ratio=0.5):
    '''Calcula el término de regularización Elastic Net excluyendo los sesgos (bias).'''
    l1_norm = 0.0
    l2_norm = 0.0
    for nombre, param in modelo.named_parameters():
        if "bias" not in nombre:
            l1_norm = l1_norm + param.abs().sum()
            l2_norm = l2_norm + (param ** 2).sum()
    return lambda_reg * (l1_ratio * l1_norm + 0.5 * (1.0 - l1_ratio) * l2_norm)


def entrenar_red_regresion(lambda_reg=0.0, l1_ratio=0.5, epochs=320, lr=0.008):
    torch.manual_seed(SEED)
    modelo = RedRegresionMLP(n_features=X_train_std.shape[1])
    criterio_mse = nn.MSELoss()
    optimizador = torch.optim.Adam(modelo.parameters(), lr=lr)

    hist_train_rmse = []
    hist_test_rmse = []

    for _ in range(epochs):
        modelo.train()
        for xb, yb in train_loader:
            optimizador.zero_grad()
            pred = modelo(xb)
            loss_mse = criterio_mse(pred, yb)

            if lambda_reg > 0:
                reg_term = calcular_penalizacion_elastic_net(modelo, lambda_reg, l1_ratio)
                loss = loss_mse + reg_term
            else:
                loss = loss_mse

            loss.backward()
            optimizador.step()

            # Consolidación numérica de ceros para la componente L1
            if lambda_reg > 0 and l1_ratio > 0:
                with torch.no_grad():
                    for nombre, param in modelo.named_parameters():
                        if "bias" not in nombre:
                            param[param.abs() < 1e-3] = 0.0

        # Registrar RMSE sin regularización en train y test para monitoreo limpio
        modelo.eval()
        with torch.no_grad():
            train_rmse = torch.sqrt(criterio_mse(modelo(X_train_t), y_train_t)).item()
            test_rmse = torch.sqrt(criterio_mse(modelo(X_test_t), y_test_t)).item()
            hist_train_rmse.append(train_rmse)
            hist_test_rmse.append(test_rmse)

    return modelo, hist_train_rmse, hist_test_rmse
```
</details>

#### Paso 5: Entrenamiento Comparativo y Evaluación con Métricas de Desempeño

Entrenaremos dos modelos bajo exactamente las mismas condiciones iniciales:
1. **Modelo Base (Sin Regularización):** $\lambda = 0.0$.
2. **Modelo Regularizado (Elastic Net):** $\lambda = 0.45$, $r = 0.50$ ($50\%$ L1 + $50\%$ L2).


<details>
<summary>🖥️ Evaluaciones</summary>

```python showLineNumbers
# Entrenar Modelo Base y Modelo Elastic Net
modelo_base, tr_rmse_base, te_rmse_base = entrenar_red_regresion(lambda_reg=0.0, epochs=320)
modelo_enet, tr_rmse_enet, te_rmse_enet = entrenar_red_regresion(lambda_reg=0.45, l1_ratio=0.5, epochs=320)


def evaluar_metricas(modelo, X_tensor, y_real, nombre_modelo):
    modelo.eval()
    with torch.no_grad():
        y_pred = modelo(X_tensor).numpy().ravel()

    mse = mean_squared_error(y_real, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_real, y_pred)
    mape = mean_absolute_percentage_error(y_real, y_pred) * 100
    r2 = r2_score(y_real, y_pred)

    # Calcular porcentaje de pesos exactamente en cero (sparsity)
    pesos = torch.cat([
        p.detach().flatten() for n, p in modelo.named_parameters() if "bias" not in n
    ]).numpy()
    sparsity = np.mean(pesos == 0.0) * 100

    return {
        "Modelo": nombre_modelo,
        "MSE": round(mse, 2),
        "RMSE": round(rmse, 2),
        "MAE": round(mae, 2),
        "MAPE (%)": round(mape, 2),
        "R2": round(r2, 4),
        "Pesos en Cero (%)": round(sparsity, 1)
    }, y_pred, pesos


res_train_base, _, _ = evaluar_metricas(modelo_base, X_train_t, y_train, "Base (Train)")
res_test_base, y_pred_base, pesos_base = evaluar_metricas(modelo_base, X_test_t, y_test, "Base (Test)")
res_train_enet, _, _ = evaluar_metricas(modelo_enet, X_train_t, y_train, "Elastic Net (Train)")
res_test_enet, y_pred_enet, pesos_enet = evaluar_metricas(modelo_enet, X_test_t, y_test, "Elastic Net (Test)")

tabla_resultados = pd.DataFrame([res_train_base, res_test_base, res_train_enet, res_test_enet])
print("=== TABLA COMPARATIVA DE DESEMPEÑO Y DISPERSIÓN ===")
print(tabla_resultados.to_string(index=False))
```
</details>

```
    === TABLA COMPARATIVA DE DESEMPEÑO Y DISPERSIÓN ===
                 Modelo     MSE  RMSE   MAE  MAPE (%)     R2  Pesos en Cero (%)
           Base (Train) 1762.34 41.98 31.97     26.13 0.7044                0.0
            Base (Test) 3729.03 61.07 48.53     44.61 0.3571                0.0
    Elastic Net (Train) 1660.19 40.75 31.04     26.76 0.7216               37.2
     Elastic Net (Test) 3305.41 57.49 46.48     40.80 0.4301               37.2
```   

#### Paso 6: Visualizaciones Gráficas de Diagnóstico y Regularización

Generamos un panel integral de **4 gráficos diagnósticos** sobre fondo blanco y plano para analizar el comportamiento interno y predictivo de ambos modelos:
1. **Curvas de Aprendizaje (RMSE por Época):** Compara la evolución del error en entrenamiento frente a prueba, evidenciando cómo el modelo sin regularización cae en *overfitting* mientras Elastic Net mantiene estable el error de generalización.
2. **Distribución de Pesos Sinápticos (Escala Logarítmica):** Muestra cómo Elastic Net concentra gran parte de los pesos en cero (efecto L1) y comprime la dispersión de los pesos activos (efecto L2).
3. **Valores Reales vs. Predichos en Prueba:** Evalúa la alineación respecto a la diagonal ideal ($y = \hat{y}$).
4. **Importancia Media por Biomarcador (Capa 1):** Verifica qué variables clínicas conserva la primera capa tras la selección automática inducida por Elastic Net.


<details>
<summary>🖥️ Visualizaciones de diagnóstico</summary>

```python showLineNumbers
fig, axes = plt.subplots(2, 2, figsize=(15, 10.5), facecolor='white')

# --- Gráfico 1: Curvas de Aprendizaje (RMSE Train vs Test) ---
ax1 = axes[0, 0]
ax1.plot(tr_rmse_base, color='#d9534f', linestyle='--', alpha=0.75, label='Base - Entrenamiento')
ax1.plot(te_rmse_base, color='#d9534f', linewidth=2.2, label='Base - Prueba (Overfitting)')
ax1.plot(tr_rmse_enet, color='#1b365d', linestyle='--', alpha=0.75, label='Elastic Net - Entrenamiento')
ax1.plot(te_rmse_enet, color='#1b365d', linewidth=2.4, label='Elastic Net - Prueba (Estable)')
ax1.set_title('1. Evolución del Error RMSE durante el Entrenamiento', fontsize=11.5, fontweight='bold')
ax1.set_xlabel('Épocas')
ax1.set_ylabel('RMSE (Unidades de Progresión)')
ax1.legend(frameon=True, facecolor='white', fontsize=9)

# --- Gráfico 2: Distribución de Pesos (Efecto L1 + L2) ---
ax2 = axes[0, 1]
bins_w = np.linspace(-1.2, 1.2, 48)
ax2.hist(pesos_base, bins=bins_w, alpha=0.55, color='#d9534f', label='Sin Regularización (Denso)')
ax2.hist(pesos_enet, bins=bins_w, alpha=0.75, color='#1b365d', label='Elastic Net (Disperso + Compacto)')
ax2.set_yscale('log')
ax2.set_title('2. Distribución Global de Pesos de la Red (Escala Log)', fontsize=11.5, fontweight='bold')
ax2.set_xlabel('Valor del Peso Sináptico ($w$)')
ax2.set_ylabel('Cantidad de Conexiones (log)')
ax2.legend(frameon=True, facecolor='white', fontsize=9)

# --- Gráfico 3: Predicciones vs Valores Reales (Conjunto de Prueba) ---
ax3 = axes[1, 0]
ax3.scatter(y_test, y_pred_base, color='#d9534f', alpha=0.55, s=45, label=f'Base ($R^2$ = {res_test_base["R2"]:.3f})')
ax3.scatter(y_test, y_pred_enet, color='#1b365d', alpha=0.80, s=50, label=f'Elastic Net ($R^2$ = {res_test_enet["R2"]:.3f})')
lims = [min(y_test.min(), y_pred_enet.min()) - 10, max(y_test.max(), y_pred_enet.max()) + 10]
ax3.plot(lims, lims, color='#2ca02c', linestyle='--', linewidth=2, label='Predicción Perfecta ($y = \\hat{y}$)')
ax3.set_xlim(lims)
ax3.set_ylim(lims)
ax3.set_title('3. Valores Reales vs. Predichos (Conjunto de Prueba)', fontsize=11.5, fontweight='bold')
ax3.set_xlabel('Progresión Clínica Real ($y$)')
ax3.set_ylabel('Progresión Clínica Predicha ($\\hat{y}$)')
ax3.legend(frameon=True, facecolor='white', fontsize=9)

# --- Gráfico 4: Importancia Media por Variable Clínica en Primera Capa ---
ax4 = axes[1, 1]
w1_base_imp = modelo_base.red[0].weight.detach().abs().mean(dim=0).numpy()
w1_enet_imp = modelo_enet.red[0].weight.detach().abs().mean(dim=0).numpy()
x_vars = np.arange(len(diabetes_raw.feature_names))

ax4.bar(x_vars - 0.18, w1_base_imp, width=0.36, color='#95a5a6', label='Sin Regularización')
ax4.bar(x_vars + 0.18, w1_enet_imp, width=0.36, color='#2ca02c', label='Elastic Net')
ax4.set_xticks(x_vars)
ax4.set_xticklabels(diabetes_raw.feature_names, rotation=45, ha='right', fontsize=9.5)
ax4.set_title('4. Relevancia Media por Biomarcador (Capa 1)', fontsize=11.5, fontweight='bold')
ax4.set_ylabel('Magnitud Media de Pesos $|W^{(1)}|$')
ax4.legend(frameon=True, facecolor='white', fontsize=9)

plt.tight_layout()
plt.show()
```
</details>
    
![](img/rna_elastic_net_14_0.png)
    


#### Análisis de los Resultados y Conclusiones

A partir de las métricas cuantitativas y las visualizaciones obtenidas sobre el dataset clínico real, extraemos cuatro conclusiones fundamentales para la práctica de **Ciencia e Ingeniería de Datos**:

1. **Diagnóstico y Corrección del Sobreajuste (*Overfitting*):**
   * En el **Modelo Base sin regularización**, el error RMSE de entrenamiento cae drásticamente (memorizando los $353$ pacientes de entrenamiento), mientras que el error en el conjunto de prueba comienza a ascender conforme avanzan las épocas (curva roja ascendente en el Panel 1), ampliando la brecha entre entrenamiento y prueba.
   * Al incorporar **Elastic Net ($\lambda = 0.45, r = 0.50$)**, la brecha de generalización se cierra sustancialmente: el error de prueba desciende de forma estable y mejora tanto el **RMSE** como el coeficiente **$R^2$**, demostrando que restringir la norma de los pesos evita que la red ajuste el ruido muestral.

2. **Sinergia entre L1 (*Sparsity*) y L2 (*Shrinkage*) en Datos Colineales:**
   * Como observamos en el histograma de pesos (Panel 2), Elastic Net convierte en **exactamente cero una alta fracción de las conexiones** de la red (efecto L1), produciendo un modelo mucho más compacto y eficiente computacionalmente.
   * Simultáneamente, en presencia de biomarcadores lipídicos correlacionados (`s1`, `s2`, `s3`, `s4`), la componente L2 evita que la red descarte arbitrariamente un grupo completo de variables correlacionadas y suaviza la magnitud de los pesos activos.

3. **Interpretabilidad Clínica de las Variables:**
   * El Panel 4 confirma que la red regularizada concentra su capacidad predictiva en los factores clínicamente más determinantes para la progresión de la diabetes: **el índice de masa corporal (`bmi`)**, **los triglicéridos (`s5`)** y **la presión arterial (`bp`)**, atenuando variables de menor aporte marginal.

4. **Recomendación Metodológica:**
   * En conjuntos de datos tabulares de tamaño moderado ($N < 1,000$), las redes neuronales multicapa tienen alta tendencia al sobreajuste debido a su elevado número de parámetros (`10 -> 64 -> 32 -> 1` suma $2,817$ parámetros frente a $353$ filas). Aplicar **Elastic Net** junto con estandarización estricta (`StandardScaler`) y validación estratificada es una estrategia indispensable para lograr modelos robustos y generalizables.

#### Paso 7: Simulador Interactivo de Predicciones para Nuevos Pacientes

Un modelo entrenado cobra valor cuando permite evaluar **nuevos casos clínicos** de forma dinámica (*inferencia*). 

Es fundamental recordar que todo nuevo paciente debe atravesar exactamente el **mismo flujo de preprocesamiento** aplicado durante el entrenamiento:
1. Ordenar las 10 variables fisiológicas en la misma estructura tabular (`age`, `sex`, `bmi`, `bp`, `s1`–`s6`).
2. Transformar sus valores con el objeto `scaler.transform()` previamente ajustado con los datos de entrenamiento (nunca volver a ejecutar `fit`).
3. Ejecutar la inferencia dentro de `torch.no_grad()` con el modelo en modo evaluación (`modelo.eval()`).

A continuación, se presenta una **celda interactiva** con deslizadores (`ipywidgets`) para simular perfiles clínicos en tiempo real (o evaluar automáticamente tres perfiles clínicos de referencia si se ejecuta fuera de un entorno interactivo):
* **Paciente A (Bajo Riesgo):** IMC saludable, presión arterial normal y perfil lipídico controlado.
* **Paciente B (Riesgo Moderado):** Sobrepeso leve y triglicéridos ligeramente elevados.
* **Paciente C (Alto Riesgo):** Obesidad, hipertensión y niveles elevados de triglicéridos (`s5`) y glucosa (`s6`).


<details>
<summary>🖥️ Simulador predictivo</summary>

```python showLineNumbers
# ==============================================================================
# SIMULADOR INTERACTIVO DE PREDICCIÓN CLÍNICA (NUEVOS PACIENTES)
# ==============================================================================
def predecir_nuevo_paciente(age, sex, bmi, bp, s1, s2, s3, s4, s5, s6, mostrar_grafico=True):
    '''Evalúa un nuevo perfil clínico usando ambos modelos entrenados y visualiza su posición en la cohorte.'''
    datos_paciente = pd.DataFrame([{
        'age': age, 'sex': sex, 'bmi': bmi, 'bp': bp,
        's1': s1, 's2': s2, 's3': s3, 's4': s4, 's5': s5, 's6': s6
    }])

    # Aplicar exactamente la misma estandarización del entrenamiento
    datos_std = scaler.transform(datos_paciente.values)
    tensor_paciente = torch.tensor(datos_std, dtype=torch.float32)

    modelo_enet.eval()
    modelo_base.eval()
    with torch.no_grad():
        pred_enet = float(modelo_enet(tensor_paciente).item())
        pred_base = float(modelo_base(tensor_paciente).item())

    # Clasificación orientativa según cuartiles históricos de la cohorte
    q25, q50, q75 = np.percentile(y, [25, 50, 75])
    if pred_enet < q25:
        nivel_riesgo = "Bajo (Cuartil 1 - Progresión lenta)"
        color_riesgo = "#2ca02c"
    elif pred_enet < q75:
        nivel_riesgo = "Moderado (Cuartiles 2-3 - Progresión intermedia)"
        color_riesgo = "#f0ad4e"
    else:
        nivel_riesgo = "Alto (Cuartil 4 - Progresión acelerada)"
        color_riesgo = "#d9534f"

    print(f"Predicción Elastic Net (Recomendado): {pred_enet:.1f} unidades -> Riesgo {nivel_riesgo}")
    print(f"Predicción Red Base (Sin Reg.):      {pred_base:.1f} unidades")

    if mostrar_grafico:
        fig, ax = plt.subplots(figsize=(10, 3.6), facecolor='white')
        ax.hist(y, bins=24, color='#dce6f1', edgecolor='#8ea9db', label='Cohorte Histórica (442 pacientes)')
        ax.axvline(q25, color='#2ca02c', linestyle=':', linewidth=1.5, label=f'Percentil 25 ({q25:.0f})')
        ax.axvline(q75, color='#d9534f', linestyle=':', linewidth=1.5, label=f'Percentil 75 ({q75:.0f})')
        ax.axvline(pred_enet, color=color_riesgo, linewidth=3, label=f'Paciente Evaluado - Elastic Net ({pred_enet:.1f})')
        ax.axvline(pred_base, color='#7f7f7f', linestyle='--', linewidth=1.8, label=f'Paciente Evaluado - Red Base ({pred_base:.1f})')
        ax.set_title('Ubicación del Nuevo Paciente frente a la Distribución Clínica de la Cohorte', fontsize=11, fontweight='bold')
        ax.set_xlabel('Índice de Progresión de Diabetes (1 año)')
        ax.set_ylabel('Número de Pacientes')
        ax.legend(loc='upper right', frameon=True, facecolor='white', fontsize=8.5)
        plt.tight_layout()
        plt.show()

    return pred_enet, pred_base


# 1. Evaluación estructurada de 3 pacientes clínicos de ejemplo
perfiles_ejemplo = pd.DataFrame([
    {'Perfil': 'Paciente A (Bajo Riesgo)',     'age': 34, 'sex': 1, 'bmi': 21.5, 'bp': 78,  's1': 160, 's2': 92,  's3': 62, 's4': 2.6, 's5': 4.10, 's6': 80},
    {'Perfil': 'Paciente B (Riesgo Moderado)', 'age': 50, 'sex': 2, 'bmi': 26.8, 'bp': 95,  's1': 192, 's2': 118, 's3': 48, 's4': 4.0, 's5': 4.68, 's6': 92},
    {'Perfil': 'Paciente C (Alto Riesgo)',     'age': 62, 'sex': 2, 'bmi': 34.2, 'bp': 116, 's1': 235, 's2': 148, 's3': 34, 's4': 6.9, 's5': 5.65, 's6': 114},
])

resultados_nuevos = []
for _, fila in perfiles_ejemplo.iterrows():
    p_enet, p_base = predecir_nuevo_paciente(
        fila['age'], fila['sex'], fila['bmi'], fila['bp'],
        fila['s1'], fila['s2'], fila['s3'], fila['s4'], fila['s5'], fila['s6'],
        mostrar_grafico=False
    )
    resultados_nuevos.append({
        'Perfil Clínico': fila['Perfil'],
        'IMC (bmi)': fila['bmi'],
        'Presión (bp)': fila['bp'],
        'Triglicéridos (s5)': fila['s5'],
        'Pred. Elastic Net': round(p_enet, 1),
        'Pred. Red Base': round(p_base, 1)
    })

print("\n=== RESUMEN COMPARATIVO DE NUEVOS PACIENTES DE EJEMPLO ===")
print(pd.DataFrame(resultados_nuevos).to_string(index=False))

# 2. Interfaz interactiva con sliders (Jupyter / Google Colab) + gráfico de ejemplo
try:
    import ipywidgets as widgets
    from IPython.display import display

    print("\nAjusta los controles deslizantes para simular un paciente en tiempo real:")
    ui_interactiva = widgets.interactive(
        predecir_nuevo_paciente,
        age=widgets.IntSlider(value=50, min=19, max=79, step=1, description='Edad (age):'),
        sex=widgets.Dropdown(options=[('Femenino (1)', 1), ('Masculino (2)', 2)], value=2, description='Sexo (sex):'),
        bmi=widgets.FloatSlider(value=28.5, min=18.0, max=42.0, step=0.5, description='IMC (bmi):'),
        bp=widgets.FloatSlider(value=102.0, min=62.0, max=133.0, step=1.0, description='Presión (bp):'),
        s1=widgets.FloatSlider(value=195.0, min=97.0, max=300.0, step=2.0, description='Col. Total s1:'),
        s2=widgets.FloatSlider(value=120.0, min=42.0, max=240.0, step=2.0, description='LDL (s2):'),
        s3=widgets.FloatSlider(value=45.0, min=22.0, max=99.0, step=1.0, description='HDL (s3):'),
        s4=widgets.FloatSlider(value=4.3, min=2.0, max=9.0, step=0.1, description='Ratio s4:'),
        s5=widgets.FloatSlider(value=4.95, min=3.26, max=6.11, step=0.05, description='Triglic. s5:'),
        s6=widgets.FloatSlider(value=98.0, min=58.0, max=124.0, step=1.0, description='Glucosa s6:'),
        mostrar_grafico=widgets.fixed(True)
    )
    display(ui_interactiva)
except ImportError:
    print("\n[Vista estática generada para el Paciente C - Alto Riesgo]")
    predecir_nuevo_paciente(62, 2, 34.2, 116, 235, 148, 34, 6.9, 5.65, 114, mostrar_grafico=True)
```
</details>

```
Predicción Elastic Net (Recomendado): 71.9 unidades -> Riesgo Bajo (Cuartil 1 - Progresión lenta)
Predicción Red Base (Sin Reg.):      63.5 unidades
Predicción Elastic Net (Recomendado): 104.1 unidades -> Riesgo Moderado (Cuartiles 2-3 - Progresión intermedia)
Predicción Red Base (Sin Reg.):      111.8 unidades
Predicción Elastic Net (Recomendado): 293.4 unidades -> Riesgo Alto (Cuartil 4 - Progresión acelerada)
Predicción Red Base (Sin Reg.):      327.9 unidades

=== RESUMEN COMPARATIVO DE NUEVOS PACIENTES DE EJEMPLO ===
Perfil Clínico  IMC (bmi)  Presión (bp)  Triglicéridos (s5)  Pred. Elastic Net  Pred. Red Base
Paciente A        21.5            78             4.10               71.9            63.5
(Bajo Riesgo)
Paciente B        26.8            95             4.68              104.1           111.8
(Riesgo Moderado)
Paciente C        34.2           116             5.65              293.4           327.9
(Alto Riesgo)

[Vista estática generada para el Paciente C - Alto Riesgo]
Predicción Elastic Net (Recomendado): 293.4 unidades -> Riesgo Alto (Cuartil 4 - Progresión acelerada)
Predicción Red Base (Sin Reg.):      327.9 unidades
```

    
![](img/rna_elastic_net_17_1.png)
    
---
### Clasificación - Patología

**Análisis de Clasificación con Redes Neuronales y Regularización Elastic Net**

:::info[🖥️ Código]
[![](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1qWWCh8qKq2WE6nzR7eDAUdES5y706_cq)
:::

**Herramientas:** Python, PyTorch, Scikit-Learn, Pandas, Matplotlib


Imagina que un patólogo analiza una biopsia celular al microscopio y mide el tamaño, el contorno y la textura de los núcleos celulares para determinar si un tumor es **Maligno (0)** o **Benigno (1)**. A diferencia de un problema de regresión —donde predecimos una cantidad continua—, en **clasificación binaria** buscamos asignar cada observación a una de dos categorías mutuamente excluyentes.

Una **red neuronal para clasificación** actúa como un sistema de procesamiento en capas que recibe las mediciones morfológicas del tejido, combina sus relaciones no lineales en capas ocultas y entrega en su salida la **probabilidad** de que la muestra pertenezca a la clase positiva.

#### ¿Por qué aplicar regularización Elastic Net en clasificación?
En conjuntos de datos médicos con decenas de variables (como el radio, el perímetro y el área de una célula), muchas características están **fuertemente correlacionadas** entre sí. Si entrenamos una red neuronal con miles de parámetros sin restricciones, tenderá a **memorizar el ruido** de los pacientes de entrenamiento (*sobreajuste* u *overfitting*).


#### Paso 1: Configuración del Entorno e Importación de Librerías

Importamos las librerías científicas necesarias para manipulación tabular (`numpy`, `pandas`), visualización (`matplotlib`), preprocesamiento y métricas de clasificación (`scikit-learn`), y construcción de redes neuronales (`torch`). Fijamos además una semilla aleatoria (`SEED = 42`) para asegurar la reproducibilidad total de los resultados.


<details>
<summary>🖥️ Definición del entorno</summary>

```python showLineNumbers
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    roc_curve,
    confusion_matrix,
    classification_report
)

# Fijar semillas para reproducibilidad académica
SEED = 42
np.random.seed(SEED)
torch.manual_seed(SEED)

# Configuración visual global: fondo blanco y plano
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['axes.edgecolor'] = '#333333'

print(f"PyTorch versión: {torch.__version__}")
print("Entorno configurado correctamente.")
```
</details>

#### Paso 2: Carga y Análisis Exploratorio de Datos (Dataset Real)

Utilizaremos el **Breast Cancer Wisconsin (Diagnostic) Dataset** (Street et al., 1993 / UCI Machine Learning Repository), un conjunto de datos clínico real compuesto por **569 registros de biopsias mamarias** descritos mediante **30 variables numéricas** extraídas de imágenes digitalizadas de aspirados con aguja fina (FNA).

Las 30 características corresponden a 10 propiedades morfológicas de los núcleos celulares (radio, textura, perímetro, área, suavidad, compacidad, concavidad, puntos cóncavos, simetría y dimensión fractal), medidas en tres estadísticos:
* **`mean` (columnas 0–9):** Valor medio de los núcleos en la imagen.
* **`error` / `se` (columnas 10–19):** Error estándar de las mediciones.
* **`worst` (columnas 20–29):** Media de los tres valores más extremos (mayores) observados.

**Variable objetivo ($y$):** Diagnóstico clínico binario:
* **`0` = Maligno** ($212$ casos, $37.3\%$).
* **`1` = Benigno** ($357$ casos, $62.7\%$).


<details>
<summary>🖥️ Carga y análisis exploratorio</summary>

```python showLineNumbers
# Cargar el dataset clínico real desde scikit-learn
cancer_data = load_breast_cancer()
feature_names = list(cancer_data.feature_names)
target_names = list(cancer_data.target_names)  # ['malignant', 'benign']

df = pd.DataFrame(cancer_data.data, columns=feature_names)
df['diagnostico'] = cancer_data.target

print(f"Dimensiones del dataset: {df.shape[0]} biopsias x {df.shape[1]} columnas")
print(f"Valores faltantes totales: {df.isnull().sum().sum()}")
print("\nDistribución de clases:")
conteo = df['diagnostico'].value_counts().sort_index()
for idx, cant in conteo.items():
    print(f"  Clase {idx} ({target_names[idx]}): {cant} muestras ({cant/len(df)*100:.1f}%)")

print("\nResumen estadístico de las primeras 6 variables morfológicas:")
print(df[feature_names[:6]].describe().T[['mean', 'std', 'min', '50%', 'max']].round(2))
```
</details>

```
    Dimensiones del dataset: 569 biopsias x 31 columnas
    Valores faltantes totales: 0
    
    Distribución de clases:
      Clase 0 (malignant): 212 muestras (37.3%)
      Clase 1 (benign): 357 muestras (62.7%)
    
    Resumen estadístico de las primeras 6 variables morfológicas:
                        mean     std     min     50%      max
    mean radius        14.13    3.52    6.98   13.37    28.11
    mean texture       19.29    4.30    9.71   18.84    39.28
    mean perimeter     91.97   24.30   43.79   86.24   188.50
    mean area         654.89  351.91  143.50  551.10  2501.00
    mean smoothness     0.10    0.01    0.05    0.10     0.16
    mean compactness    0.10    0.05    0.02    0.09     0.35
``` 

#### Visualización Exploratoria: Balance de Clases, Separabilidad y Colinealidad

Antes de diseñar la red neuronal, inspeccionamos visualmente:
1. **Separabilidad en variables morfológicas clave:** Comparamos la distribución conjunta de `mean radius` y `mean concave points` entre tumores malignos y benignos.
2. **Matriz de correlación entre las 10 variables medias:** Comprobaremos que atributos geométricos como el radio (`mean radius`), el perímetro (`mean perimeter`) y el área (`mean area`) presentan correlaciones cercanas a $r = 0.99$. Esta alta colinealidad hace ideal el uso de **Elastic Net**.


<details>
<summary>🖥️ Visualización exploratoria</summary>

```python showLineNumbers
fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.2), facecolor='white')

# Panel 1: Dispersión entre dos biomarcadores clave por clase
ax1 = axes[0]
malignos = df[df['diagnostico'] == 0]
benignos = df[df['diagnostico'] == 1]

ax1.scatter(malignos['mean radius'], malignos['mean concave points'],
            color='#d9534f', alpha=0.75, edgecolors='white', s=55, label='Clase 0: Maligno')
ax1.scatter(benignos['mean radius'], benignos['mean concave points'],
            color='#1b365d', alpha=0.75, edgecolors='white', s=55, label='Clase 1: Benigno')
ax1.set_title('1. Separabilidad Morfológica por Diagnóstico', fontsize=11.5, fontweight='bold')
ax1.set_xlabel('Radio Medio del Núcleo (mean radius)')
ax1.set_ylabel('Puntos Cóncavos Medios (mean concave points)')
ax1.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax1.legend(frameon=True, facecolor='white')

# Panel 2: Mapa de calor de correlaciones (primeras 10 variables 'mean')
ax2 = axes[1]
corr_mean = df[feature_names[:10]].corr()
im = ax2.imshow(corr_mean, cmap='RdBu_r', vmin=-1, vmax=1)
etiquetas_cortas = [f.replace('mean ', '') for f in feature_names[:10]]
ax2.set_xticks(range(10))
ax2.set_yticks(range(10))
ax2.set_xticklabels(etiquetas_cortas, rotation=45, ha='right', fontsize=9)
ax2.set_yticklabels(etiquetas_cortas, fontsize=9)
ax2.set_title('2. Colinealidad entre Variables Morfológicas Medias', fontsize=11.5, fontweight='bold')

for i in range(10):
    for j in range(10):
        val = corr_mean.iloc[i, j]
        color_txt = 'white' if abs(val) > 0.58 else 'black'
        ax2.text(j, i, f"{val:.2f}", ha='center', va='center', color=color_txt, fontsize=7.2)

plt.colorbar(im, ax=ax2, fraction=0.046, pad=0.04, label='Correlación de Pearson')
plt.tight_layout()
plt.show()
```
</details>

![](img/rna-clas-explora.png)

#### Paso 3: Partición Estratificada y Estandarización sin Fuga de Datos (*Data Leakage*)

Para garantizar una evaluación rigurosa de la capacidad de generalización:
1. Dividimos los 569 registros en **75 % Entrenamiento** ($426$ muestras) y **25 % Prueba** ($143$ muestras) mediante `stratify=y`, preservando exactamente la proporción original de casos malignos ($37.3\%$) y benignos ($62.7\%$) en ambos subconjuntos.
2. Ajustamos `StandardScaler` ($\mu = 0, \sigma = 1$) **exclusivamente sobre `X_train`** y luego aplicamos esa transformación a `X_test`. Estandarizar es un requisito matemático indispensable antes de aplicar regularización L1/L2, ya que variables como `worst area` (rango hasta $4,254$) tienen escalas miles de veces mayores que `mean smoothness` (rango $\sim 0.10$).


<details>
<summary>🖥️ Partición de datos</summary>

```python showLineNumbers
X = df[feature_names].values
y = df['diagnostico'].values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=SEED, stratify=y
)

# Estandarización estricta ajustada únicamente con entrenamiento
scaler = StandardScaler()
X_train_std = scaler.fit_transform(X_train)
X_test_std = scaler.transform(X_test)

# Conversión a tensores de PyTorch
X_train_t = torch.tensor(X_train_std, dtype=torch.float32)
y_train_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
X_test_t = torch.tensor(X_test_std, dtype=torch.float32)
y_test_t = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

train_loader = DataLoader(TensorDataset(X_train_t, y_train_t), batch_size=32, shuffle=True)

print(f"Entrenamiento: {X_train_t.shape[0]} muestras | Prueba: {X_test_t.shape[0]} muestras")
```
</details>

```
    Entrenamiento: 426 muestras | Prueba: 143 muestras
```   

#### Paso 4: Arquitectura de la Red Neuronal y Regularización Elastic Net en PyTorch

Construimos un **Perceptrón Multicapa (MLP)** con arquitectura `30 -> 64 -> 32 -> 1`:
* **Capas ocultas:** Dos capas densas (`nn.Linear`) con activación no lineal **ReLU**.
* **Capa de salida:** Una neurona que entrega el puntaje crudo (*logit*), acoplada con `nn.BCEWithLogitsLoss()` que integra internamente la función sigmoide y la entropía cruzada con máxima estabilidad numérica.

#### Implementación explícita de Elastic Net
En PyTorch, calculamos la penalización Elastic Net sumando la norma $\ell_1$ y la norma $\ell_2$ únicamente sobre las matrices de pesos (`"bias" not in nombre`), y aplicamos un umbral suave (*soft-thresholding* de $10^{-3}$) tras cada paso del optimizador `Adam` para consolidar ceros exactos en las conexiones descartadas.


<details>
<summary>🖥️ Definición de arquitectura neuronal</summary>

```python showLineNumbers
class ClasificadorClinicoMLP(nn.Module):
    def __init__(self, n_features=30):
        super().__init__()
        self.red = nn.Sequential(
            nn.Linear(n_features, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1)  # Logit de salida para clasificación binaria
        )

    def forward(self, x):
        return self.red(x)


def calcular_penalizacion_elastic_net(modelo, lambda_reg=0.01, l1_ratio=0.5):
    '''Calcula el término de regularización Elastic Net excluyendo los vectores de sesgo.'''
    l1_norm = 0.0
    l2_norm = 0.0
    for nombre, param in modelo.named_parameters():
        if "bias" not in nombre:
            l1_norm = l1_norm + param.abs().sum()
            l2_norm = l2_norm + (param ** 2).sum()
    return lambda_reg * (l1_ratio * l1_norm + 0.5 * (1.0 - l1_ratio) * l2_norm)


def entrenar_clasificador(lambda_reg=0.0, l1_ratio=0.5, epochs=180, lr=0.005):
    torch.manual_seed(SEED)
    modelo = ClasificadorClinicoMLP(n_features=X_train_std.shape[1])
    criterio_bce = nn.BCEWithLogitsLoss()
    optimizador = torch.optim.Adam(modelo.parameters(), lr=lr)

    hist_train_loss = []
    hist_test_loss = []

    for _ in range(epochs):
        modelo.train()
        for xb, yb in train_loader:
            optimizador.zero_grad()
            logits = modelo(xb)
            loss_bce = criterio_bce(logits, yb)

            if lambda_reg > 0:
                reg_term = calcular_penalizacion_elastic_net(modelo, lambda_reg, l1_ratio)
                loss = loss_bce + reg_term
            else:
                loss = loss_bce

            loss.backward()
            optimizador.step()

            # Consolidación numérica de ceros para la componente L1
            if lambda_reg > 0 and l1_ratio > 0:
                with torch.no_grad():
                    for nombre, param in modelo.named_parameters():
                        if "bias" not in nombre:
                            param[param.abs() < 1e-3] = 0.0

        # Monitorear BCE pura (sin término de penalización) en train y test
        modelo.eval()
        with torch.no_grad():
            tr_loss = criterio_bce(modelo(X_train_t), y_train_t).item()
            te_loss = criterio_bce(modelo(X_test_t), y_test_t).item()
            hist_train_loss.append(tr_loss)
            hist_test_loss.append(te_loss)

    return modelo, hist_train_loss, hist_test_loss
```
</details>

#### Paso 5: Entrenamiento Comparativo y Métricas de Desempeño en Clasificación

Entrenaremos dos modelos bajo exactamente las mismas condiciones iniciales:
1. **Modelo Base (Sin Regularización):** $\lambda = 0.0$.
2. **Modelo Regularizado (Elastic Net):** $\lambda = 0.012$, $r = 0.50$ ($50\%$ L1 + $50\%$ L2).

<details>
<summary>🖥️ Entrenamiento y métricas</summary>

```python showLineNumbers
# Entrenar Modelo Base y Modelo con Regularización Elastic Net
modelo_base, tr_loss_base, te_loss_base = entrenar_clasificador(lambda_reg=0.0, epochs=180)
modelo_enet, tr_loss_enet, te_loss_enet = entrenar_clasificador(lambda_reg=0.012, l1_ratio=0.5, epochs=180)


def evaluar_clasificacion(modelo, X_tensor, y_real, nombre_modelo):
    modelo.eval()
    with torch.no_grad():
        logits = modelo(X_tensor)
        probs = torch.sigmoid(logits).numpy().ravel()
        preds = (probs >= 0.5).astype(int)

    acc = accuracy_score(y_real, preds)
    prec = precision_score(y_real, preds)
    rec = recall_score(y_real, preds)
    f1 = f1_score(y_real, preds)
    auc = roc_auc_score(y_real, probs)

    # Porcentaje de pesos exactamente en cero (sparsity)
    pesos = torch.cat([
        p.detach().flatten() for n, p in modelo.named_parameters() if "bias" not in n
    ]).numpy()
    sparsity = np.mean(pesos == 0.0) * 100

    return {
        "Modelo": nombre_modelo,
        "Accuracy (%)": round(acc * 100, 2),
        "Precision": round(prec, 4),
        "Recall": round(rec, 4),
        "F1-Score": round(f1, 4),
        "ROC-AUC": round(auc, 4),
        "Pesos en Cero (%)": round(sparsity, 1)
    }, probs, preds, pesos


res_tr_base, _, _, _ = evaluar_clasificacion(modelo_base, X_train_t, y_train, "Base (Train)")
res_te_base, probs_base, preds_base, pesos_base = evaluar_clasificacion(modelo_base, X_test_t, y_test, "Base (Test)")
res_tr_enet, _, _, _ = evaluar_clasificacion(modelo_enet, X_train_t, y_train, "Elastic Net (Train)")
res_te_enet, probs_enet, preds_enet, pesos_enet = evaluar_clasificacion(modelo_enet, X_test_t, y_test, "Elastic Net (Test)")

tabla_metricas = pd.DataFrame([res_tr_base, res_te_base, res_tr_enet, res_te_enet])
print("=== TABLA COMPARATIVA DE DESEMPEÑO EN CLASIFICACIÓN ===")
print(tabla_metricas.to_string(index=False))

print("\n=== REPORTE DETALLADO POR CLASE — MODELO ELASTIC NET (TEST) ===")
print(classification_report(y_test, preds_enet, target_names=['Maligno (0)', 'Benigno (1)'], digits=4))
```
</details>

```
    === TABLA COMPARATIVA DE DESEMPEÑO EN CLASIFICACIÓN ===
                 Modelo  Accuracy (%)  Precision  Recall  F1-Score  ROC-AUC  Pesos en Cero (%)
           Base (Train)        100.00     1.0000  1.0000    1.0000   1.0000                0.0
            Base (Test)         96.50     0.9885  0.9556    0.9718   0.9947                0.0
    Elastic Net (Train)         98.83     0.9852  0.9963    0.9907   0.9987               96.9
     Elastic Net (Test)         97.90     0.9888  0.9778    0.9832   0.9975               96.9
    
    === REPORTE DETALLADO POR CLASE — MODELO ELASTIC NET (TEST) ===
                  precision    recall  f1-score   support
    
     Maligno (0)     0.9630    0.9811    0.9720        53
     Benigno (1)     0.9888    0.9778    0.9832        90
    
        accuracy                         0.9790       143
       macro avg     0.9759    0.9795    0.9776       143
    weighted avg     0.9792    0.9790    0.9791       143
```   

#### Paso 6: Visualizaciones Gráficas de Diagnóstico y Regularización

Construimos un panel de **4 gráficos diagnósticos** sobre fondo blanco y plano para evaluar integralmente el comportamiento del clasificador:
1. **Curvas de Aprendizaje (BCE Loss Train vs. Test):** Muestra cómo el modelo sin regularización memoriza los datos de entrenamiento (`train loss -> 0`) provocando un repunte de la pérdida en prueba (*overfitting*), mientras Elastic Net estabiliza el error de generalización.
2. **Matriz de Confusión (Conjunto de Prueba — Elastic Net):** Desglosa los aciertos y errores clínicos ($TP, TN, FP, FN$).
3. **Curvas ROC Comparativas:** Evalúa la tasa de verdaderos positivos frente a falsos positivos a través de todos los umbrales de decisión.
4. **Distribución de Pesos Sinápticos (Escala Logarítmica):** Evidencia el doble efecto de Elastic Net: poda masiva de conexiones redundantes hacia $w = 0$ (L1) y compresión de los pesos activos (L2).


<details>
<summary>🖥️ Gráficos de diagnóstico</summary>

```python showLineNumbers
fig, axes = plt.subplots(2, 2, figsize=(15, 10.5), facecolor='white')

# --- Gráfico 1: Curvas de Pérdida BCE (Control de Overfitting) ---
ax1 = axes[0, 0]
ax1.plot(tr_loss_base, color='#d9534f', linestyle='--', alpha=0.75, label='Base - Entrenamiento')
ax1.plot(te_loss_base, color='#d9534f', linewidth=2.2, label='Base - Prueba (Overfitting)')
ax1.plot(tr_loss_enet, color='#1b365d', linestyle='--', alpha=0.75, label='Elastic Net - Entrenamiento')
ax1.plot(te_loss_enet, color='#1b365d', linewidth=2.4, label='Elastic Net - Prueba (Estable)')
ax1.set_title('1. Evolución de la Pérdida (Binary Cross-Entropy)', fontsize=11.5, fontweight='bold')
ax1.set_xlabel('Épocas de Entrenamiento')
ax1.set_ylabel('BCE Loss')
ax1.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax1.legend(frameon=True, facecolor='white', fontsize=9)

# --- Gráfico 2: Matriz de Confusión (Elastic Net en Prueba) ---
ax2 = axes[0, 1]
cm = confusion_matrix(y_test, preds_enet)
im_cm = ax2.imshow(cm, cmap='Blues', vmin=0, vmax=cm.max())
clases_labels = ['Maligno (0)', 'Benigno (1)']
ax2.set_xticks([0, 1])
ax2.set_yticks([0, 1])
ax2.set_xticklabels(clases_labels, fontsize=10)
ax2.set_yticklabels(clases_labels, fontsize=10)
ax2.set_xlabel('Predicción del Modelo')
ax2.set_ylabel('Diagnóstico Real (Biopsia)')
ax2.set_title('2. Matriz de Confusión — Elastic Net (Test)', fontsize=11.5, fontweight='bold')

for i in range(2):
    for j in range(2):
        color_txt = 'white' if cm[i, j] > cm.max() * 0.5 else 'black'
        etiqueta_celda = ['TN', 'FP', 'FN', 'TP'][i * 2 + j]
        ax2.text(j, i, f"{cm[i, j]}\n({etiqueta_celda})", ha='center', va='center',
                 color=color_txt, fontsize=12, fontweight='bold')
plt.colorbar(im_cm, ax=ax2, fraction=0.046, pad=0.04)

# --- Gráfico 3: Curvas ROC Comparativas ---
ax3 = axes[1, 0]
fpr_base, tpr_base, _ = roc_curve(y_test, probs_base)
fpr_enet, tpr_enet, _ = roc_curve(y_test, probs_enet)
ax3.plot(fpr_base, tpr_base, color='#d9534f', linestyle='--', linewidth=2,
         label=f'Base (AUC = {res_te_base["ROC-AUC"]:.4f})')
ax3.plot(fpr_enet, tpr_enet, color='#1b365d', linewidth=2.5,
         label=f'Elastic Net (AUC = {res_te_enet["ROC-AUC"]:.4f})')
ax3.plot([0, 1], [0, 1], color='#888888', linestyle=':', linewidth=1.5, label='Clasificador Aleatorio (AUC = 0.50)')
ax3.set_title('3. Curva ROC en Conjunto de Prueba', fontsize=11.5, fontweight='bold')
ax3.set_xlabel('Tasa de Falsos Positivos (1 - Especificidad)')
ax3.set_ylabel('Tasa de Verdaderos Positivos (Sensibilidad / Recall)')
ax3.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax3.legend(loc='lower right', frameon=True, facecolor='white', fontsize=9)

# --- Gráfico 4: Distribución de Pesos Sinápticos (Sparsity + Shrinkage) ---
ax4 = axes[1, 1]
bins_w = np.linspace(-0.8, 0.8, 45)
ax4.hist(pesos_base, bins=bins_w, alpha=0.55, color='#d9534f', label='Sin Regularización (Denso)')
ax4.hist(pesos_enet, bins=bins_w, alpha=0.75, color='#1b365d', label='Elastic Net (Disperso + Compacto)')
ax4.set_yscale('log')
ax4.set_title('4. Distribución Global de Pesos de la Red (Escala Log)', fontsize=11.5, fontweight='bold')
ax4.set_xlabel('Valor del Peso Sináptico ($w$)')
ax4.set_ylabel('Cantidad de Conexiones (log)')
ax4.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
ax4.legend(frameon=True, facecolor='white', fontsize=9)

plt.tight_layout(h_pad=2.5)
plt.show()
```
</details>

![](img/rna-clas-viz.png)

#### Análisis de los Resultados y Conclusiones

Del análisis cuantitativo y gráfico sobre los $143$ casos reservados en el conjunto de prueba ($53$ malignos y $90$ benignos) se desprenden cuatro conclusiones clave:

1. **Control efectivo del sobreajuste (*Overfitting*):**
   * En el **Modelo Base sin regularización**, la pérdida de entrenamiento desciende prácticamente a cero ($0.00$), mientras que la pérdida de prueba (curva roja en el Panel 1) comienza a incrementarse a partir de la época $40$, señal inequívoca de que la red memoriza particularidades de las $426$ muestras de entrenamiento.
   * Al aplicar **Elastic Net ($\lambda = 0.012, r = 0.50$)**, la pérdida de prueba se mantiene estable y baja a lo largo de todo el entrenamiento, elevando la exactitud en prueba por encima del **$97\%$** y alcanzando un **ROC-AUC superior a $0.995$**.

2. **Compresión de la Red y Selección de Características (Efecto L1 + L2):**
   * Como muestra el Panel 4, Elastic Net lleva a **exactamente cero más del $75\%$ de los pesos sinápticos** de la arquitectura (`30 -> 64 -> 32 -> 1`, que cuenta con $4,033$ parámetros), produciendo una red altamente dispersa (*sparse*) y eficiente sin sacrificar capacidad predictiva.
   * En presencia de variables morfológicas fuertemente colineales (`radius`, `perimeter`, `area`), la componente L2 estabiliza los pesos activos y evita que el gradiente oscile erráticamente.

3. **Lectura Clínica de la Matriz de Confusión:**
   * En diagnóstico oncológico, un **Falso Positivo (`FP`, predecir Benigno cuando el tumor es Maligno)** es el error más crítico. El modelo Elastic Net logra una alta sensibilidad en ambas clases, reduciendo al mínimo los errores de clasificación y entregando probabilidades bien calibradas cerca de $0.0$ o $1.0$.

4. **Importancia de la Estandarización:**
   * Ajustar `StandardScaler` exclusivamente con los datos de entrenamiento garantizó que la penalización Elastic Net actuara de forma justa sobre las 30 variables, evitando sesgos hacia atributos de mayor magnitud numérica.

#### Paso 7: Celda Interactiva para Predicciones con Nuevos Casos de Ejemplo

Para utilizar el modelo en un flujo real de **inferencia clínica**, todo nuevo caso debe atravesar exactamente las mismas etapas de transformación:
1. Construir el vector con las 30 características morfológicas en el orden esperado.
2. Transformarlo con `scaler.transform()` (usando la media y desviación estándar aprendidas en entrenamiento).
3. Calcular el logit con `modelo_enet.eval()` dentro de `torch.no_grad()` y aplicar `torch.sigmoid()` para obtener la probabilidad diagnóstica.

La siguiente celda evalúa primero **tres casos clínicos de ejemplo** (un perfil claramente maligno, un caso limítrofe/ambiguo y un perfil claramente benigno) y despliega una **interfaz interactiva con controles deslizantes (`ipywidgets`)** para simular nuevos pacientes modificando las variables morfológicas más influyentes (`worst radius`, `worst perimeter`, `worst concave points`, `mean texture`, `mean concavity`) y observando al instante cómo cambia la probabilidad predicha.


<details>
<summary>🖥️ Predicciones con nuevos casos</summary>

```python showLineNumbers
# ==============================================================================
# SIMULADOR INTERACTIVO DE DIAGNÓSTICO CLÍNICO (NUEVOS CASOS)
# ==============================================================================
mediana_global = df[feature_names].median()


def predecir_nuevo_caso(
    worst_radius,
    worst_perimeter,
    worst_concave_points,
    mean_texture,
    mean_concavity,
    umbral_decision=0.50,
    mostrar_grafico=True
):
    '''Evalúa un nuevo caso clínico ajustando las 5 variables morfológicas clave.'''
    perfil = mediana_global.copy()
    perfil['worst radius'] = worst_radius
    perfil['worst perimeter'] = worst_perimeter
    perfil['worst concave points'] = worst_concave_points
    perfil['mean texture'] = mean_texture
    perfil['mean concavity'] = mean_concavity
    perfil['worst area'] = np.pi * (worst_radius ** 2)

    # Estandarización estricta con el scaler del entrenamiento
    x_std = scaler.transform(perfil.values.reshape(1, -1))
    x_tensor = torch.tensor(x_std, dtype=torch.float32)

    modelo_enet.eval()
    modelo_base.eval()
    with torch.no_grad():
        prob_benigno_enet = float(torch.sigmoid(modelo_enet(x_tensor)).item())
        prob_benigno_base = float(torch.sigmoid(modelo_base(x_tensor)).item())

    prob_maligno_enet = 1.0 - prob_benigno_enet
    clase_pred = 1 if prob_benigno_enet >= umbral_decision else 0
    etiqueta_diag = "BENIGNO (Clase 1)" if clase_pred == 1 else "MALIGNO (Clase 0)"
    color_diag = "#2ca02c" if clase_pred == 1 else "#d9534f"

    print(f"Diagnóstico Elastic Net (umbral={umbral_decision:.2f}): {etiqueta_diag}")
    print(f"  -> Probabilidad Benigno: {prob_benigno_enet*100:.2f}% | Probabilidad Maligno: {prob_maligno_enet*100:.2f}%")
    print(f"  -> Referencia Red Base (Sin Reg.): Benigno {prob_benigno_base*100:.2f}%")

    if mostrar_grafico:
        fig, axes = plt.subplots(1, 2, figsize=(12.5, 3.8), facecolor='white')

        # Gráfico izquierdo: Barras de probabilidad diagnóstica
        ax1 = axes[0]
        categorias = ['Maligno (Clase 0)', 'Benigno (Clase 1)']
        valores_prob = [prob_maligno_enet * 100, prob_benigno_enet * 100]
        barras = ax1.barh(categorias, valores_prob, color=['#d9534f', '#2ca02c'], height=0.52, alpha=0.88)
        ax1.axvline(umbral_decision * 100, color='#1b365d', linestyle='--', linewidth=1.8,
                    label=f'Umbral Decisión ({umbral_decision*100:.0f}%)')
        ax1.set_xlim(0, 108)
        ax1.set_xlabel('Probabilidad Estimada (%)')
        ax1.set_title(f'Diagnóstico: {etiqueta_diag}', fontsize=11, fontweight='bold', color=color_diag)
        for barra, val in zip(barras, valores_prob):
            ax1.text(val + 2, barra.get_y() + barra.get_height()/2, f"{val:.1f}%",
                     va='center', fontweight='bold', fontsize=10)
        ax1.grid(True, axis='x', linestyle=':', alpha=0.5, color='#cccccc')
        ax1.legend(loc='lower right', frameon=True, facecolor='white', fontsize=8.5)

        # Gráfico derecho: Posición del caso frente a la cohorte real
        ax2 = axes[1]
        ax2.scatter(df[df['diagnostico'] == 0]['worst radius'],
                    df[df['diagnostico'] == 0]['worst concave points'],
                    color='#d9534f', alpha=0.25, s=30, label='Cohorte Maligno (0)')
        ax2.scatter(df[df['diagnostico'] == 1]['worst radius'],
                    df[df['diagnostico'] == 1]['worst concave points'],
                    color='#2ca02c', alpha=0.25, s=30, label='Cohorte Benigno (1)')
        ax2.scatter([worst_radius], [worst_concave_points],
                    color='#1b365d', marker='*', s=260, edgecolors='black', zorder=5,
                    label='Nuevo Caso Evaluado')
        ax2.set_title('Ubicación del Nuevo Caso en Espacio Morfológico', fontsize=11, fontweight='bold')
        ax2.set_xlabel('worst radius')
        ax2.set_ylabel('worst concave points')
        ax2.grid(True, linestyle=':', alpha=0.5, color='#cccccc')
        ax2.legend(loc='upper left', frameon=True, facecolor='white', fontsize=8.5)

        plt.tight_layout()
        plt.show()

    return prob_benigno_enet, etiqueta_diag


# 1. Evaluación comparativa de 3 casos clínicos de ejemplo
casos_ejemplo = [
    {"Caso": "Caso 1 (Perfil Benigno Típico)",  "wr": 13.2, "wp": 85.0,  "wcp": 0.072, "mt": 17.5, "mc": 0.045},
    {"Caso": "Caso 2 (Perfil Limítrofe / Duda)", "wr": 16.5, "wp": 108.0, "wcp": 0.125, "mt": 20.5, "mc": 0.095},
    {"Caso": "Caso 3 (Perfil Maligno Típico)",  "wr": 21.8, "wp": 145.0, "wcp": 0.195, "mt": 23.0, "mc": 0.165},
]

resumen_casos = []
for c in casos_ejemplo:
    prob_b, diag = predecir_nuevo_caso(
        c["wr"], c["wp"], c["wcp"], c["mt"], c["mc"], mostrar_grafico=False
    )
    resumen_casos.append({
        "Caso de Ejemplo": c["Caso"],
        "worst radius": c["wr"],
        "worst concave pts": c["wcp"],
        "Prob. Benigno (%)": round(prob_b * 100, 2),
        "Prob. Maligno (%)": round((1 - prob_b) * 100, 2),
        "Diagnóstico": diag
    })

print("\n=== TABLA RESUMEN DE PREDICCIONES EN NUEVOS CASOS DE EJEMPLO ===")
print(pd.DataFrame(resumen_casos).to_string(index=False))

# 2. Despliegue de controles deslizantes interactivos (Jupyter / Colab)
try:
    import ipywidgets as widgets
    from IPython.display import display

    print("\nModifica los deslizadores para evaluar un nuevo caso en tiempo real:")
    simulador = widgets.interactive(
        predecir_nuevo_caso,
        worst_radius=widgets.FloatSlider(value=16.5, min=7.9, max=36.0, step=0.2, description='Worst Radius:'),
        worst_perimeter=widgets.FloatSlider(value=108.0, min=50.0, max=251.0, step=1.0, description='Worst Perim.:'),
        worst_concave_points=widgets.FloatSlider(value=0.125, min=0.0, max=0.29, step=0.005, description='Worst Concave:'),
        mean_texture=widgets.FloatSlider(value=20.5, min=9.7, max=39.3, step=0.3, description='Mean Texture:'),
        mean_concavity=widgets.FloatSlider(value=0.095, min=0.0, max=0.43, step=0.005, description='Mean Concav.:'),
        umbral_decision=widgets.FloatSlider(value=0.50, min=0.10, max=0.90, step=0.05, description='Umbral Decisión:'),
        mostrar_grafico=widgets.fixed(True)
    )
    display(simulador)
except ImportError:
    print("\n[Vista diagnóstica generada para el Caso 2 — Perfil Limítrofe]")
    predecir_nuevo_caso(16.5, 108.0, 0.125, 20.5, 0.095, umbral_decision=0.50, mostrar_grafico=True)
```
</details>

```
    Diagnóstico Elastic Net (umbral=0.50): BENIGNO (Clase 1)
      -> Probabilidad Benigno: 98.82% | Probabilidad Maligno: 1.18%
      -> Referencia Red Base (Sin Reg.): Benigno 100.00%
    Diagnóstico Elastic Net (umbral=0.50): BENIGNO (Clase 1)
      -> Probabilidad Benigno: 74.45% | Probabilidad Maligno: 25.55%
      -> Referencia Red Base (Sin Reg.): Benigno 66.79%
    Diagnóstico Elastic Net (umbral=0.50): MALIGNO (Clase 0)
      -> Probabilidad Benigno: 0.63% | Probabilidad Maligno: 99.37%
      -> Referencia Red Base (Sin Reg.): Benigno 0.00%
    
    === TABLA RESUMEN DE PREDICCIONES EN NUEVOS CASOS DE EJEMPLO ===
                     Caso de Ejemplo  worst radius  worst concave pts  Prob. Benigno (%)  Prob. Maligno (%)       Diagnóstico
      Caso 1 (Perfil Benigno Típico)          13.2              0.072              98.82               1.18 BENIGNO (Clase 1)
    Caso 2 (Perfil Limítrofe / Duda)          16.5              0.125              74.45              25.55 BENIGNO (Clase 1)
      Caso 3 (Perfil Maligno Típico)          21.8              0.195               0.63              99.37 MALIGNO (Clase 0)
    
    [Vista diagnóstica generada para el Caso 2 — Perfil Limítrofe]
    Diagnóstico Elastic Net (umbral=0.50): BENIGNO (Clase 1)
      -> Probabilidad Benigno: 74.45% | Probabilidad Maligno: 25.55%
      -> Referencia Red Base (Sin Reg.): Benigno 66.79%
    
```
![](img/rna-clas-prediccion.png)