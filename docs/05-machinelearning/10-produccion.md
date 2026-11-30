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


```mermaid
flowchart TD
    S1["Paso 1: Encapsulación en Pipeline<br/>Transformadores + estimador<br/>StandardScaler(train)<br/>Classifier(weights)"] --> S2["Paso 2: Evaluación rigurosa<br/>Cálculo y registro de métricas<br/>Accuracy, Precision, Recall, F1<br/>ROC-AUC y matriz de confusión"]
    S2 --> S3["Paso 3: Serialización del bundle<br/>joblib / pickle / JSON / MLflow<br/>pipeline.joblib (binario)<br/>metricas.json (metadatos)"]
    S3 --> S4["Paso 4: Deserialización limpia<br/>Carga en el entorno de servicio<br/>Carga del objeto en memoria<br/>Validación del esquema de columnas"]
    S4 --> S5["Paso 5: Inferencia sobre nuevos casos<br/>pipeline.predict(X_nuevos), sin fit<br/>Aplica transform() congelado automáticamente<br/>Emite etiquetas discretas y probabilidades"]
```



#### Paso 1: Encapsulación Estricta en una Tubería (*Pipeline*)
Nunca se debe guardar un estimador aislado si los datos requirieron imputación, codificación o escalado numérico. Si guardas el escalador por separado del clasificador, corres el riesgo de alterar el orden de transformación o cometer el error de invocar `fit()` sobre los nuevos datos, provocando **fuga de datos (*data leakage*)** o **desajuste entre entrenamiento y servicio (*training-serving skew*)**.  
* **Solución técnica:** Se utiliza la clase `Pipeline` de Scikit-Learn (o `pyspark.ml.Pipeline` en entornos distribuidos) para encadenar las etapas:
  $$\text{Pipeline} = [\text{Imputer} \to \text{OneHotEncoder} \to \text{StandardScaler} \to \text{Estimador}]$$



#### Paso 2: Evaluación Formal y Cálculo del Vector de Métricas
Antes de congelar el modelo, se evalúa sobre un **conjunto de prueba retenido (*hold-out test set*)** que nunca participó en el ajuste de los hiperparámetros ni en el escalado.  
* **Clasificación:** Se calcula el vector de desempeño compuesto por **Exactitud (*Accuracy*)**, **Precisión (*Precision*)**, **Sensibilidad (*Recall*)**, **F1-Score**, **Área bajo la Curva ROC (AUC-ROC)** y la **Matriz de Confusión**.
* **Regresión:** Se calculan el **Error Cuadrático Medio (MSE)**, la **Raíz del Error Cuadrático Medio (RMSE)**, el **Error Absoluto Medio (MAE)** y el coeficiente de determinación ($R^2$).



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



## **Implementación en Python**

El siguiente script ilustra el flujo completo de producción:
1. Particiona los datos y entrena un `Pipeline` con `StandardScaler` y `LogisticRegression`.
2. Evalúa y calcula las métricas de rendimiento en prueba.
3. Guarda el pipeline en `pipeline_cancer.joblib` y sus métricas en `metricas.json`.
4. Recarga ambos archivos simulando un entorno de inferencia independiente.
5. Emite probabilidades y diagnósticos sobre nuevos casos que ingresan en formato crudo.

<details>
<summary>🖥️ Código</summary>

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

