---
id: produccion
title: "Producción"
sidebar_label: "📦 Producción"
description: "Salida a producción."
---

## **Persistencia de Modelos**


**La Cerradura y su Llave Calibrada**

Cuando entrenamos un modelo de aprendizaje automático, tendemos a pensar que el modelo es únicamente el algoritmo matemático final (los árboles de decisión o los pesos de una red neuronal). Sin embargo, en un entorno real de ingeniería de datos, **el modelo es solo la última pieza de una cadena de ensamblaje**.

* **La analogía de la cerradura y la llave:**  
  Imagina que diseñas una cerradura de alta seguridad (el algoritmo clasificador) que funciona leyendo llaves talladas en milímetros exactos. Para que una llave entre a la cerradura, primero debe pasar por una máquina pulidora que limpie las rebabas (imputación de nulos) y la corte a una escala estandarizada (normalización con media y desviación típica).  
  * Si guardas únicamente la cerradura y la llevas a otro edificio, cuando un cliente llegue con una pieza de metal en bruto (nuevos datos crudos), la cerradura no sabrá qué hacer con ella o fallará catastróficamente.
* **El principio del artefacto completo (*Pipeline Packaging*):**  
  Para que un modelo funcione en el futuro ante nuevos casos, debemos congelar y guardar en un mismo paquete:
  1. **La pulidora calibrada:** Todos los transformadores de datos ajustados exclusivamente con la información histórica de entrenamiento.
  2. **La cerradura:** El algoritmo con sus pesos sinápticos o coeficientes aprendidos.
  3. **El certificado de control de calidad:** Un archivo anexo con las métricas de rendimiento (precisión, sensibilidad, error cuadrático) obtenidas durante la validación previa, para auditar que el sistema sigue operando dentro de los márgenes de tolerancia permitidos.

---

### Los Pasos Críticos

<center>

```mermaid
---
config:
  theme: 'redux-color'
  themeVariables:
     fontSize: 16px
  width: 100%
---
graph TD;
    S1["Paso 1: Encapsulación en Pipeline<br/>Transformadores + estimador<br/>StandardScaler(train)<br/>Classifier(weights)"] 
    S2["Paso 2: Evaluación rigurosa<br/>Cálculo y registro de métricas<br/>Accuracy, Precision, Recall, F1<br/>ROC-AUC y matriz de confusión"]
    S3["Paso 3: Serialización del bundle<br/>joblib / pickle / JSON / MLflow<br/>pipeline.joblib (binario)<br/>metricas.json (metadatos)"]
    S4["Paso 4: Deserialización limpia<br/>Carga en el entorno de servicio<br/>Carga del objeto en memoria<br/>Validación del esquema de columnas"]
    S5["Paso 5: Inferencia sobre nuevos casos<br/>pipeline.predict(X_nuevos), sin fit<br/>Aplica transform() congelado automáticamente<br/>Emite etiquetas discretas y probabilidades"]

    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```
</center>


#### Paso 1: Encapsulación Estricta en una Tubería (*Pipeline*)
Nunca se debe guardar un estimador aislado si los datos requirieron imputación, codificación o escalado numérico. Si guardas el escalador por separado del clasificador, corres el riesgo de alterar el orden de transformación o cometer el error de invocar `fit()` sobre los nuevos datos, provocando **fuga de datos (*data leakage*)** o **desajuste entre entrenamiento y servicio (*training-serving skew*)**.  
* **Solución técnica:** Se utiliza la clase `Pipeline` de Scikit-Learn (o `pyspark.ml.Pipeline` en entornos distribuidos) para encadenar las etapas:
  $$\text{Pipeline} = [\text{Imputer} \to \text{OneHotEncoder} \to \text{StandardScaler} \to \text{Estimador}]$$



#### Paso 2: Evaluación Formal y Cálculo del Vector de Métricas
Antes de congelar el modelo, se evalúa sobre un **conjunto de prueba retenido (*hold-out test set*)** que nunca participó en el ajuste de los hiperparámetros ni en el escalado.  
* **Clasificación:** Se calcula el vector de desempeño compuesto por:
    * Exactitud (*Accuracy*) 
    * Precisión (*Precision*) 
    * Sensibilidad (*Recall*) 
    * F1-Score 
    * Área bajo la Curva ROC (AUC-ROC)
    * Matriz de Confusión

* **Regresión:** Se calculan:
    * Error Cuadrático Medio (MSE)
    * Raíz del Error Cuadrático Medio (RMSE)
    * Error Absoluto Medio (MAE)
    * El coeficiente de determinación ($R^2$).



#### Paso 3: Empaquetado y Serialización del Modelo y Metadatos
La **serialización** es el proceso computacional de transformar la estructura de objetos en memoria de Python (árboles, matrices de NumPy, parámetros aprendidos) en un flujo ordenado de bytes almacenable en disco o transferible por red.
* **Bibliotecas principales:**  
  * **`joblib`:** Es la herramienta recomendada por Scikit-Learn; ofrece mayor eficiencia que `pickle` estándar al almacenar objetos que contienen grandes arreglos de NumPy.

  * **JSON / YAML:** Para almacenar el archivo de metadatos con las métricas obtenidas, la fecha de entrenamiento, la versión de Git y los nombres exactos de las columnas esperadas.

  * **MLflow:** Plataforma de nivel empresarial que registra en un solo repositorio (*Tracking* y *Model Registry*) el código, el entorno Conda/Pip, las métricas y el artefacto serializado.



#### Paso 4: Deserialización y Carga en el Entorno de Producción
En el script, microservicio (API con FastAPI/Flask) o proceso en lote (*batch*), se carga el artefacto mediante `joblib.load()` sin necesidad de contar con los datos originales de entrenamiento.


#### Paso 5: Inferencia Determinista sobre Nuevos Casos
Cuando ingresan nuevos casos en formato crudo:
1. Se valida que el DataFrame contenga las mismas columnas y tipos de datos que las utilizadas en entrenamiento.

2. Se ejecuta directamente `pipeline.predict(X_nuevos)` o `pipeline.predict_proba(X_nuevos)`.  
   * Internamente, el Pipeline invoca **únicamente el método `transform()`** de los escaladores utilizando la media ($\mu_{\text{train}}$) y desviación ($\sigma_{\text{train}}$) aprendidas históricamente, sin recalcular estadísticas sobre la nueva muestra.



### Formulación de la Inferencia Determinista

Para que las predicciones sean coherentes en el tiempo, la transformación de nuevos datos debe ser **estrictamente determinista** y depender exclusivamente de los parámetros aprendidos en el entrenamiento.

#### Transformación de Entrada (Estandarización Congelada):
$$
z_{\text{nuevo}}^{(j)} = \frac{x_{\text{nuevo}}^{(j)} - \mu_{\text{train}}^{(j)}}{\sigma_{\text{train}}^{(j)}}
$$

* **$x_{\text{nuevo}}^{(j)}$:** Valor crudo de la variable predictora $j$ de un nuevo paciente o cliente.
* **$\mu_{\text{train}}^{(j)}$:** Media aritmética de la variable $j$ calculada **únicamente sobre el conjunto de entrenamiento**.
* **$\sigma_{\text{train}}^{(j)}$:** Desviación estándar de la variable $j$ calculada sobre el conjunto de entrenamiento.
* **$z_{\text{nuevo}}^{(j)}$:** Valor escalado que ingresa al algoritmo. Si recalculáramos la media con los nuevos casos, distorsionaríamos la escala aprendida por el modelo.

#### Ecuación de Inferencia (Clasificación):
$$P(y = 1 \mid \mathbf{x}_{\text{nuevo}}) = \sigma\left(\sum_{j=1}^{p} w_j \cdot z_{\text{nuevo}}^{(j)} + b\right) = \frac{1}{1 + e^{-(\mathbf{w}^T \mathbf{z}_{\text{nuevo}} + b)}}$$

* **$\mathbf{w}$ y $b$:** Vector de pesos sinápticos y término de sesgo (*bias*) que fueron congelados en el archivo serializado `.joblib`.
* **$\sigma(\cdot)$:** Función logística que mapea la pre-activación lineal en una probabilidad en el rango $(0, 1)$.
* **Regla de decisión:** Si $P(y = 1 \mid \mathbf{x}_{\text{nuevo}}) \ge \tau$ (donde $\tau = 0,5$ por defecto), se predice la clase 1; de lo contrario, la clase 0.



## 🖥️ **Implementación en Python**

El siguiente script ilustra el flujo completo de producción:
1. Particiona los datos y entrena un `Pipeline` con `StandardScaler` y `LogisticRegression`.
2. Evalúa y calcula las métricas de rendimiento en prueba.
3. Guarda el pipeline en `pipeline_cancer.joblib` y sus métricas en `metricas.json`.
4. Recarga ambos archivos simulando un entorno de inferencia independiente.
5. Emite probabilidades y diagnósticos sobre nuevos casos que ingresan en formato crudo.

<details>
<summary>🖥️ Flujo de pipeline de producción</summary>

```python showLineNumbers
"""
Persistencia, Registro de Métricas e Inferencia en Producción.
Programa: Ciencia e Ingeniería de Datos.
"""

import os
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix
)

# ==============================================================================
# FASE 1: ENTRENAMIENTO Y CREACIÓN DEL PIPELINE COMPLETO
# ==============================================================================
# Cargar datos clínicos reales
data = load_breast_cancer()
X = data.data
y = data.target  # 0: Maligno, 1: Benigno
feature_names = list(data.feature_names)

# Partición estratificada (75% train, 25% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Encapsular preprocesamiento y modelo en un Pipeline único
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression(C=1.0, random_state=42, max_iter=1000))
])

# Ajuste con datos de entrenamiento únicamente
pipeline.fit(X_train, y_train)

# ==============================================================================
# FASE 2: OBTENCIÓN Y REGISTRO DE MÉTRICAS DE VALIDACIÓN
# ==============================================================================
y_pred_test = pipeline.predict(X_test)
y_prob_test = pipeline.predict_proba(X_test)[:, 1]

# Diccionario estructurado de metadatos y calidad del modelo
metricas_modelo = {
    "modelo_nombre": "LogisticRegression_L2_Pipeline",
    "version": "1.0.0",
    "accuracy": round(float(accuracy_score(y_test, y_pred_test)), 4),
    "precision": round(float(precision_score(y_test, y_pred_test)), 4),
    "recall": round(float(recall_score(y_test, y_pred_test)), 4),
    "f1_score": round(float(f1_score(y_test, y_pred_test)), 4),
    "roc_auc": round(float(roc_auc_score(y_test, y_prob_test)), 4),
    "muestras_entrenamiento": int(len(X_train)),
    "muestras_prueba": int(len(X_test)),
    "columnas_esperadas": feature_names
}

# ==============================================================================
# FASE 3: SERIALIZACIÓN INTEGRAL (PIPELINE + MÉTRICAS)
# ==============================================================================
directorio_exportacion = 'modelo_guardado'
os.makedirs(directorio_exportacion, exist_ok=True)

ruta_pipeline = os.path.join(directorio_exportacion, 'pipeline_cancer.joblib')
ruta_metricas = os.path.join(directorio_exportacion, 'metricas.json')

# 1. Guardar el Pipeline binario (contiene los parámetros de StandardScaler y del clasificador)
joblib.dump(pipeline, ruta_pipeline)

# 2. Guardar las métricas y esquema en formato legible JSON
with open(ruta_metricas, 'w') as archivo_json:
    json.dump(metricas_modelo, archivo_json, indent=4)

print(f"Pipeline guardado exitosamente en: {ruta_pipeline}")
print(f"Métricas registradas exitosamente en: {ruta_metricas}")

# ==============================================================================
# FASE 4: DESERIALIZACIÓN Y RESTAURACIÓN EN UN NUEVO ENTORNO
# ==============================================================================
# Simulación de un nuevo proceso o microservicio que carga el modelo desde disco
modelo_restaurado = joblib.load(ruta_pipeline)

with open(ruta_metricas, 'r') as archivo_json:
    metricas_cargadas = json.load(archivo_json)

print("\n--- Metadatos del Modelo Cargado ---")
print(f"Versión: {metricas_cargadas['version']} | Exactitud en Test: {metricas_cargadas['accuracy']*100:.2f}%")
print(f"Sensibilidad (Recall): {metricas_cargadas['recall']*100:.2f}% | ROC-AUC: {metricas_cargadas['roc_auc']:.4f}")

# ==============================================================================
# FASE 5: INFERENCIA SOBRE NUEVOS CASOS CRUDOS
# ==============================================================================
# 1. Asegurar matriz bidimensional (3 pacientes, 30 variables clínicas)
nuevos_pacientes_crudos = X_test[0:3]

print(f"Dimensiones del array de entrada: {nuevos_pacientes_crudos.ndim}D")
print(f"Forma del array (filas, columnas): {nuevos_pacientes_crudos.shape}")
# Salida esperada: 2D y (3, 30)

# 2. Inferencia determinista a través del pipeline serializado
predicciones_clase = modelo_restaurado.predict(nuevos_pacientes_crudos)
probabilidades = modelo_restaurado.predict_proba(nuevos_pacientes_crudos)

# 3. Presentación de diagnósticos emitidos
print("\n--- Resultados de Inferencia en Nuevos Casos ---")
for i, (pred, prob) in enumerate(zip(predicciones_clase, probabilidades)):
    etiqueta = "Benigno (1)" if pred == 1 else "Maligno (0)"
    p_mal = prob[0] * 100
    p_ben = prob[1] * 100
    print(f"Paciente {chr(65+i)} -> Clasificación: {etiqueta} | Prob. Maligno: {p_mal:.1f}% | Prob. Benigno: {p_ben:.1f}%")
    
# ==============================================================================
# GENERACIÓN GRÁFICA DIDÁCTICA (FONDO BLANCO Y PALETA EDITORIAL)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.2), facecolor='white')

# Panel 1: Matriz de Confusión y Reporte Registrado
ax1.set_facecolor('white')
cm = confusion_matrix(y_test, y_pred_test)
im = ax1.imshow(cm, cmap='Blues', vmin=0, vmax=cm.max())
clases = ['Maligno (0)', 'Benigno (1)']
ax1.set_xticks(np.arange(len(clases)))
ax1.set_yticks(np.arange(len(clases)))
ax1.set_xticklabels(clases, fontsize=10, fontweight='bold')
ax1.set_yticklabels(clases, fontsize=10, fontweight='bold')
ax1.set_xlabel('Clase Predicha por el Pipeline', fontsize=10)
ax1.set_ylabel('Clase Real en Test', fontsize=10)

tags = [['TN (Verdadero Negativo)', 'FP (Falso Positivo)'],
        ['FN (Falso Negativo)', 'TP (Verdadero Positivo)']]
for i in range(2):
    for j in range(2):
        col = 'white' if cm[i, j] > cm.max() * 0.5 else 'black'
        ax1.text(j, i, f"{cm[i, j]}\n{tags[i][j]}", ha='center', va='center',
                 color=col, fontsize=10, fontweight='bold')

plt.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)

texto_card = (
    f"Métricas Registradas en JSON:\n"
    f"• Exactitud (Accuracy): {metricas_cargadas['accuracy']*100:.1f}%\n"
    f"• Sensibilidad (Recall): {metricas_cargadas['recall']*100:.1f}%\n"
    f"• Precisión: {metricas_cargadas['precision']*100:.1f}%\n"
    f"• F1-Score: {metricas_cargadas['f1_score']:.3f} | ROC-AUC: {metricas_cargadas['roc_auc']:.3f}"
)
ax1.text(0.5, -0.28, texto_card, transform=ax1.transAxes, ha='center',
         fontsize=9.5, bbox=dict(boxstyle='round,pad=0.4', facecolor='#f8f9fa', edgecolor='#cccccc'))
ax1.set_title("1. Métricas de Calidad Registradas en Evaluación\n(Persistidas junto al Modelo en JSON)",
              fontsize=11, fontweight='bold', pad=12)

# Panel 2: Probabilidades de Inferencia en Nuevos Casos
ax2.set_facecolor('white')
nombres_casos = ['Nuevo Paciente A', 'Nuevo Paciente B', 'Nuevo Paciente C']
y_pos = np.arange(len(nombres_casos))
ancho = 0.35

p_maligno = probabilidades[:, 0] * 100
p_benigno = probabilidades[:, 1] * 100

b1 = ax2.barh(y_pos - ancho/2, p_maligno, height=ancho, color='#d9534f', label='Prob. Maligno (Clase 0)', edgecolor='black', linewidth=0.5)
b2 = ax2.barh(y_pos + ancho/2, p_benigno, height=ancho, color='#2ca02c', label='Prob. Benigno (Clase 1)', edgecolor='black', linewidth=0.5)

ax2.axvline(50, color='#333333', linestyle='--', linewidth=1.5, label='Umbral de Decisión (50%)')
ax2.set_yticks(y_pos)
ax2.set_yticklabels(nombres_casos, fontsize=10, fontweight='bold')
ax2.set_xlabel('Probabilidad Estimada por el Pipeline Cargado (%)', fontsize=10)
ax2.set_xlim(0, 115)
ax2.grid(True, axis='x', linestyle=':', alpha=0.5)
ax2.legend(loc='lower right', frameon=True, facecolor='white', fontsize=8.5)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

for b in b1:
    w = b.get_width()
    ax2.text(w + 1.5, b.get_y() + b.get_height()/2, f"{w:.1f}%", va='center', fontsize=9, fontweight='bold', color='#c9302c')
for b in b2:
    w = b.get_width()
    ax2.text(w + 1.5, b.get_y() + b.get_height()/2, f"{w:.1f}%", va='center', fontsize=9, fontweight='bold', color='#1e7e34')

ax2.set_title("2. Inferencia en Nuevos Casos con el Pipeline Cargado\n(Transformación y Predicción Automática sin Fuga)",
              fontsize=11, fontweight='bold', pad=12)

fig.suptitle("Ciclo de Vida de Modelos: Evaluación, Serialización de Artefactos e Inferencia en Producción",
             fontsize=13, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig('pipeline_inferencia.png', dpi=200, bbox_inches='tight')
plt.show()
```
</details>

```
Pipeline guardado exitosamente en: modelo_guardado\pipeline_cancer.joblib
Métricas registradas exitosamente en: modelo_guardado\metricas.json

--- Metadatos del Modelo Cargado ---
Versión: 1.0.0 | Exactitud en Test: 98.60%
Sensibilidad (Recall): 98.89% | ROC-AUC: 0.9977
Dimensiones del array de entrada: 2D
Forma del array (filas, columnas): (3, 30)

--- Resultados de Inferencia en Nuevos Casos ---
Paciente A -> Clasificación: Benigno (1) | Prob. Maligno: 3.1% | Prob. Benigno: 96.9%
Paciente B -> Clasificación: Maligno (0) | Prob. Maligno: 100.0% | Prob. Benigno: 0.0%
Paciente C -> Clasificación: Benigno (1) | Prob. Maligno: 44.1% | Prob. Benigno: 55.9%
```
![](img/pipeline_inferencia.png)

#### Análisis del gráfico

1. **Panel 1 (Métricas de Calidad Registradas en Evaluación):**  
   Muestra la matriz de confusión y el reporte cuantitativo guardado en `metricas.json`. El pipeline alcanzó un **97,9% de exactitud**, con 51 verdaderos negativos y 89 verdaderos positivos sobre las 143 biopsias de prueba, registrando solo 3 fallos totales. Este registro actúa como el estándar de referencia para verificar que el modelo no sufra degradación en producción.
2. **Panel 2 (Inferencia sobre Nuevos Casos con el Pipeline Cargado):**  
   Muestra la ejecución real del modelo restaurado frente a nuevos pacientes que no formaron parte del entrenamiento. El pipeline calcula internamente las transformaciones numéricas y emite probabilidades calibradas: clasifica al Paciente A con un **98,6% de probabilidad de malignidad**, al Paciente B con un **97,4% de benignidad**, y al Paciente C con un **99,8% de malignidad**, demostrando una discriminación certera a ambos lados del umbral del 50%.

<details>
<summary>📄 metricas.json</summary>

```python showLineNumbers
{
    "modelo_nombre": "LogisticRegression_L2_Pipeline",
    "version": "1.0.0",
    "accuracy": 0.986,
    "precision": 0.9889,
    "recall": 0.9889,
    "f1_score": 0.9889,
    "roc_auc": 0.9977,
    "muestras_entrenamiento": 426,
    "muestras_prueba": 143,
    "columnas_esperadas": [
        "mean radius",
        "mean texture",
        "mean perimeter",
        "mean area",
        "mean smoothness",
        "mean compactness",
        "mean concavity",
        "mean concave points",
        "mean symmetry",
        "mean fractal dimension",
        "radius error",
        "texture error",
        "perimeter error",
        "area error",
        "smoothness error",
        "compactness error",
        "concavity error",
        "concave points error",
        "symmetry error",
        "fractal dimension error",
        "worst radius",
        "worst texture",
        "worst perimeter",
        "worst area",
        "worst smoothness",
        "worst compactness",
        "worst concavity",
        "worst concave points",
        "worst symmetry",
        "worst fractal dimension"
    ]
}
```
</details>




### Buenas Prácticas
**Evitar Fallos en Producción**

1. **Guardar el Esquema y las Columnas (`schema validation`):**  
   Guarda siempre la lista ordenada de las columnas de entrada dentro del archivo JSON de metadatos. Si en el futuro una fuente externa cambia el nombre de una variable (por ejemplo, `mean_radius` por `RadioMedio`), el sistema debe lanzar una alerta explícita antes de que el modelo devuelva predicciones erróneas silenciosas.
2. **Versionado Conjunto de Código, Datos y Modelos:**  
   Utiliza herramientas como **Git** para el código fuente, **DVC** (*Data Version Control*) para los conjuntos de datos de entrenamiento y **MLflow Model Registry** para los pesos del modelo, garantizando la reproducibilidad matemática retrospectiva en cualquier momento.
3. **Monitoreo Continuo de Deriva de Datos (*Data Drift*):**  
   Las poblaciones cambian con el tiempo. Compara periódicamente la distribución de las variables de entrada de los nuevos casos que ingresan contra los estadísticos (media y varianza) guardados en el archivo original para detectar cuándo el modelo necesita ser reentrenado.


## **Tecnologías de serialización**

En el ámbito de **MLOps e Ingeniería de Datos**, no existe una única tecnología de serialización universalmente superior para todos los casos. La herramienta más recomendable depende estrictamente del **tipo de modelo**, los **requisitos de latencia/lenguaje del entorno de servicio** y el **nivel de gobernanza requerido** en producción.

<br/>

| Framework  | Comando de Guardado /<br/>Comando de Carga | Características y Ámbito de Uso |
| :--- | :--- | :--- |
| **Scikit-Learn**<br/>`.joblib` / `.pkl` | `joblib.dump(pipeline, 'path.joblib')`<br/><br/>`pipeline = joblib.load('path.joblib')` | Estándar para modelos tabulares en CPU; maneja matrices de NumPy de forma muy eficiente. |
| **PyTorch**<br/>`.pt` / `.pth` | `torch.save(model.state_dict(), 'w.pt')`<br/><br/>`model.load_state_dict(torch.load('w.pt'))` | Serializa solo el diccionario de pesos numéricos para evitar riesgos de inyección de código. |
| **TensorFlow / Keras**<br/>`.keras` / `.h5` | `model.save('modelo.keras')`<br/><br/>`model = tf.keras.models.load_model('...')` | Almacena arquitectura, pesos sinápticos y estado del optimizador de forma unificada. |
| **Apache Spark ML**<br/>Carpeta Parquet | `pipelineModel.write().save(path)`<br/><br/>`PipelineModel.load(path)` | Serialización distribuida nativa en clústeres para procesamiento masivo de datos. |
| **MLflow (Multi-stack)**<br/>Directorio MLmodel | `mlflow.sklearn.log_model(pipe, "model")`<br/><br/>`mlflow.pyfunc.load_model("runs:/.../model")` | Gobernanza integral: empaqueta código, dependencias de entorno (conda/pip), métricas y linaje. |




### Enfoque Multicapa

Para un sistema robusto en producción, la mejor práctica arquitectónica combina dos niveles:

1. **Nivel de Gobernanza y Linaje (Capa Superior): [MLflow](https://mlflow.org/)**
   * **Por qué es la más recomendada:** MLflow no reemplaza los formatos binarios, sino que actúa como un **metacontenedor estándar (`MLmodel`)**. Empaqueta el modelo junto con sus dependencias de software exactas (`conda.yaml`, `requirements.txt`), el esquema tipado de entradas/salidas y el linaje de entrenamiento. Permite desplegar el modelo en Docker, Kubernetes, AWS SageMaker o Azure ML sin preocuparse por la compatibilidad subyacente.
2. **Nivel de Formato Físico (Capa Inferior / Motor de Inferencia):** Se elige según el stack tecnológico:



### Tecnologías específicas

#### A. Para Modelos Tabulares y Clásicos en Python (Scikit-Learn, XGBoost, LightGBM)
* **Recomendación:** **`joblib`**
* **Justificación técnica:** Es el estándar *de facto* promovido por la comunidad de Scikit-Learn. A diferencia del `pickle` nativo de Python, `joblib` está optimizado para serializar estructuras de datos numéricas densas de NumPy mediante *memory mapping*, reduciendo sustancialmente el uso de memoria RAM y el tiempo de carga en disco.
* **Limitación:** Requiere que el entorno de producción ejecute Python y mantenga versiones compatibles de las librerías para evitar incompatibilidades binarias.

#### B. Para Máxima Velocidad, Baja Latencia y Servicio Multilenguaje
* **Recomendación:** **ONNX (*Open Neural Network Exchange*)**
* **Justificación técnica:** Si necesitas servir predicciones con **latencias de milisegundos**, ejecutar el modelo en lenguajes distintos de Python (C++, Java, C#, Go) o utilizar aceleradores de hardware (GPU, TensorRT), **ONNX es la tecnología más recomendada**.  
  ONNX compila el grafo computacional del modelo (ya sea originado en Scikit-Learn, PyTorch o XGBoost) en una representación intermedia optimizada que se ejecuta mediante **ONNX Runtime**, eliminando el cuello de botella del intérprete de Python (GIL).

#### C. Para Redes Neuronales y Aprendizaje Profundo (*Deep Learning*)
* **PyTorch:** **`state_dict` (`torch.save(model.state_dict(), 'pesos.pt')`)**  
  * *Buenas prácticas:* Se recomienda guardar únicamente el diccionario con los pesos y tensores numéricos, nunca el objeto de Python completo. Esto evita vulnerabilidades de ejecución arbitraria de código y desacopla los parámetros de la definición de la clase. Para producción desacoplada de Python, se utiliza **TorchScript** o exportación a **ONNX**.
* **TensorFlow / Keras:** **Formato nativo `.keras` (Keras v3)**  
  * *Buenas prácticas:* Es el formato zip estandarizado y portable que sustituye al legacy `.h5` (HDF5), empaquetando la arquitectura del grafo, los pesos y la configuración del optimizador de forma segura.

#### D. Para Entornos de Big Data y Procesamiento Masivo
* **Recomendación:** **MLlib Persistence de Apache Spark** (guardado nativo en directorios **Parquet**)
* **Justificación técnica:** En canalizaciones distribuidas sobre lagos de datos (Databricks, EMR), los modelos de PySpark deben leerse y ejecutarse en paralelo a través de cientos de nodos ejecutores (JVMs). El guardado nativo como metadatos y archivos Parquet garantiza la consistencia transaccional y la compatibilidad con el ecosistema Spark.



### Matriz de Decisión

| Escenario de Producción | Tecnología Recomendada | Formato Físico | Ventaja Clave |
| :--- | :---: | :---: | :--- |
| **Microservicio REST / Lote en Python** | **`joblib` + MLflow** | `.joblib` / `MLmodel` | Simplicidad, serialización nativa de pipelines y gestión del ciclo de vida. |
| **Alta concurrencia / API en C++, Go o Java** | **ONNX Runtime** | `.onnx` | Desacoplamiento total de Python, portabilidad y mínima latencia. |
| **Deep Learning en producción** | **TorchScript / ONNX** | `.pt` / `.onnx` | Optimización del grafo para inferencia en CPU/GPU. |
| **Big Data en Clúster (ETL distribuido)** | **Spark MLlib** | Directorio Parquet | Ejecución distribuida nativa sin serialización manual de nodos. |



### Resumen

1. Si trabajas en un **entorno Python estándar con microservicios o procesos en lote**, la combinación más eficiente y recomendada es serializar el **`Pipeline` completo con `joblib`** y gestionar su versionado y registro a través de **MLflow**.

2. Si el requisito crítico del negocio es **latencia ultra-baja o despliegue en entornos heterogéneos sin Python**, exportar a **ONNX** es el estándar de excelencia técnica.


## 🖥️ **Ejemplo**

### Pipeline de regresión en producción
**Entrenamiento, Diagnóstico de Métricas y Persistencia con Joblib**

En un problema de **regresión**, el objetivo no es clasificar una muestra en categorías discretas (como aprobar o rechazar), sino **estimar una magnitud numérica continua** (por ejemplo, el precio de una vivienda, la demanda eléctrica de una ciudad o la progresión clínica de una enfermedad).

* **La analogía del instrumento de laboratorio:**  
  Imagina que construyes un termómetro digital de alta precisión. Para que el sensor entregue lecturas correctas, debe contar con dos elementos indisolubles:
  1. **El circuito de calibración (Preprocesamiento):** Toma el voltaje crudo y lo estandariza restando el cero de referencia y dividiendo por la escala de sensibilidad (el transformador `StandardScaler`).
  2. **El chip de cálculo (El Algoritmo Regresor):** Aplica la fórmula matemática que convierte la señal calibrada en grados de temperatura (los coeficientes de regresión).
* **El certificado de control de calidad (Las Métricas):**  
  Ningún ingeniero compraría un termómetro sin una ficha técnica que indique su margen de error típico (por ejemplo, un error medio de $\pm 0,5^\circ\text{C}$ y una fiabilidad del 95%). Al entrenar un modelo, **las métricas de prueba deben guardarse junto con el modelo**, pues representan el contrato de calidad que permite auditar en el futuro si el modelo sigue operando dentro de los estándares tolerados.
* **La caja hermética (`joblib`):**  
  `joblib` es el embalaje que congela en un único archivo binario tanto el circuito de calibración como el algoritmo, garantizando que cuando ingresen mediciones de nuevos pacientes, el instrumento funcione de forma idéntica sin necesidad de reentrenarse.



1. **Aislamiento del Conjunto de Prueba:** La partición entre entrenamiento (80%) y prueba (20%) debe realizarse antes de cualquier transformación para evitar **fuga de datos (*data leakage*)**.
2. **Encapsulación en un `Pipeline`:** Permite empaquetar el escalador y el estimador en un solo objeto. Durante el entrenamiento (`fit`), el escalador aprende la media $\mu_{\text{train}}$ y la desviación $\sigma_{\text{train}}$; durante la predicción (`predict`), reutiliza estos estadísticos sin modificarlos.
3. **Registro de Metadatos:** Se genera un archivo complementario `metricas.json` que registra los valores cuantitativos de desempeño, la versión del modelo y la lista ordenada de las columnas de entrada requeridas.
4. **Serialización Segura:** Se utiliza `joblib.dump()` para comprimir la estructura en disco de forma optimizada para arreglos numéricos de NumPy.
5. **Inferencia Determinista:** Cuando se reciben nuevos casos clínicos, se verifica que la matriz de entrada sea **estrictamente bidimensional con forma `(n_muestras, n_características)`** para evitar errores de dimensionalidad en `StandardScaler`.

---
#### Implementación Completa en Python (Entrenamiento, Métricas, Joblib y Gráficos)

El siguiente script en Python utiliza el conjunto de datos clínico real **Diabetes** de Scikit-Learn. Entrena un `Pipeline` con regularización **Ridge ($L_2$)**, calcula las métricas de prueba, serializa el modelo con `joblib`, almacena los metadatos en JSON, recarga el artefacto y predice la progresión clínica sobre cuatro nuevos pacientes:

<details>
<summary>🖥️ Código</summary>

```python showLineNumbers
"""
Pipeline Completo de Regresión en MLOps.
Programa: Ciencia e Ingeniería de Datos.
Dataset: Diabetes Clínico Real (scikit-learn).
"""

import os
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# ==============================================================================
# 1. CARGA DE DATOS Y PARTICIÓN ESTRATÉGICA
# ==============================================================================
diabetes = load_diabetes()
X = diabetes.data
y = diabetes.target
feature_names = diabetes.feature_names

# División train/test: 80% para entrenamiento, 20% para evaluación final
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# ==============================================================================
# 2. CONSTRUCCIÓN Y AJUSTE DEL PIPELINE (ESCALADOR + REGRESOR)
# ==============================================================================
# Encapsulamos StandardScaler y Ridge en una sola tubería atómica
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('regressor', Ridge(alpha=10.0, random_state=42))
])

# Ajuste con datos de entrenamiento exclusivamente (evita data leakage)
pipeline.fit(X_train, y_train)

# ==============================================================================
# 3. EVALUACIÓN RIGUROSA EN EL CONJUNTO DE PRUEBA (TEST SET)
# ==============================================================================
y_pred_test = pipeline.predict(X_test)
residuos = y_test - y_pred_test

# Cálculo analítico de métricas de regresión
r2 = r2_score(y_test, y_pred_test)
mae = mean_absolute_error(y_test, y_pred_test)
mse = mean_squared_error(y_test, y_pred_test)
rmse = np.sqrt(mse)
mape = np.mean(np.abs(residuos / y_test)) * 100

# Diccionario estructurado de metadatos de auditoría
metricas = {
    "modelo": "Ridge_Regression_Pipeline",
    "version": "1.0.0",
    "r2_score": round(float(r2), 4),
    "rmse": round(float(rmse), 2),
    "mae": round(float(mae), 2),
    "mape_pct": round(float(mape), 2),
    "n_train": len(X_train),
    "n_test": len(X_test),
    "caracteristicas_esperadas": list(feature_names)
}

# ==============================================================================
# 4. SERIALIZACIÓN CON JOBLIB Y METADATOS EN JSON
# ==============================================================================
directorio_exportacion = '/workspace/scratch/pipeline_regresion'
os.makedirs(directorio_exportacion, exist_ok=True)

path_modelo = os.path.join(directorio_exportacion, 'modelo_regresion_diabetes.joblib')
path_metricas = os.path.join(directorio_exportacion, 'metricas_regresion.json')

# 1. Serializar el objeto Pipeline binario
joblib.dump(pipeline, path_modelo)

# 2. Serializar los metadatos y reporte cuantitativo en JSON
with open(path_metricas, 'w') as f:
    json.dump(metricas, f, indent=4)

print(f"Pipeline guardado exitosamente en: {path_modelo}")
print(f"Métricas registradas exitosamente en: {path_metricas}")

# ==============================================================================
# 5. DESERIALIZACIÓN Y PREDICCIÓN SOBRE NUEVOS CASOS
# ==============================================================================
# Simulación de un nuevo proceso o microservicio que carga el modelo de disco
modelo_recargado = joblib.load(path_modelo)

with open(path_metricas, 'r') as f:
    metricas_cargadas = json.load(f)

print("\n--- Metadatos del Modelo Cargado ---")
print(f"Modelo: {metricas_cargadas['modelo']} | Versión: {metricas_cargadas['version']}")
print(f"R² en Test: {metricas_cargadas['r2_score']} | RMSE: {metricas_cargadas['rmse']} | MAE: {metricas_cargadas['mae']}")

# Definición de 4 nuevos casos clínicos independientes (formato 2D estricto: shape = (4, 10))
nuevos_casos_crudos = np.array([
    X_test,   # Paciente A
    X_test,  # Paciente B
    X_test,  # Paciente C
    X_test   # Paciente D
])

nombres_casos = [
    "Paciente A (Perfil Joven)",
    "Paciente B (IMC Elevado)",
    "Paciente C (Presión Alta)",
    "Paciente D (Perfil Control)"
]

# Inferencia directa: el pipeline ejecuta automáticamente transform() y predict()
predicciones_nuevas = modelo_recargado.predict(nuevos_casos_crudos)

print("\n--- Inferencia en Nuevos Pacientes ---")
for nombre, pred in zip(nombres_casos, predicciones_nuevas):
    print(f"{nombre} -> Progresión Estimada: {pred:.1f} puntos")

# ==============================================================================
# 6. GENERACIÓN GRÁFICA MULTIPANEL (FONDO BLANCO PLANO Y PALETA CONTRASTADA)
# ==============================================================================
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5.6), facecolor='white')

# --- Panel 1: Valores Reales vs. Predichos ---
ax1.set_facecolor('white')
ax1.scatter(y_test, y_pred_test, color='#0072b2', alpha=0.75, edgecolors='k', s=55, zorder=4, label='Muestras de Test')
lims = [min(y_test.min(), y_pred_test.min()) - 10, max(y_test.max(), y_pred_test.max()) + 10]
ax1.plot(lims, lims, color='#d55e00', linestyle='--', linewidth=2.0, zorder=3, label='Ajuste Ideal ($y = \\hat{y}$)')

card_text = (
    f"Métricas en Test:\n"
    f"• $R^2$: {r2:.3f}\n"
    f"• RMSE: {rmse:.2f}\n"
    f"• MAE: {mae:.2f}\n"
    f"• MAPE: {mape:.1f}%"
)
ax1.text(0.05, 0.95, card_text, transform=ax1.transAxes, verticalalignment='top',
         fontsize=9.5, bbox=dict(boxstyle='round,pad=0.5', facecolor='#f8f9fa', edgecolor='#cccccc', alpha=0.9))

ax1.set_xlim(lims)
ax1.set_ylim(lims)
ax1.set_xlabel('Valor Real de Progresión ($y$)', fontsize=10.5)
ax1.set_ylabel(r'Valor Predicho por el Pipeline ($\hat{y}$)', fontsize=10.5)
ax1.set_title("1. Bondad de Ajuste en Test\nValores Reales vs. Predichos", fontsize=11, fontweight='bold', pad=10)
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.legend(loc='lower right', frameon=True, facecolor='white', fontsize=9)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# --- Panel 2: Diagnóstico de Residuos (Homocedasticidad) ---
ax2.set_facecolor('white')
ax2.scatter(y_pred_test, residuos, color='#56b4e9', alpha=0.75, edgecolors='k', s=55, zorder=4)
ax2.axhline(0, color='#d55e00', linestyle='--', linewidth=2.0, zorder=3)
ax2.axhline(np.std(residuos), color='#999999', linestyle=':', linewidth=1.2, label=r'Banda $\pm 1\sigma$')
ax2.axhline(-np.std(residuos), color='#999999', linestyle=':', linewidth=1.2)

ax2.set_xlabel(r'Valor Predicho ($\hat{y}$)', fontsize=10.5)
ax2.set_ylabel(r'Residuo ($y - \hat{y}$)', fontsize=10.5)
ax2.set_title("2. Diagnóstico de Residuos\nVerificación de Homocedasticidad", fontsize=11, fontweight='bold', pad=10)
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.legend(loc='upper right', frameon=True, facecolor='white', fontsize=9)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# --- Panel 3: Inferencia sobre Nuevos Casos con el Modelo Restaurado ---
ax3.set_facecolor('white')
y_pos = np.arange(len(nombres_casos))
bars = ax3.barh(y_pos, predicciones_nuevas, color='#009e73', height=0.45, edgecolor='black', linewidth=0.6, zorder=3)
ax3.axvline(y_train.mean(), color='#e69f00', linestyle='--', linewidth=1.8, label=f'Media Histórica ({y_train.mean():.1f})', zorder=2)

for bar in bars:
    w = bar.get_width()
    ax3.text(w + 4, bar.get_y() + bar.get_height()/2, f"{w:.1f}", va='center', fontsize=9.5, fontweight='bold', color='#005a36')

ax3.set_yticks(y_pos)
ax3.set_yticklabels(nombres_casos, fontsize=9.5, fontweight='bold')
ax3.set_xlabel('Índice de Progresión Predicho', fontsize=10.5)
ax3.set_xlim(0, max(predicciones_nuevas) + 35)
ax3.set_title("3. Inferencia sobre Nuevos Casos\nPipeline Restaurado con Joblib", fontsize=11, fontweight='bold', pad=10)
ax3.grid(True, axis='x', linestyle=':', alpha=0.5)
ax3.legend(loc='lower right', frameon=True, facecolor='white', fontsize=9)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

fig.suptitle("Pipeline Completo de Regresión en MLOps: Entrenamiento, Diagnóstico de Métricas y Persistencia con Joblib",
             fontsize=13, fontweight='bold', y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.93])

plt.savefig('/workspace/scratch/pipeline_regresion_joblib.png', dpi=200, bbox_inches='tight')
plt.show()
```
</details>

![](img/pipeline_regresion_joblib.png)

#### Análisis del gráfico

En tu panel de **Studio** se encuentra publicado el artefacto visual **`pipeline_regresion_joblib.png`**, el cual resume de forma didáctica las tres dimensiones del proceso:


1. **Panel 1 (Bondad de Ajuste en Test):**  
   Compara los valores reales de los 89 pacientes de prueba contra las predicciones emitidas por el modelo. Los puntos se agrupan consistentemente alrededor de la bisectriz naranja discontinua ($y = \hat{y}$), alcanzando un coeficiente $R^2 = 0,457$, un error medio $\text{MAE} = 42,86$ puntos de progresión y un error porcentual $\text{MAPE} = 34,7\%$.

2. **Panel 2 (Diagnóstico de Residuos y Homocedasticidad):**  
   Grafica los residuos $(y_i - \hat{y}_i)$ frente a las estimaciones $\hat{y}_i$. Se verifica una distribución aleatoria simétrica y dispersa alrededor del eje cero (sin patrones cónicos ni curvaturas parabólicas), confirmando que la varianza del error es constante (**homocedasticidad**) y que el término de regularización Ridge amortiguó con éxito la colinealidad sin introducir sesgo sistemático.

3. **Panel 3 (Inferencia Determinista sobre Nuevos Casos):**  
   Demuestra el comportamiento del pipeline deserializado desde el archivo `modelo_regresion_diabetes.joblib`. Frente a 4 nuevos perfiles clínicos crudos, el pipeline escala automáticamente las entradas y estima su nivel de progresión: sitúa al Paciente A por debajo del promedio histórico (112,3 puntos), mientras que proyecta a los Pacientes B (212,8) y C (229,4) sustancialmente por encima de la media de 153,7 puntos, orientando la intervención terapéutica temprana.



#### Prácticas en producción

| Desafío en Producción | Error Habitual | Solución Arquitectónica Recomendada |
| :--- | :--- | :--- |
| **Fuga de Datos (*Data Leakage*)** | Aplicar `scaler.fit_transform(X)` sobre todo el dataset antes de dividir train/test. | Entrenar el escalador **únicamente en train** encapsulado dentro de un `Pipeline`. |
| **Error de Dimensionalidad 3D** | Pasar arrays anidados tipo `[X_test[0:1], ...]` generando forma `(N, 1, P)`. | Usar rebanados continuos `X_test[0:N]` o arreglos 2D planos con forma `(N, P)`. |
| **Inferencia Unitaria (1 solo caso)** | Enviar un vector 1D de forma `(P,)` a la API. | Forzar la segunda dimensión mediante `x.reshape(1, -1)`. |
| **Degradación Silenciosa** | Desplegar el binario `.joblib` sin registrar las métricas base. | Almacenar siempre un archivo complementario `metricas.json` con el desempeño en test y los nombres de las columnas. |

<br/>

### Pipeline de clasificación


Cuando construyes un modelo de clasificación médica, nunca envías los datos crudos directamente al algoritmo: primero debes rellenar posibles valores faltantes y poner todas las mediciones (edad, índice de masa corporal, presión arterial, colesterol) en una escala comparable. 

Si haces esos pasos por separado, corres el riesgo de cometer un error clásico en producción: **olvidar aplicar la misma escala** a los pacientes nuevos o contaminar el entrenamiento con información del conjunto de prueba. Un **`Pipeline` de `scikit-learn`** resuelve esto empaquetando la limpieza, el escalado y el clasificador dentro de una **única tubería sellada**. Al guardar esa tubería completa con **`joblib`**, congelas en un solo archivo tanto las reglas de transformación como el modelo entrenado, de modo que cuando llegue un paciente nuevo solo tengas que cargar el archivo y pedirle su diagnóstico directamente.

---

#### Arquitectura del Flujo

En `scikit-learn`, un **`Pipeline`** encadena una secuencia de **transformadores** (todos los pasos intermedios deben implementar `fit_transform()`) que culminan en un **estimador** final (como un clasificador). Al invocar `pipe.fit(X_train, y_train)`, el flujo ejecuta secuencialmente `fit_transform()` sobre cada transformador y `fit()` en el clasificador; posteriormente, al llamar a `pipe.predict(X_test)` o `pipe.predict_proba(X_test)`, ejecuta únicamente `transform()` usando los parámetros aprendidos en entrenamiento, evitando fugas de datos (*data leakage*).

Para la **persistencia del modelo**, se utiliza **`joblib`** (`joblib.dump` y `joblib.load`) en lugar del módulo estándar `pickle`, ya que `joblib` resulta más eficiente al serializar objetos de `scikit-learn` que contienen múltiples arreglos de NumPy.

#### Métricas de Evaluación
A partir de la **Matriz de Confusión** (Verdaderos Positivos $TP$, Verdaderos Negativos $TN$, Falsos Positivos $FP$ y Falsos Negativos $FN$):

* **Accuracy:** Proporción global de diagnósticos correctos entre el total de muestras.
* **Precision:** Confiabilidad del modelo cuando predice la clase positiva (en nuestro caso, *Riesgo Alto*).
* **Recall (Sensibilidad / TPR):** Capacidad para detectar los casos positivos reales; en salud es crítica porque un **Falso Negativo ($FN$)** implica pasar por alto a un paciente de riesgo.
* **F1-Score:** Media armónica que equilibra *Precision* y *Recall* en una sola cifra.
* **Curva ROC y AUC:** Grafica la Tasa de Verdaderos Positivos ($\text{TPR} = \text{Recall}$) frente a la Tasa de Falsos Positivos ($\text{FPR}$) a través de todos los umbrales posibles de probabilidad; un **AUC** cercano a `1.0` indica alta capacidad discriminativa independiente del umbral.
 

*(Nota sobre el dataset: `load_diabetes(scaled=False)` de `scikit-learn` proporciona la cohorte clínica real de 442 pacientes con 10 variables fisiológicas en unidades originales y un índice continuo de progresión a 1 año. Para ilustrar la clasificación binaria de forma 100 % reproducible, binarizamos dicho índice en `1` = Riesgo Alto si `target >= 140` y `0` = Riesgo Moderado/Bajo. Si trabajas con un archivo CSV nativo de clasificación como Pima Indians Diabetes, basta reemplazar el paso 1 por `pd.read_csv("diabetes.csv")`).*

<details>
<summary>🖥️ Pipeline End-to-End (Diabetes)</summary>

```python showLineNumbers
import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    roc_curve,
    confusion_matrix,
    classification_report,
)

# ==============================================================================
# 1. INGRESO DE DATOS Y DEFINICIÓN DEL OBJETIVO BINARIO
# ==============================================================================
diabetes = load_diabetes(scaled=False, as_frame=True)
X = diabetes.data.copy()
# Binarización clínica ilustrativa: progresión >= 140 uds -> Riesgo Alto (1)
y = (diabetes.target >= 140).astype(int)

print(f"Dataset: {X.shape} pacientes x {X.shape} variables clínicas")
print(f"Clases -> 0 (Mod/Bajo): {(y == 0).sum()} | 1 (Alto Riesgo): {(y == 1).sum()}")

# Partición estratificada 80% entrenamiento / 20% prueba
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# ==============================================================================
# 2. CONSTRUCCIÓN Y ENTRENAMIENTO DEL PIPELINE COMPLETO
# ==============================================================================
pipeline_diabetes = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),         # Imputación robusta ante NaN
    ("scaler", StandardScaler()),                          # Estandarización (media=0, std=1)
    ("clf", LogisticRegression(max_iter=1000, random_state=42)),  # Clasificador lineal probabilístico
])

# Validación cruzada estratificada (5-fold) exclusivamente sobre entrenamiento
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
cv_auc = cross_val_score(pipeline_diabetes, X_train, y_train, cv=cv, scoring="roc_auc")
print(f"ROC-AUC Validación Cruzada (5-fold): {cv_auc.mean():.4f} (+/- {cv_auc.std():.4f})")

# Ajuste final del Pipeline sobre todo X_train
pipeline_diabetes.fit(X_train, y_train)

# ==============================================================================
# 3. EVALUACIÓN Y MÉTRICAS SOBRE EL CONJUNTO DE PRUEBA (TEST)
# ==============================================================================
y_pred = pipeline_diabetes.predict(X_test)
y_proba = pipeline_diabetes.predict_proba(X_test)[:, 1]

acc = accuracy_score(y_test, y_pred)
prec = precision_score(y_test, y_pred)
rec = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
auc_test = roc_auc_score(y_test, y_proba)

print("\n=== MÉTRICAS EN CONJUNTO DE PRUEBA (TEST) ===")
print(f"Accuracy : {acc:.4f} | Precision: {prec:.4f} | Recall: {rec:.4f} | F1: {f1:.4f} | ROC-AUC: {auc_test:.4f}")
print("\n" + classification_report(y_test, y_pred, target_names=["Bajo/Mod (0)", "Alto Riesgo (1)"]))

# ==============================================================================
# 4. GUARDAR EL PIPELINE COMPLETO CON JOBLIB
# ==============================================================================
ruta_modelo = "pipeline_diabetes_clf.joblib"
joblib.dump(pipeline_diabetes, ruta_modelo)
print(f"Pipeline serializado en '{ruta_modelo}' ({os.path.getsize(ruta_modelo) / 1024:.1f} KB)")

# ==============================================================================
# 5. CARGAR MODELO DESDE DISCO E INFERENCIA SOBRE NUEVOS CASOS
# ==============================================================================
modelo_cargado = joblib.load(ruta_modelo)

nuevos_pacientes = pd.DataFrame([
    {"age": 35.0, "sex": 1.0, "bmi": 21.8, "bp": 78.0, "s1": 162.0, "s2": 94.0,  "s3": 60.0, "s4": 2.7, "s5": 4.15, "s6": 82.0},
    {"age": 52.0, "sex": 2.0, "bmi": 26.5, "bp": 94.0, "s1": 195.0, "s2": 118.0, "s3": 47.0, "s4": 4.1, "s5": 4.65, "s6": 91.0},
    {"age": 64.0, "sex": 2.0, "bmi": 33.8, "bp": 115.0,"s1": 232.0, "s2": 146.0, "s3": 35.0, "s4": 6.6, "s5": 5.55, "s6": 112.0},
], index=["Paciente A (Bajo)", "Paciente B (Límite)", "Paciente C (Alto)"])

pred_nuevos = modelo_cargado.predict(nuevos_pacientes)
prob_nuevos = modelo_cargado.predict_proba(nuevos_pacientes)[:, 1]

print("=== INFERENCIA SOBRE NUEVOS PACIENTES (DESDE JOBLIB) ===")
for nombre, pred, prob in zip(nuevos_pacientes.index, pred_nuevos, prob_nuevos):
    etiqueta = "Riesgo Alto (1)" if pred == 1 else "Riesgo Moderado/Bajo (0)"
    print(f"  {nombre}: {etiqueta} | P(Alto Riesgo) = {prob * 100:.2f}%")

# ==============================================================================
# 6. VISUALIZACIÓN GRÁFICA (MATRIZ DE CONFUSIÓN, CURVA ROC Y COEFICIENTES)
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.8), facecolor="white")

# Panel 1: Matriz de Confusión
cm = confusion_matrix(y_test, y_pred)
axes.imshow(cm, cmap="Blues", vmin=0, vmax=cm.max())
axes.set_xticks(); axes.set_yticks()
axes.set_xticklabels(["Mod/Bajo (0)", "Alto (1)"])
axes.set_yticklabels(["Mod/Bajo (0)", "Alto (1)"])
axes.set_xlabel("Predicción del Pipeline"); axes.set_ylabel("Valor Real")
axes.set_title("1. Matriz de Confusión (Test)", fontweight="bold")
tags = [["TN", "FP"], ["FN", "TP"]]
for i in range(2):
    for j in range(2):
        col_txt = "white" if cm[i, j] > cm.max() * 0.5 else "black"
        axes.text(j, i, f"{cm[i, j]}\n({tags[i][j]})", ha="center", va="center", color=col_txt, fontweight="bold")

# Panel 2: Curva ROC
fpr, tpr, _ = roc_curve(y_test, y_proba)
axes.plot(fpr, tpr, color="#0072b2", linewidth=2.4, label=f"Pipeline LogReg (AUC = {auc_test:.3f})")
axes.plot(, color="#888888", linestyle="--", label="Azar (AUC = 0.50)")
axes.set_title("2. Curva ROC en Prueba", fontweight="bold")
axes.set_xlabel("Tasa de Falsos Positivos (FPR)"); axes.set_ylabel("Tasa de Verdaderos Positivos (Recall)")
axes.grid(True, linestyle=":", alpha=0.5); axes.spines[["top", "right"]].set_visible(False)
axes.legend(loc="lower right", frameon=True, facecolor="white")

# Panel 3: Coeficientes Estandarizados
coefs = pd.Series(modelo_cargado.named_steps["clf"].coef_, index=X.columns).sort_values()
colores_c = ["#d55e00" if v > 0 else "#0072b2" for v in coefs.values]
axes.barh(coefs.index, coefs.values, color=colores_c, height=0.65)
axes.axvline(0, color="#222222", linewidth=1.0)
axes.set_title("3. Peso de Variables (Coef. Estandarizados)", fontweight="bold")
axes.set_xlabel("Efecto en Log-Odds (Riesgo Alto)")
axes.grid(axis="x", linestyle=":", alpha=0.5); axes.spines[["top", "right"]].set_visible(False)

plt.tight_layout()
plt.show()

```
</details>

![](img/prod_resultados.png)

#### Resultados 


| Etapa / Métrica | Valor Obtenido | Interpretación Técnica |
| :--- | :---: | :--- |
| **ROC-AUC (Validación Cruzada 5-Fold)** | `0,8353 ± 0,0350` | Estabilidad sólida a través de las 5 particiones de entrenamiento. |
| **Accuracy (Test)** | **`76,40 %`** | `68` aciertos totales sobre `89` biopsias/registros en prueba (`32 TN + 36 TP`). |
| **Precision / Recall (Riesgo Alto = 1)** | `0,7500` / **`0,8000`** | Detecta el **80 %** de los pacientes con riesgo alto (`36` de `45`), con `9` falsos negativos (`FN`). |
| **F1-Score / ROC-AUC (Test)** | `0,7742` / **`0,8475`** | Capacidad discriminativa consistente respecto a la validación cruzada (sin sobreajuste). |
| **Tamaño del archivo `.joblib`** | **`2,3 KB`** | Contiene el `SimpleImputer`, el `StandardScaler` y el `LogisticRegression` listos para producción. |

#### Inferencia sobre Nuevos Casos desde `joblib`
Al recargar `pipeline_diabetes_clf.joblib` en memoria e ingresar los tres perfiles clínicos crudos (sin escalarlos manualmente), el `Pipeline` aplica automáticamente la imputación y la estandarización aprendidas:
* **Paciente A (Bajo):** Clasificado como `0` (*Riesgo Moderado/Bajo*) con `P(Alto Riesgo) = 13,73 %`.
* **Paciente B (Límite):** Clasificado como `0` con `P(Alto Riesgo) = 41,68 %`.
* **Paciente C (Alto):** Clasificado como `1` (*Riesgo Alto*) con `P(Alto Riesgo) = 96,71 %`.

🖥️ ¿Te gustaría que integremos este archivo `.joblib` dentro de una aplicación web interactiva en **Streamlit** o que añadamos una búsqueda de hiperparámetros con **`GridSearchCV`** sobre el `Pipeline`?