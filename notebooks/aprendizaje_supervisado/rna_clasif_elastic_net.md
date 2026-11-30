## Análisis de Clasificación con Redes Neuronales y Regularización Elastic Net



Imagina que un patólogo analiza una biopsia celular al microscopio y mide el tamaño, el contorno y la textura de los núcleos celulares para determinar si un tumor es **Maligno (0)** o **Benigno (1)**. A diferencia de un problema de regresión —donde predecimos una cantidad continua—, en **clasificación binaria** buscamos asignar cada observación a una de dos categorías mutuamente excluyentes.

Una **red neuronal para clasificación** actúa como un sistema de procesamiento en capas que recibe las mediciones morfológicas del tejido, combina sus relaciones no lineales en capas ocultas y entrega en su salida la **probabilidad** de que la muestra pertenezca a la clase positiva.

### ¿Por qué aplicar regularización Elastic Net en clasificación?
En conjuntos de datos médicos con decenas de variables (como el radio, el perímetro y el área de una célula), muchas características están **fuertemente correlacionadas** entre sí. Si entrenamos una red neuronal con miles de parámetros sin restricciones, tenderá a **memorizar el ruido** de los pacientes de entrenamiento (*sobreajuste* u *overfitting*).

La **regularización Elastic Net** combina dos mecanismos complementarios durante el aprendizaje:
1. **Penalización L1 (Lasso):** Empuja a **exactamente cero** los pesos de las conexiones redundantes o poco informativas, simplificando la arquitectura (*sparsity*).
2. **Penalización L2 (Ridge):** Contrae suavemente los pesos activos y distribuye de manera equilibrada la importancia entre variables altamente correlacionadas.



#### Paso 1: Configuración del Entorno e Importación de Librerías

Importamos las librerías científicas necesarias para manipulación tabular (`numpy`, `pandas`), visualización (`matplotlib`), preprocesamiento y métricas de clasificación (`scikit-learn`), y construcción de redes neuronales (`torch`). Fijamos además una semilla aleatoria (`SEED = 42`) para asegurar la reproducibilidad total de los resultados.


```python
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

    PyTorch versión: 2.2.2+cu121
    Entorno configurado correctamente.
    

#### Paso 2: Carga y Análisis Exploratorio de Datos (Dataset Real)

Utilizaremos el **Breast Cancer Wisconsin (Diagnostic) Dataset** (Street et al., 1993 / UCI Machine Learning Repository), un conjunto de datos clínico real compuesto por **569 registros de biopsias mamarias** descritos mediante **30 variables numéricas** extraídas de imágenes digitalizadas de aspirados con aguja fina (FNA).

Las 30 características corresponden a 10 propiedades morfológicas de los núcleos celulares (radio, textura, perímetro, área, suavidad, compacidad, concavidad, puntos cóncavos, simetría y dimensión fractal), medidas en tres estadísticos:
* **`mean` (columnas 0–9):** Valor medio de los núcleos en la imagen.
* **`error` / `se` (columnas 10–19):** Error estándar de las mediciones.
* **`worst` (columnas 20–29):** Media de los tres valores más extremos (mayores) observados.

**Variable objetivo ($y$):** Diagnóstico clínico binario:
* **`0` = Maligno** ($212$ casos, $37.3\%$).
* **`1` = Benigno** ($357$ casos, $62.7\%$).


```python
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


```python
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

### Paso 3: Partición Estratificada y Estandarización sin Fuga de Datos (*Data Leakage*)

Para garantizar una evaluación rigurosa de la capacidad de generalización:
1. Dividimos los 569 registros en **75 % Entrenamiento** ($426$ muestras) y **25 % Prueba** ($143$ muestras) mediante `stratify=y`, preservando exactamente la proporción original de casos malignos ($37.3\%$) y benignos ($62.7\%$) en ambos subconjuntos.
2. Ajustamos `StandardScaler` ($\mu = 0, \sigma = 1$) **exclusivamente sobre `X_train`** y luego aplicamos esa transformación a `X_test`. Estandarizar es un requisito matemático indispensable antes de aplicar regularización L1/L2, ya que variables como `worst area` (rango hasta $4,254$) tienen escalas miles de veces mayores que `mean smoothness` (rango $\sim 0.10$).


```python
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

    Entrenamiento: 426 muestras | Prueba: 143 muestras
    

#### Paso 4: Arquitectura de la Red Neuronal y Regularización Elastic Net en PyTorch

Construimos un **Perceptrón Multicapa (MLP)** con arquitectura `30 -> 64 -> 32 -> 1`:
* **Capas ocultas:** Dos capas densas (`nn.Linear`) con activación no lineal **ReLU**.
* **Capa de salida:** Una neurona que entrega el puntaje crudo (*logit*), acoplada con `nn.BCEWithLogitsLoss()` que integra internamente la función sigmoide y la entropía cruzada con máxima estabilidad numérica.

#### Implementación explícita de Elastic Net
En PyTorch, calculamos la penalización Elastic Net sumando la norma $\ell_1$ y la norma $\ell_2$ únicamente sobre las matrices de pesos (`"bias" not in nombre`), y aplicamos un umbral suave (*soft-thresholding* de $10^{-3}$) tras cada paso del optimizador `Adam` para consolidar ceros exactos en las conexiones descartadas.


```python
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

#### Paso 5: Entrenamiento Comparativo y Métricas de Desempeño en Clasificación

Entrenaremos dos modelos bajo exactamente las mismas condiciones iniciales:
1. **Modelo Base (Sin Regularización):** $\lambda = 0.0$.
2. **Modelo Regularizado (Elastic Net):** $\lambda = 0.012$, $r = 0.50$ ($50\%$ L1 + $50\%$ L2).

#### Definición de las Métricas de Desempeño en Clasificación
A partir de los conteos de Verdaderos Positivos ($TP$), Verdaderos Negativos ($TN$), Falsos Positivos ($FP$) y Falsos Negativos ($FN$), evaluamos:

* **Accuracy (Exactitud):** $\frac{TP + TN}{TP + TN + FP + FN}$. Proporción global de diagnósticos correctos.
* **Precision (Precisión):** $\frac{TP}{TP + FP}$. Confiabilidad del modelo cuando predice la clase positiva.
* **Recall (Sensibilidad):** $\frac{TP}{TP + FN}$. Capacidad para detectar correctamente todos los casos reales de una clase.
* **F1-Score:** $2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$. Media armónica que equilibra precisión y sensibilidad.
* **ROC-AUC:** Área bajo la curva *Receiver Operating Characteristic*; mide la capacidad discriminativa del modelo a través de todos los umbrales posibles de probabilidad ($\text{AUC} = 1.0$ indica separación perfecta).


```python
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
    
    

#### Paso 6: Visualizaciones Gráficas de Diagnóstico y Regularización

Construimos un panel de **4 gráficos diagnósticos** sobre fondo blanco y plano para evaluar integralmente el comportamiento del clasificador:
1. **Curvas de Aprendizaje (BCE Loss Train vs. Test):** Muestra cómo el modelo sin regularización memoriza los datos de entrenamiento (`train loss -> 0`) provocando un repunte de la pérdida en prueba (*overfitting*), mientras Elastic Net estabiliza el error de generalización.
2. **Matriz de Confusión (Conjunto de Prueba — Elastic Net):** Desglosa los aciertos y errores clínicos ($TP, TN, FP, FN$).
3. **Curvas ROC Comparativas:** Evalúa la tasa de verdaderos positivos frente a falsos positivos a través de todos los umbrales de decisión.
4. **Distribución de Pesos Sinápticos (Escala Logarítmica):** Evidencia el doble efecto de Elastic Net: poda masiva de conexiones redundantes hacia $w = 0$ (L1) y compresión de los pesos activos (L2).


```python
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

#### Análisis Crítico de los Resultados y Conclusiones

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


```python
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
![](img)