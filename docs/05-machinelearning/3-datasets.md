---
id: datasets
title: "Datasets"
sidebar_label: "📦 Datasets"
description: "Descripción de los datasets utilizados en este curso."
---



En términos sencillos, un conjunto de datos (*dataset*) en ciencia de datos es equivalente a una hoja de cálculo o tabla organizada: cada fila representa un ejemplo individual que queremos analizar (como una flor, un paciente o una vivienda) y cada columna representa una característica medible de ese ejemplo (como el largo de un pétalo o el ingreso promedio de un barrio). Cuando queremos que el sistema aprenda a predecir un resultado específico, añadimos una columna adicional con la respuesta correcta o etiqueta.

La biblioteca `scikit-learn` estandariza la representación de los datos mediante dos estructuras fundamentales de arreglos numéricos (generalmente matrices de `NumPy` o `DataFrames` de `pandas`):

$$
X \in \mathbb{R}^{n_{\text{samples}} \times n_{\text{features}}}, \qquad y \in \mathbb{R}^{n_{\text{samples}}}
$$

* **$X$ (Matriz de características o *features matrix*):** Es una matriz bidimensional donde $n_{\text{samples}}$ indica el número total de filas (muestras u observaciones) y $n_{\text{features}}$ indica el número de columnas (variables predictoras o atributos).


* **$y$ (Vector objetivo o *target array*):** Es un arreglo unidimensional de longitud $n_{\text{samples}}$ que contiene la variable dependiente que el modelo busca predecir. Sus valores pueden ser discretos (categorías en problemas de **clasificación**) o continuos (magnitudes reales en problemas de **regresión**).



El módulo `sklearn.datasets` organiza el acceso a los datos en tres familias de funciones principales:

1. **`load_*`:** Cargan pequeños conjuntos de datos clásicos integrados directamente en la instalación local de la librería.


2. **`fetch_*`:** Descargan conjuntos de datos reales de mayor volumen desde repositorios externos (como OpenML o UCI) y los almacenan en caché local.


3. **`make_*`:** Generan datos sintéticos controlados para evaluar fronteras de decisión y algoritmos de agrupamiento.



La mayoría de estas funciones devuelven un objeto de tipo `Bunch` (similar a un diccionario de Python), que encapsula los datos bajo llaves estándar: `data` (matriz $X$), `target` (vector $y$), `feature_names` (nombres de columnas), `target_names` (nombres de clases) y `DESCR` (documentación técnica del dataset).



### Datasets integrados

Los conjuntos de datos incluidos en `scikit-learn` constituyen el estándar académico para experimentar con algoritmos de aprendizaje supervisado y no supervisado sin invertir tiempo inicial en la limpieza de datos crudos.


| Dataset (Función)<br/>Dimensiones | Variables Principales de Interés | Caso de Uso Principal | Modelos Habituales |
| :---- | :---- | :---- | :---- |
| **Iris** (load_iris)<br/><br/>$150\times 4$ | **Predictoras ($X$):** Largo y ancho del sépalo y del pétalo (en cm). **Objetivo ($y$):** Especie de flor (*setosa*, *versicolor*, *virginica*).  | Clasificación multiclase básica y visualización exploratoria.  | k-Nearest Neighbors (k-NN), Perceptrón, Regresión Logística, SVM, Árboles de Decisión.  |
| **<a href="https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic" target="_blank">Breast Cancer Wisconsin</a>** (load_breast_cancer)<br/><br/> $569\times 30$ | **Predictoras ($X$):** Medidas clínicas de núcleos celulares en imágenes de tejido (radio, textura, perímetro, área, suavidad). **Objetivo ($y$):** Diagnóstico binario (*benign* vs. *malignant*).  | Clasificación binaria en diagnóstico médico y escalado de variables.  | Regresión Logística, Kernel SVM (SVC), Naive Bayes, Random Forest, PCA.  |
| **Digits / MNIST** (load_digits / fetch_openml('mnist_784'))<br/><br/>Digits: $1,797\times 64$ MNIST: $70,000\times 784$ | **Predictoras ($X$):** Intensidad de píxeles en escala de grises de matrices de $8\times 8$ (Digits) o $28\times 28$ (MNIST). **Objetivo ($y$):** Dígito manuscrito del 0 al 9.  | Reconocimiento óptico de caracteres (OCR) y reducción de dimensionalidad.  | SGDClassifier, Random Forest, SVM, PCA, Isomap, t-SNE.  |
| **<a href="https://scikit-learn.org/1.1/datasets/real_world.html#california-housing-dataset" target="_blank">Boston / California Housing</a>** (load_boston / fetch_california_housing) <br/><br/>Boston: $506\times 13$ <br/>California: $\sim 20,640\times 8$ | **Predictoras ($X$):** Tasa de criminalidad (CRIM), número de habitaciones (RM), estatus socioeconómico (LSTAT), ingreso medio, ubicación geográfica y ocean_proximity. **Objetivo ($y$):** Valor mediano de la vivienda.  | Regresión (predicción de valores continuos), manejo de *outliers* e ingeniería de características.  | Regresión Lineal (OLS), Ridge, Lasso, SGDRegressor, SVR, Random Forest Regressor.  |
| **Wine** (load_wine)<br/><br/>$178\times 13$  | **Predictoras ($X$):** Propiedades químicas de vinos italianos (Alcohol, Malic acid, Magnesium, Flavanoids, Proline, etc.). **Objetivo ($y$):** Cultivar o clase de uva (1, 2, 3).  | Clasificación multiclase, estandarización y selección de características relevantes.  | Random Forest (importancia de atributos), Regresión Logística (regularización L1), k-NN.  |
| **20 Newsgroups** (fetch_20newsgroups)<br/><br/>$\sim 18,846$ documentos  | **Predictoras ($X$):** Texto crudo de publicaciones de grupos de noticias (vectorizado mediante conteos o pesos TF-IDF). **Objetivo ($y$):** Categoría temática (ej. sci.space, comp.graphics, rec.autos).  | Procesamiento de Lenguaje Natural (NLP), clasificación de texto y *clustering* documental.  | Naive Bayes Multinomial, Perceptrón, Regresión Logística, K-Means.  |
| **Labeled Faces in the Wild** (fetch_lfw_people)<br/><br/>$2,370\times 2,914$ (según filtro)  | **Predictoras ($X$):** Matriz de intensidad de píxeles de fotografías faciales recortadas. **Objetivo ($y$):** Identidad de la persona fotografiada.  | Reconocimiento facial, extracción de *eigenfaces* y aprendizaje de variedades (*manifolds*).  | PCA (RandomizedPCA), Isomap, Support Vector Machines (SVM).  |
| **Sintéticos** (make_blobs, make_moons, make_circles<br/><br/> Configurable ($n\times 2$)  | **Predictoras ($X$):** Coordenadas espaciales bidimensionales con niveles controlados de ruido. **Objetivo ($y$):** Etiqueta de grupo o clase no lineal.  | Evaluación visual de fronteras de decisión complejas y algoritmos de agrupamiento.  | Kernel SVM (RBF), K-Means, DBSCAN, Clustering Aglomerativo.  |


### Datasets externos 

Además de los conjuntos integrados en `scikit-learn`, también se incorpora repositorios externos (como UCI Machine Learning Repository, Kaggle y Stanford) para abordar problemáticas de ingeniería de datos a escala y preprocesamiento complejo:

* **<a href="/ciencia-de-datos/files/salarios.html" target="_blank">Salarios San Francisco</a>:** Registro de salarios de funcionarios del condado de San Francisco (USA), período de 2011 a 2014.

    **Descarga**: [Salaries.csv (15Mb)](https://patricioaraneda.cl/public/Salaries.csv); [Salarios.parquet (7.6Mb)](https://patricioaraneda.cl/public/salarios.parquet)

* **IMDb Movie Reviews / Rotten Tomatoes (Análisis de Sentimientos):** Colecciones de reseñas cinematográficas en texto libre. La variable de interés es la polaridad del sentimiento (clasificación binaria *positivo/negativo* en IMDb o multiclase de 5 niveles en Rotten Tomatoes). Se emplean en flujos de vectorización `TfidfVectorizer` combinados con **Regresión Logística** y **Latent Dirichlet Allocation (LDA)** para descubrimiento de tópicos.


* **Titanic (Supervivencia de Pasajeros):** Registro tabular de pasajeros con variables demográficas y socioeconómicas mixtas (clase de boleto, sexo, edad, tarifa pagada, puerto de embarque) para predecir la variable binaria `Survived`. Es el caso de referencia para imputación de valores faltantes (`SimpleImputer`), codificación de variables categóricas (`OneHotEncoder`) y modelos de **Regresión Logística** o **Árboles de Decisión**. Incluye la totalidad de pasajeros y tripulantes registrados

    **Descarga**: [Titanic archivo completo .csv (225kb)](https://patricioaraneda.cl/public/titanic5_price_clean.csv)

* **Forest Cover Type (`Covtype`):** Conjunto de gran escala ($581,012$ registros y $54$ variables) que describe parcelas forestales en Colorado mediante atributos cartográficos y ambientales (elevación, pendiente, distancia a fuentes de agua, sombra y tipo de suelo) para predecir el tipo de cubierta forestal. Se utiliza para demostrar entrenamiento distribuido con **Árboles de Decisión** y **Random Forest** en ecosistemas como PySpark MLlib.


* **Credit Approval & Online Retail II (UCI):** Datos financieros y transaccionales del mundo real. En *Credit Approval* se analizan atributos financieros anonimizados (`A2`–`A15`) para predecir el riesgo crediticio (`Credit Rating`), sirviendo como base para técnicas de imputación multivariada (`KNNImputer`). En *Online Retail II* se analizan registros de facturación (`customer_id`, `invoice`, `stock_code`) para ingeniería de características agregadas, reglas de asociación y segmentación no supervisada de clientes.


