---
id: formatos
title: "​📦 Formatos de datos"
sidebar_label: "​📦 Formatos de datos"
description: "Formatos de almacenamiento eficientes para Ciencia e Ingeniería de Datos"
hide_title: true
---

## **Formatos de almacenamiento**


Para comprender por qué la industria de la ciencia de datos ha dejado atrás los archivos CSV (*Comma-Separated Values*) en favor de formatos binarios modernos, resulta útil recurrir a una analogía cotidiana:

* **El archivo CSV (La carta manuscrita):**  
  Un archivo CSV es texto plano sin formato. Es como enviar una carta mecanografiada en una hoja continua:
  * Si deseas consultar únicamente la columna de "Salario" de 1 millón de empleados, tu computador se ve obligado a **leer cada una de las letras de todas las filas y columnas anteriores** solo para encontrar dónde están las comas y los saltos de línea.
  * Como todo está guardado como texto, el número `1000000` ocupa 7 bytes (un byte por carácter) en lugar de los 4 bytes que ocuparía como entero binario de 32 bits.
  * No existe registro del tipo de dato: el programa debe "adivinar" (*schema inference*) si una columna es fecha, número o texto cada vez que abre el archivo, duplicando el tiempo de cómputo y generando errores si encuentra un texto inesperado.
* **Los Formatos Binarios Modernos (La biblioteca modular indexada):**  
  Formatos como **Parquet** o **Arrow/Feather** organizan la información en bloques binarios compactos. Guardan los datos agrupados por **columnas** contiguas en lugar de filas, incorporan un **índice de metadatos con el tipo exacto de cada variable** y almacenan resúmenes estadísticos (mínimos y máximos).  
  Si pides el promedio de una sola variable, el sistema salta de forma instantánea al estante exacto donde reside esa columna y la carga en memoria sin tocar el resto de los datos.


### Formato CSV
**Los Grandes Cuellos de Botella del Formato CSV**

Aunque el formato CSV es universal y legible por humanos, presenta deficiencias estructurales críticas para flujos de trabajo de análisis y aprendizaje automático:

1. **Ausencia de Esquema Tipado (*Schema-less*):** CSV no encapsula metadatos sobre los tipos de variables; obliga al motor analítico (Pandas, PySpark, Polars) a escanear filas completas para inferir si una columna es entera, flotante o textual, incurriendo en sobrecostos de CPU y riesgos de corrupción de tipos.
2. **Orientación por Filas (*Row-Major*):** En CSV, los atributos contiguos de un registro se graban uno tras otro. Los modelos de Machine Learning típicamente operan sobre subconjuntos de columnas (*features*). Leer una sola columna en CSV exige deserializar toda la matriz bidimensional del archivo.
3. **Ineficiencia en Espacio e Imposibilidad de Poda (*Data Skipping*):** Al no ser binario ni almacenar estadísticas internas por bloque, no permite saltar registros irrelevantes (*predicate pushdown*); el 100% del archivo debe ser transferido a través del bus de datos o la red.
4. **No es divisible de forma segura (*Splittability* restringida):** Un archivo CSV comprimido externamente con algoritmos como Gzip estándar no se puede dividir en bloques paralelos independientes (*unsplittable*), anulando el procesamiento concurrente distribuido en clústeres como Apache Spark.



### Taxonomía de Formatos 
**Alternativas de Alto Rendimiento**

En la ingeniería de datos moderna, los formatos de archivo se categorizan según su **disposición física de memoria**, su **modelo de serialización** y sus **casos de uso analíticos**:

```
                       Taxonomía de Formatos de Almacenamiento en Data Science
                                                  │
         ┌────────────────────────────────────────┼────────────────────────────────────────┐
         ▼                                        ▼                                        ▼
1. Almacenamiento Columnar               2. En Memoria / IPC                      3. Formatos Transaccionales
   en Disco (OLAP)                          (Zero-Copy / Rendimiento RAM)            (Open Table Formats / Lakehouse)
• Apache Parquet (Estándar de facto)     • Apache Arrow / Feather                 • Delta Lake (Parquet + _delta_log)
• Apache ORC (Ecosistemas Hive/Trino)    • Formato columnar en RAM                • Apache Iceberg
• Lectura ultrarrápida de features       • Intercambio Python <-> R <-> Rust      • Transacciones ACID y Time Travel
```



#### A. Apache Parquet 
**El Estándar de Facto para Cargas Analíticas (OLAP)**

Apache Parquet es un formato de archivo binario, autodescriptivo y orientado a columnas, diseñado originalmente según la arquitectura Dremel de Google.

* **Mecánica Columnar Interna:** Los datos se estructuran en unidades jerárquicas denominadas **Row Groups** (grupos de filas, típicamente de 128 MB a 1 GB), dentro de los cuales cada columna se almacena en bloques contiguos llamados **Column Chunks** divididos en páginas con sus propios metadatos.
* **Compresión Adaptativa por Columna:** Al reunir datos del mismo tipo en una región contigua, Parquet aplica esquemas de codificación avanzados (*Run-Length Encoding*, *Dictionary Encoding*, *Delta Encoding*) combinados con algoritmos de compresión rápida como **Snappy, Zstandard (zstd) o Gzip**.
* **Poda de Columnas (*Column Pruning*):** Si un dataset contiene 200 columnas y tu modelo de regresión solo entrena con 5, el lector lee del disco estrictamente los bytes correspondientes a esas 5 variables, ignorando el 97.5% del volumen de datos restante.
* **Empuje de Predicados (*Predicate Pushdown*):** En el pie de página (*footer*) de cada archivo, Parquet guarda el valor mínimo y máximo de cada columna por bloque. Si se ejecuta una consulta con `WHERE edad > 60` y el bloque indica `max(edad) = 45`, el motor analítico salta el bloque entero sin transferir ni un byte hacia la memoria.
* **Adopción:** Es el formato por defecto en Apache Spark, PySpark, DuckDB y AWS S3 Analytics.



#### B. Apache Arrow y Feather
**El Estándar para Intercambio en Memoria y Carga Cero-Copia**

Mientras Parquet está diseñado para maximizar la eficiencia y compresión sobre el almacenamiento persistente en disco, **Apache Arrow** fue creado para resolver el cuello de botella del procesamiento dentro de la memoria RAM.

* **Feather (Arrow IPC File Format):** Es la representación directa en disco del formato columnar en memoria de Apache Arrow.
* **Lectura Cero-Copia (*Zero-Copy Deserialization*):** A diferencia de CSV (que debe transformar texto en strings de CPython, y luego en arrays) o Parquet (que debe descomprimir y decodificar páginas), un archivo Feather puede ser mapeado a la memoria RAM mediante llamadas del sistema operativo (`mmap`). El DataFrame de Pandas o Polars apunta directamente a los mismos bytes físicos del disco sin realizar copias ni transformaciones de estructuras de datos.
* **Interoperabilidad Políglota:** Permite compartir matrices de datos entre procesos de Python, R, C++ y Rust compartiendo punteros de memoria, eliminando por completo la latencia de serialización y deserialización.



#### C. Apache ORC (Optimized Row Columnar)

Desarrollado en el ecosistema Apache Hadoop y Apache Hive, ORC es un formato columnar binario competidor directo de Parquet.

* **Ventajas Técnicas:** Divide los datos en bandas independientes (*stripes*) de aproximadamente 250 MB con índices ligeros integrados cada 10.000 filas. Cuenta con un lector vectorizado (*vectorized reader*) nativo que procesa lotes de filas (típicamente 1.024 a la vez) aprovechando las instrucciones SIMD del procesador.
* **Uso:** Es el formato predilecto cuando la infraestructura analítica se basa intensivamente en **Apache Hive, Presto o Trino**.



#### D. Apache Avro
**El Estándar para Transmisión de Eventos y Streaming (Fila Binaria)**

A diferencia de Parquet y ORC, **Apache Avro** es un formato binario **orientado a filas** (*Row-Major*).

* **¿Por qué existe si es por filas?** En arquitecturas de ingesta en tiempo real (como Apache Kafka), los sistemas operan registrando eventos unitarios completos a alta frecuencia. Escribir fila a fila en un formato columnar es costoso porque exigiría reescribir todo el archivo; en Avro, cada registro nuevo se añade de forma secuencial al final.
* **Contratos de Esquema Estrictos:** El esquema se define formalmente en un archivo JSON independiente que acompaña o precede a los datos binarios, permitiendo la evolución de versiones del esquema (*schema evolution*) sin corromper canalizaciones históricas.



#### E. Formatos de Tabla Abierta 
**(*Open Table Formats / Lakehouse*): Delta Lake, Iceberg y Hudi**

En proyectos avanzados de Ciencia de Datos y MLOps, no solo se necesita eficiencia en un archivo individual, sino fiabilidad sobre un directorio de miles de archivos.

* **Delta Lake / Apache Iceberg:** No sustituyen a Parquet; son una **capa de gestión de tablas construida sobre archivos Parquet**.
* **Beneficios:** Añaden un registro transaccional (*_delta_log*) que proporciona **propiedades ACID**, reversión de versiones (*Time Travel* para reproducir con exactitud el dataset con el que se entrenó un modelo en el pasado) y comandos como `OPTIMIZE` y `VACUUM` para compactar y limpiar archivos huérfanos.





### Comparativo multidimensional

| Formato | Tipo de Disposición | Codificación | Soporte de Esquema | Compresión Típica | *Predicate Pushdown* | Velocidad de Lectura | Caso de Uso Primario en Data Science |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **CSV** | Filas (*Row-Major*) | Texto plano (ASCII/UTF-8) | No (inferencia costosa) | Ninguna (o Gzip no divisible) | No (lectura total obligada) | Muy lenta (cuello de botella de parseo) | Intercambio de muestras diminutas (< 50 MB) o inspección visual rápida. |
| **Apache Parquet** | Columnas (*Column-Major*) | Binaria autodescriptiva | Sí (estricto en metadatos) | Alta (Snappy, Zstd, Gzip por columna) | **Sí** (vía estadísticas en footer) | **Extremadamente rápida** en queries analíticas | **Almacenamiento estándar en Data Lakes, ETLs y entrenamiento en ML/Spark**. |
| **Feather / Arrow** | Columnas (Arrow IPC) | Binaria de mapeo directo | Sí (embebido en cabecera) | Ligera / Opcional (prioriza velocidad) | Limitado (prioriza mapeo directo) | **Ultra rápida (Cero-Copia en RAM)** | **Persistencia temporal entre scripts de Python/R y dataframes en memoria RAM**. |
| **Apache ORC** | Columnas (*Stripes*) | Binaria autodescriptiva | Sí (integrado en el archivo) | Muy alta (Zlib, Snappy, LZO) | **Sí** (índices de banda) | Muy rápida (lector vectorizado) | Almacenamiento en infraestructuras con Apache Hive, Presto o Trino. |
| **Apache Avro** | Filas (*Row-Major*) | Binaria compacta | Sí (contrato JSON estricto) | Media (Deflate, Snappy) | No (requiere leer la fila completa) | Rápida para escrituras secuenciales | Ingesta de streaming (Kafka), arquitecturas de eventos y RPC. |
| **Delta Lake** | Tablas (Parquet + Log) | Binaria + JSON de transacciones | Sí (validación y evolución ACID) | La misma de Parquet | **Sí** (Z-Order, Data Skipping y particiones) | Óptima con archivos compactados | **Data Lakehouses empresariales, almacenes de features y auditoría de datasets**. |



### Benchmark

El siguiente script en Python utiliza `pandas` y `pyarrow` para generar un conjunto de datos realista de 150.000 registros con tipos heterogéneos (enteros, flotantes, cadenas de texto y booleanos), midiendo de manera empírica el tamaño físico en disco y la latencia de carga en memoria RAM:

<details>
<summary>🖥️ Comparativa entre formatos de archivos</summary>

```python showLineNumbers
"""
Benchmark Empírico de Formatos de Almacenamiento y Generación Gráfica.
Programa: Ciencia e Ingeniería de Datos.
"""

import os
import sys
import time
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Renderizado en modo headless (sin interfaz gráfica de escritorio)
import matplotlib.pyplot as plt

# ==============================================================================
# 1. GENERACIÓN DEL DATASET EXPERIMENTAL (150.000 OBSERVACIONES HETEROGÉNEAS)
# ==============================================================================
np.random.seed(42)
n_rows = 150_000

# Creamos un conjunto de datos realista con enteros, flotantes, cadenas y booleanos
data = {
    'id': np.arange(n_rows),
    'edad': np.random.randint(18, 80, size=n_rows),
    'salario': np.random.normal(50000, 15000, size=n_rows).round(2),
    'departamento': np.random.choice(['Tech', 'Salud', 'Educacion', 'Finanzas', 'Comercio'], size=n_rows),
    'activo': np.random.choice([True, False], size=n_rows),
    'calificacion': np.random.uniform(1.0, 5.0, size=n_rows).round(3)
}
df = pd.DataFrame(data)

# Rutas de almacenamiento temporal
ruta_csv = 'benchmark_datos.csv'
ruta_parquet = 'benchmark_datos.parquet'
ruta_feather = 'benchmark_datos.feather'

# ==============================================================================
# 2. MEDICIÓN DE HUELLA FÍSICA EN DISCO Y TIEMPOS DE I/O
# ==============================================================================

# A) Formato CSV (Texto Plano por Filas)
t0 = time.time()
df.to_csv(ruta_csv, index=False)
t_escritura_csv = time.time() - t0
tamano_csv = os.path.getsize(ruta_csv) / (1024 * 1024)  # Megabytes

# B) Formato Apache Parquet (Binario Columnar Comprimido con Snappy)
t0 = time.time()
df.to_parquet(ruta_parquet, engine='pyarrow', compression='snappy', index=False)
t_escritura_parquet = time.time() - t0
tamano_parquet = os.path.getsize(ruta_parquet) / (1024 * 1024)

# C) Formato Feather / Apache Arrow IPC (Representación Directa en RAM)
t0 = time.time()
df.to_feather(ruta_feather)
t_escritura_feather = time.time() - t0
tamano_feather = os.path.getsize(ruta_feather) / (1024 * 1024)

# Mediciones de Velocidad de Carga en Memoria RAM
t0 = time.time()
_ = pd.read_csv(ruta_csv)
t_lectura_csv = (time.time() - t0) * 1000  # Milisegundos

t0 = time.time()
_ = pd.read_parquet(ruta_parquet, engine='pyarrow')
t_lectura_parquet = (time.time() - t0) * 1000  # Milisegundos

t0 = time.time()
_ = pd.read_feather(ruta_feather)
t_lectura_feather = (time.time() - t0) * 1000  # Milisegundos

# Limpieza de archivos temporales
for f in [ruta_csv, ruta_parquet, ruta_feather]:
    if os.path.exists(f):
        os.remove(f)

# ==============================================================================
# 3. REPORTE CUANTITATIVO EN CONSOLA
# ==============================================================================
ahorro_parquet = (1.0 - (tamano_parquet / tamano_csv)) * 100.0
ahorro_feather = (1.0 - (tamano_feather / tamano_csv)) * 100.0
aceleracion_parquet = t_lectura_csv / t_lectura_parquet
aceleracion_feather = t_lectura_csv / t_lectura_feather

print("=" * 82)
print(f"{'Formato':<22} | {'Tamaño Disco (MB)':<18} | {'Lectura en RAM (ms)':<20} | {'Ahorro Espacio'}")
print("-" * 82)
print(f"{'1. CSV (Texto Plano)':<22} | {tamano_csv:<18.2f} | {t_lectura_csv:<20.1f} | Base (0,0%)")
print(f"{'2. Parquet (Snappy)':<22} | {tamano_parquet:<18.2f} | {t_lectura_parquet:<20.1f} | -{ahorro_parquet:.1f}%")
print(f"{'3. Feather (Arrow IPC)':<22} | {tamano_feather:<18.2f} | {t_lectura_feather:<20.1f} | -{ahorro_feather:.1f}%")
print("=" * 82)
print(f"-> Aceleración Parquet:  {aceleracion_parquet:.1f}x más rápido que CSV al cargar en memoria.")
print(f"-> Aceleración Feather:  {aceleracion_feather:.1f}x más rápido que CSV (Lectura Cero-Copia).")

# ==============================================================================
# 4. GENERACIÓN DE LA FIGURA COMPARATIVA EN MATPLOTLIB
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.6), facecolor='white')

formatos = ['CSV\n(Texto Plano)', 'Parquet\n(Snappy)', 'Feather\n(Arrow IPC)']
tamanos = [tamano_csv, tamano_parquet, tamano_feather]
tiempos_lectura = [t_lectura_csv, t_lectura_parquet, t_lectura_feather]
colores = ['#4d4d4d', '#0072b2', '#009e73']  # Paleta accesible (Gris, Azul, Verde)

# --- Panel 1: Huella de Almacenamiento en Disco (MB) ---
ax1.set_facecolor('white')
barras1 = ax1.bar(formatos, tamanos, color=colores, width=0.55, edgecolor='black', linewidth=0.8)
ax1.set_ylabel('Espacio Físico en Disco (MB)', fontsize=11, fontweight='bold')
ax1.set_ylim(0, max(tamanos) * 1.25)
ax1.set_title(f"1. Huella en Disco (150.000 Registros)\nParquet Reduce el Espacio en un {ahorro_parquet:.1f}%",
              fontsize=11.5, fontweight='bold', pad=12)
ax1.grid(axis='y', linestyle=':', alpha=0.5)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# Etiquetas de valores sobre cada barra
for bar in barras1:
    h = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width() / 2.0, h + 0.12,
             f"{h:.2f} MB", ha='center', va='bottom', fontsize=10, fontweight='bold')

# --- Panel 2: Latencia de Lectura hacia Memoria RAM (ms) ---
ax2.set_facecolor('white')
barras2 = ax2.bar(formatos, tiempos_lectura, color=colores, width=0.55, edgecolor='black', linewidth=0.8)
ax2.set_ylabel('Tiempo de Lectura y Carga en RAM (ms)', fontsize=11, fontweight='bold')
ax2.set_ylim(0, max(tiempos_lectura) * 1.25)
ax2.set_title(f"2. Deserialización hacia Memoria RAM\nFeather Carga {aceleracion_feather:.1f}× Más Rápido que CSV",
              fontsize=11.5, fontweight='bold', pad=12)
ax2.grid(axis='y', linestyle=':', alpha=0.5)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

for bar in barras2:
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width() / 2.0, h + 2.0,
             f"{h:.1f} ms", ha='center', va='bottom', fontsize=10, fontweight='bold')

# Título global y pie de fuente
fig.suptitle("Manual de Estudio: Benchmark Empírico de Eficiencia entre Formatos de Archivos",
             fontsize=13, fontweight='bold', y=0.98)
fig.text(0.08, 0.02, "Fuente: Benchmark experimental en Python 3.12 con librerías PyArrow y Pandas.",
         fontsize=8.5, color='#666666', style='italic')

plt.tight_layout(rect=[0, 0.05, 1, 0.94])

# Guardar figura en disco
plt.savefig('comparativa_formatos_almacenamiento.png', dpi=200, bbox_inches='tight')
plt.close(fig)

print("\nVisualización gráfica guardada exitosamente como 'comparativa_formatos_almacenamiento.png'.")
```
</details>





1. **Panel 1 (Huella de Almacenamiento en Disco):**  
   * El archivo CSV ocupa **7,14 MB** debido a la representación carácter por carácter de cada cifra decimal y cadena de texto.
   * **Parquet comprime el dataset a solo 3,49 MB (-51,1% de reducción)** gracias a la codificación especializada por columnas.
   * **Feather ocupa 3,85 MB**, logrando una compresión similar sin perder la estructura orientada a memoria.
2. **Panel 2 (Tiempo de Lectura y Carga en RAM):**  
   * CSV requiere **115,7 ms**, penalizado por la conversión línea por línea de cadenas de caracteres a objetos numéricos de bajo nivel.
   * Parquet reduce la latencia a **46,3 ms** (un \\(2,5\times\\) más veloz) al leer directamente tipos binarios comprimidos.
   * **Feather / Arrow pulveriza el tiempo bajando a 14,7 ms (un \\(7,9\times\\) más rápido que CSV)**, demostrando el poder del mapeo directo en memoria sin deserialización.



### Guía de decisión

1. **Si estás guardando datasets de entrenamiento o tablas analíticas en disco o en la nube (S3, ADLS, GCS):**  
   * Utiliza **Apache Parquet** (con compresión `snappy` o `zstd`).
2. **Si estás compartiendo datasets intermedios entre pasos de un pipeline en la misma máquina o en memoria:**  
   * Utiliza **Feather (Arrow)** para obtener transferencias cero-copia a velocidad de bus de memoria.
3. **Si necesitas gobernanza empresarial, transacciones ACID y versionado de datos (*Time Travel*):**  
   * Utiliza **Delta Lake** (o Apache Iceberg).
4. **Si estás ingiriendo flujos continuos en tiempo real con Kafka:**  
   * Utiliza **Apache Avro**.
5. **¿Cuándo utilizar CSV?**  
   * Exclusivamente para exportaciones pequeñas destinadas a usuarios finales de negocio que requieran abrir el archivo en hojas de cálculo como Microsoft Excel.

