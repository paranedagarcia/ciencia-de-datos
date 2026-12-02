# Manual de Estudio: Arquitectura, Mecánica Interna y Optimización con Apache Parquet

**Programa Académico:** Ciencia e Ingeniería de Datos  
**Nivel:** Pregrado Avanzado / Postgrado  
**Módulo:** Almacenamiento Distribuido, Formatos Columnares y Optimización de Entrada/Salida (I/O)  

---

## 1. Explicación Intuitiva: La Biblioteca por Filas vs. La Biblioteca por Materias

Para comprender la revolución que supuso el formato **Apache Parquet**, imaginemos una gran oficina de recursos humanos que almacena las fichas de 1 millón de empleados:

* **El enfoque por filas (Formato CSV o Libro de Registro tradicional):**  
  En un archivo CSV, cada fila se escribe completa de izquierda a derecha en una sola línea continua de texto: `ID, Nombre, Edad, Departamento, Salario`.  
  Si un científico de datos necesita calcular únicamente el **salario promedio** de la empresa:
  * El computador está obligado a leer todo el libro desde la primera página. Debe escanear cada ID, cada nombre, cada coma y cada salto de línea simplemente para encontrar el dato del salario.
  * Además, al estar en texto plano, una cifra como `1000000` consume 7 caracteres (7 bytes en memoria/disco) en lugar de los 4 bytes que ocuparía como entero binario.
* **El enfoque columnar de Apache Parquet (Estanterías temáticas con índice):**  
  Parquet reorganiza los datos físicamente por columnas: almacena todos los IDs juntos, todas las edades juntas y todos los salarios juntos en bloques binarios contiguos.
  * Cuando se solicita calcular el salario promedio, el motor analítico ignora por completo las estanterías de IDs, nombres y edades (**Poda de Columnas / *Column Pruning***) y lee exclusivamente la sección donde residen los salarios.
  * Al final del archivo (en el **pie de página o *Footer***), Parquet guarda una ficha con estadísticas: anota el valor mínimo y máximo de cada columna en cada bloque. Si la consulta busca `Salario > 50000` y el bloque indica que su valor máximo es `42000`, el motor salta ese bloque sin transferir ni un solo byte a la memoria (**Empuje de Predicados / *Predicate Pushdown***).

---

## 2. Definición Técnica y Orígenes Arquitectónicos

**Apache Parquet** es un formato de almacenamiento de código abierto, binario, tipado, autodescriptivo y orientado a columnas, concebido específicamente para maximizar la velocidad y eficiencia de consultas en sistemas de procesamiento analítico en línea (**OLAP**) y flujos de trabajo de *Machine Learning*.

* **Génesis:** Fue desarrollado conjuntamente por Twitter y Cloudera, basándose en los principios teóricos del sistema **Dremel de Google** (Melnik et al., 2010: *"Interactive Analysis of Web-scale Datasets"*).
* **Compatibilidad de Modelos:** Su modelo de datos es compatible con marcos de serialización como Apache Thrift, Apache Avro y Protocol Buffers de Google, admitiendo no solo tipos primitivos (enteros, flotantes, cadenas, fechas), sino también estructuras anidadas complejas como arrays, mapas y registros estructurados (`struct`).
* **Integración en el Ecosistema:** Es el formato de almacenamiento estándar y preferido por motores analíticos distribuidos como **Apache Spark**, AWS Redshift Spectrum, Presto/Trino, DuckDB y Google BigQuery, y sirve como capa física subyacente de tecnologías de Lakehouse como **Delta Lake** y **Apache Iceberg**.

---

## 3. Anatomía Interna de un Archivo Parquet: Desglose Físico

A diferencia de un archivo secuencial plano, un archivo `.parquet` posee una topología jerárquica estricta dividida en cuatro niveles estructurales:

```
                     Topología Interna de un Archivo Apache Parquet
 ┌─────────────────────────────────────────────────────────────────────────────────┐
 │ Magic Header: 'PAR1' (4 bytes binarios de identificación)                       │
 ├─────────────────────────────────────────────────────────────────────────────────┤
 │ ROW GROUP 0 (Lote horizontal de registros lógicos, típicamente 128 MB a 1 GB)   │
 │  ┌─────────────────────────┬─────────────────────────┬────────────────────────┐ │
 │  │ Column Chunk A (ID)     │ Column Chunk B (Edad)   │ Column Chunk C (Sueldo)│ │
 │  │ ┌─────────────────────┐ │ ┌─────────────────────┐ │ ┌────────────────────┐ │ │
 │  │ │ Data Page 0 (Dict)  │ │ │ Data Page 0 (RLE)   │ │ │ Data Page 0 (Val)  │ │ │
 │  │ ├─────────────────────┤ │ ├─────────────────────┤ │ ├────────────────────┤ │ │
 │  │ │ Data Page 1 (Vals)  │ │ │ Data Page 1 (Vals)  │ │ │ Data Page 1 (Vals) │ │ │
 │  │ └─────────────────────┘ │ └─────────────────────┘ │ └────────────────────┘ │ │
 │  └─────────────────────────┴─────────────────────────┴────────────────────────┘ │
 ├─────────────────────────────────────────────────────────────────────────────────┤
 │ ⋮   (Row Group 1, Row Group 2... hasta Row Group N)                             │
 ├─────────────────────────────────────────────────────────────────────────────────┤
 │ FILE FOOTER (FileMetaData, Esquema Tipado, Offsets y Column Stats: min, max)    │
 ├─────────────────────────────────────────────────────────────────────────────────┤
 │ 4-byte Footer Length  +  Magic Number Tail: 'PAR1' (4 bytes)                    │
 └─────────────────────────────────────────────────────────────────────────────────┘
```

1. **Encabezado Mágico (*Header*):**  
   Comienza con una secuencia identificadora de 4 bytes binarios: la cadena ASCII `'PAR1'`. Permite que el sistema reconozca de inmediato el archivo como Parquet válido.
2. **Grupos de Filas (*Row Groups*):**  
   Particionan horizontalmente el conjunto de datos en lotes manejables (generalmente configurados entre **128 MB y 1 GB** de datos sin comprimir). Cada grupo de filas contiene los datos correspondientes a un conjunto fijo de registros contiguos.
3. **Fragmentos de Columna (*Column Chunks*):**  
   Dentro de cada grupo de filas, los datos se dividen verticalmente por atributo. Cada columna tiene su propio *Column Chunk*, almacenando contiguamente en disco todos los valores de esa variable para ese grupo de filas.
4. **Páginas de Datos (*Data Pages*):**  
   Es la unidad atómica indivisible de lectura y compresión. Cada *Column Chunk* se descompone en páginas (típicamente de 1 MB) compuestas por:
   * **Page Header:** Metadatos sobre el tipo de codificación, número de registros y longitud en bytes.
   * **Definition Levels & Repetition Levels:** Algoritmo de Dremel que permite codificar valores nulos (`null`) y listas repetidas o anidadas sin costo de espacio redundante.
   * **Data Values:** El arreglo de datos binarios comprimidos.
5. **El Pie de Página (*File Footer* / *FileMetaData*):**  
   **Es el cerebro de Parquet.** Se ubica físicamente al final del archivo para permitir que los procesos escritores transmitan los datos en *streaming* sin conocer de antemano el tamaño final. Contiene:
   * El **esquema formal tipado** (nombres de columnas y tipos de datos: `INT32`, `INT64`, `FLOAT`, `BYTE_ARRAY`, `TIMESTAMP`, etc.).
   * La lista y localización exacta (*byte offsets*) de cada *Row Group* y *Column Chunk*.
   * **Estadísticas por columna (*Column Statistics*):** Por cada fragmento de columna en cada grupo de filas, guarda el número de valores nulos (`null_count`), el número total de registros y los valores **mínimo y máximo (`min_value`, `max_value`)**.
6. **Longitud del Footer y Magic Tail:**  
   Los últimos 4 bytes del archivo cierran con `'PAR1'` precedidos por un entero de 4 bytes que indica la longitud del footer. **Por este motivo, los lectores de Parquet leen primero los últimos bytes del archivo**: inspeccionan el footer, determinan qué grupos de filas y columnas son necesarios para la consulta, y solo entonces van al inicio a buscar los bytes exactos.

---

## 4. Técnicas de Codificación y Compresión Específicas por Columna

Una de las grandes ventajas de almacenar columnas contiguas es la **homogeneidad de tipos**: una columna de edades solo tiene enteros pequeños; una columna de países tiene cadenas repetitivas. Parquet aprovecha esto aplicando esquemas de codificación avanzados antes de la compresión:

```
                               Técnicas de Reducción en Parquet
                                              │
         ┌────────────────────────────────────┴────────────────────────────────────┐
         ▼                                                                         ▼
1. Esquemas de Codificación (Estructural)                                 2. Códecs de Compresión de Bloques
• Dictionary Encoding: Sustituye strings largas por enteros ID breves.     • Snappy: Estándar veloz, bajo consumo de CPU.
• Run-Length Encoding (RLE): Comprime secuencias idénticas consecutivas.    • Zstandard (zstd): Excelente ratio de compresión.
• Delta Encoding: Guarda diferencias numéricas (t₂ - t₁) en series.        • Gzip / LZO / Brotli: Alta densidad para archivo.
```

* **Codificación por Diccionario (*Dictionary Encoding*):**  
  Si una columna de estado civil repite millones de veces `"SOLTERO"`, `"CASADO"`, `"DIVORCIADO"`, Parquet crea un diccionario al inicio de la página (`0: SOLTERO`, `1: CASADO`, `2: DIVORCIADO`) y sustituye cada texto largo por un entero diminuto de 2 bits.
* **Codificación por Longitud de Racha (*Run-Length Encoding - RLE*):**  
  Si tras ordenar los datos aparecen 10.000 ceros consecutivos, en lugar de guardar 10.000 ceros individuales, RLE almacena la tupla `(10000, 0)`. El espacio requerido pasa de 40 KB a unos pocos bytes.
* **Codificación Delta (*Delta Encoding*):**  
  Ideal para marcas de tiempo (*timestamps*) o identificadores crecientes. En lugar de registrar números grandes (`1700000100`, `1700000105`, `1700000112`), registra el valor base y las diferencias relativas (`+5`, `+7`), las cuales ocupan considerablemente menos bits.
* **Compresión por Bloques:**  
  Tras aplicar las codificaciones estructurales, cada página se comprime con algoritmos de bloques. Parquet permite asignar códecs distintos a columnas distintas. Por defecto, Apache Spark utiliza **Snappy** (desarrollado por Google para ofrecer descompresión ultrarrápida con mínimo consumo de CPU), admitiendo también **Zstandard (zstd)** para cargas que priorizan la reducción de costos en la nube.

---

## 5. Los Tres Mecanismos de Optimización en Motores Analíticos

La interacción de Parquet con optimizadores de consultas como **Catalyst en Spark** se fundamenta en tres mecanismos de poda:

```
                          Jerarquía de Poda en Consultas Analíticas
                                              │
         ┌────────────────────────────────────┼────────────────────────────────────┐
         ▼                                    ▼                                    ▼
1. Partition Pruning                 2. Column Pruning                    3. Predicate Pushdown
• Nivel: Carpetas del almacenamiento • Nivel: Fragmentos de columna       • Nivel: Grupos de filas (Row Groups)
• Lee solo /anio=2024/mes=10/        • Lee solo las variables SELECT      • Salta bloques usando min/max
• Ignora el resto del directorio.    • Salta el 90% del ancho del archivo.• Filtra directo en el disco.
```

1. **Poda de Particiones (*Partition Pruning* - Particionamiento tipo Hive):**  
   Al guardar con `partitionBy("anio", "mes")`, Spark organiza los archivos en una jerarquía física de directorios (por ejemplo, `anio=2024/mes=10/part-0.parquet`). Si la consulta SQL filtra por `WHERE anio = 2024 AND mes = 10`, el motor solo lista y abre esa carpeta específica, descartando el resto de los años sin leer un solo metadato.
2. **Poda de Columnas (*Column Pruning*):**  
   Al ejecutar `SELECT edad, salario FROM empleados`, el lector utiliza los punteros del footer para ubicar los *offsets* de esas dos columnas. La cabeza de lectura del disco o la conexión de red hacia Amazon S3 / Azure Data Lake salta físicamente sobre los bytes de las columnas restantes.
3. **Empuje de Predicados (*Predicate Pushdown* / *Data Skipping*):**  
   Si la consulta incluye `WHERE edad > 65`, el motor evalúa la condición contra las estadísticas del footer antes de cargar la página de datos:
   \\[\text{Condición de salto: } \quad \text{max\_value}(\text{edad})_{\text{RowGroup}_k} \le 65 \implies \text{Omitir RowGroup}_k\\]
   Si el valor máximo de ese grupo de filas es 50, se descarta el grupo completo sin descomprimirlo.

---

## 6. Formulación Matemática de la Eficiencia de Entrada/Salida (I/O)

La superioridad analítica de Parquet sobre formatos orientados a filas como CSV puede cuantificarse formalmente analizando el volumen total de bytes transferidos a través del bus de entrada/salida.

Consideremos un conjunto de datos con \\(N\\) observaciones y \\(p\\) atributos, donde una consulta analítica requiere calcular métricas sobre un subconjunto de \\(k\\) variables predictoras (con \\(k \ll p\\)) bajo una condición de filtro \\(\mathcal{C}\\) que solo cumple una fracción \\(\alpha \in (0, 1)\\) de los datos:

### Transferencia de Datos en Formato CSV (Orientado a Filas y Texto Plano):
\\[\text{Transferencia}_{\text{CSV}} = \sum_{i=1}^{N} \sum_{j=1}^{p} \text{LongitudTexto}(x_{ij}) + \text{Delimitadores} \quad \approx \mathcal{O}(N \cdot p)\\]
*El motor no puede saltar columnas ni filas; el 100% de la matriz textual debe ser transferido desde el disco y parseado por la CPU.*

### Transferencia de Datos en Apache Parquet (Columnar Comprimido con Data Skipping):
\\[\text{Transferencia}_{\text{Parquet}} = \sum_{j=1}^{k} \left[ \sum_{g \in \mathcal{G}_{\text{activas}}} \text{BytesBinarios}(C_{j, g}) \cdot (1 - \text{CR}_j) \right] + \text{Bytes}(\text{Footer})\\]

#### Explicación Simple de sus Componentes y Argumentos:
* **\\(k\\):** Cantidad de columnas estrictamente seleccionadas; las \\(p - k\\) columnas no consultadas representan **cero bytes transferidos**.
* **\\(\mathcal{G}_{\text{activas}}\\):** Subconjunto de *Row Groups* cuyos rangos \\([\text{min}_j, \text{max}_j]\\) intersectan la condición de búsqueda \\(\mathcal{C}\\); los bloques disjuntos son omitidos en almacenamiento.
* **\\(\text{CR}_j\\) (*Compression Ratio*):** Tasa de compresión específica de la columna \\(j\\) lograda por RLE, diccionarios y Snappy (típicamente entre \\(0,60\\) y \\(0,85\\) de reducción).
* **\\(\text{Bytes}(\text{Footer})\\):** Pequeño sobrecosto fijo de metadatos (unos pocos kilobytes) que permite planificar toda la operación de lectura previa.

---

## 7. Implementación Práctica en Python (PySpark) y Diagnóstico de Catalyst

El siguiente script en PySpark demuestra cómo interactuar con archivos Parquet, escribir particiones optimizadas y verificar mediante el método `explain()` que el motor Catalyst está aplicando activamente el empuje de predicados (*Predicate Pushdown*):

```python
"""
Módulo Académico: Ingesta, Particionamiento y Predicate Pushdown en Parquet con PySpark.
Programa: Ciencia e Ingeniería de Datos.
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType

# 1. Inicialización de la sesión Spark (optimizado con Tungsten)
spark = SparkSession.builder \
    .appName("Dominando_Apache_Parquet") \
    .master("local[*]") \
    .config("spark.sql.parquet.compression.codec", "snappy") \
    .getOrCreate()

# 2. Definición formal del esquema tipado (Schema-on-Write)
esquema_empleados = StructType([
    StructField("id", IntegerType(), nullable=False),
    StructField("departamento", StringType(), nullable=True),
    StructField("edad", IntegerType(), nullable=True),
    StructField("salario", DoubleType(), nullable=True),
    StructField("anio", IntegerType(), nullable=False)
])

# 3. Creación de datos de muestra
datos = [
    (1, "Ingenieria", 28, 45000.0, 2023),
    (2, "Finanzas",   42, 62000.0, 2023),
    (3, "Ingenieria", 35, 58000.0, 2024),
    (4, "Salud",        50, 71000.0, 2024),
    (5, "Finanzas",   24, 38000.0, 2024)
]

df = spark.createDataFrame(datos, schema=esquema_empleados)

# 4. Escritura optimizada con particionamiento tipo Hive (Partition Pruning)
# Repartition evita la creación de múltiples archivos pequeños (Small Files Problem)
(df.repartition(2)
   .write
   .mode("overwrite")
   .partitionBy("anio")
   .parquet("/tmp/almacen_parquet/empleados/"))

# 5. Lectura analítica con Poda de Columnas y Empuje de Predicados
# Solo solicitamos 'salario' y filtramos por 'edad'
df_parquet = spark.read.parquet("/tmp/almacen_parquet/empleados/")

df_consulta = df_parquet.select("salario") \
                        .filter((col("edad") > 30) & (col("anio") == 2024))

# 6. Inspección del Plan Físico de Catalyst para verificar Data Skipping
print("=" * 70)
print("--- PLAN DE EJECUCIÓN FÍSICO DE APACHE SPARK (CATALYST) ---")
df_consulta.explain(mode="formatted")
print("=" * 70)

# Al inspeccionar el nodo 'FileScan parquet' en la consola, se observará:
# 1. 'PartitionFilters: [isnotnull(anio#...), (anio#... = 2024)]' -> Partition Pruning
# 2. 'PushedFilters: [GreaterThan(edad,30)]' -> Predicate Pushdown en disco
# 3. 'ReadSchema: struct<salario:double>' -> Column Pruning
```

---

## 8. Análisis del Artefacto Gráfico Publicado en Studio (`arquitectura_apache_parquet.png`)

En tu panel de **Studio** se encuentra disponible el artefacto visual **`arquitectura_apache_parquet.png`**, el cual resume de forma didáctica la estructura del formato:

```
        Panel 1: Disposición Física (Filas vs Columnas)     Panel 2: Anatomía de un Archivo Parquet
   ┌──────────────────────────────────────────────────┐   ┌──────────────────────────────────────────────────┐
   │ CSV (Row-Major): Registro por fila               │   │ [Header 'PAR1'] (4 bytes)                        │
   │  Fila 0: [ID: 1][Edad: 25][Sueldo: 2100]         │   ├──────────────────────────────────────────────────┤
   │  Fila 1: [ID: 2][Edad: 38][Sueldo: 3400]         │   │ ROW GROUP 0 (ej. 128 MB de registros)            │
   │  (Para ver Sueldo, se debe leer toda la fila)    │   │  [Chunk A: ID] [Chunk B: Edad] [Chunk C: Sueldo] │
   │                                                  │   │  (Páginas de datos con RLE / Dict / Snappy)      │
   │ Parquet (Column-Major): Atributos contiguos      │   ├──────────────────────────────────────────────────┤
   │  Col ID:                             │   │ ⋮   (Row Group 1 ... Row Group N)                │
   │  Col Edad:                        │   ├──────────────────────────────────────────────────┤
   │  Col Sueldo:                   │   │ FILE FOOTER (FileMetaData, Schema, Offsets       │
   │  (Column Pruning: salta ID y Edad físicamente)   │   │  y Column Statistics: min, max, null_count)      │
   └──────────────────────────────────────────────────┘   └──────────────────────────────────────────────────┘
```

1. **Panel 1 (Disposición Física en Disco):**  
   * **Sección A (Almacenamiento por Filas - CSV / Avro):** Muestra cómo los registros completos están encadenados. Si una consulta analítica requiere únicamente la variable `Sueldo`, el cabezal de lectura debe atravesar todas las cadenas y caracteres intermedios de `ID` y `Edad`.
   * **Sección B (Almacenamiento Columnar - Parquet):** Muestra las variables almacenadas en bloques homogéneos independientes. La flecha morada destaca la **Poda de Columnas (*Column Pruning*)**, donde el motor realiza una lectura limpia y directa de la columna `Sueldo`, saltando el resto.
2. **Panel 2 (Anatomía Interna del Archivo):**  
   * Detalla la jerarquía interna: el *Magic Header* (`PAR1`), los *Row Groups* con sus *Column Chunks* y *Data Pages*, y el **File Footer** al pie del archivo.
   * La anotación dorada inferior ilustra el principio de acceso reverso: los motores leen primero el footer para cargar los metadatos y rangos `[min, max]`, permitiendo omitir bloques enteros en disco (**Predicate Pushdown**) antes de procesar los datos reales.

---

## 9. Cuadro Síntesis para el Diseñador de Arquitecturas de Datos

| Criterio Técnico | CSV / JSON | Apache Parquet |
| :--- | :--- | :--- |
| **Orientación de almacenamiento** | Por filas (*Row-Major*). | **Por columnas (*Column-Major*)**. |
| **Codificación de datos** | Texto plano sin tipado (ASCII / UTF-8). | **Binario autodescriptivo con esquema embebido**. |
| **Inferencia de tipos (*Schema*)** | Costosa en CPU; propensa a fallos en tiempo de ejecución. | **Estricta y embebida en metadatos del footer**. |
| **Compresión** | Externa (Gzip de archivo completo, no divisible). | **Interna por columna (Snappy, Zstd, Gzip, RLE, Diccionarios)**. |
| **Optimización de consultas** | Ninguna (escaneo completo obligatorio). | **Poda de Columnas + Empuje de Predicados (*Data Skipping*)**. |
| **Gobernanza / ACID** | Ninguna. | Base física para capas transaccionales (**Delta Lake / Iceberg**). |
| **Carga de trabajo recomendada** | Exportación de pequeños resúmenes a usuarios de Excel. | **Grandes lagos de datos, ETL distribuido en Spark y Data Science**. |

***

*(Nota: La ilustración didáctica **`arquitectura_apache_parquet.png`** ya se encuentra generada y disponible para su visualización y consulta en tu panel de Studio).*

***

💡 ¿Te gustaría que exploremos cómo optimizar las particiones de Parquet para evitar el problema de los archivos pequeños (*Small Files Problem*) mediante el uso de comandos de compactación física y **Z-Ordering** en Delta Lake?