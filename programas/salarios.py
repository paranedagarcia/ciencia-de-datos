# ==============================================================================
# 1. IMPORTACIÓN DE BIBLIOTECAS
# ==============================================================================
# Importamos 'pandas' bajo el alias estándar 'pd' para la manipulación de datos tabulares (DataFrames)[cite: 1, 12].
import pandas as pd
# Importamos 'numpy' como 'np' para soporte de operaciones numéricas y manejo de valores nulos (NaN)[cite: 7].
import numpy as np
# Importamos 'matplotlib.pyplot' y 'seaborn' para la generación de gráficos estadísticos[cite: 3].
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración estética global para las visualizaciones (fondo limpio y cuadrícula suave)
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# ==============================================================================
# 2. INGESTA Y CARGA DE DATOS DESDE URL
# ==============================================================================
# Definimos la URL donde se aloja el archivo CSV (Comma-Separated Values)[cite: 1].
url = 'https://patricioaraneda.cl/public/Salaries.csv'

# Utilizamos pd.read_csv() para descargar y estructurar el archivo directamente en un DataFrame.
# El parámetro low_memory=False evita advertencias si algunas columnas tienen tipos de datos mixtos.
df = pd.read_csv(url, low_memory=False)

print("=== 1. DIMENSIONES E INSPECCIÓN INICIAL ===")
# El atributo .shape devuelve una tupla (filas, columnas) que indica el tamaño del dataset[cite: 1, 3].
print(f"Dimensiones del dataset: {df.shape[0]} registros (filas) y {df.shape[1]} variables (columnas).\n")

# El método .head(5) muestra las primeras 5 filas para verificar que las cabeceras y datos se cargaron bien[cite: 3, 5].
print("Primeras 5 filas del DataFrame:")
print(df.head(5))
print("-" * 80)

# ==============================================================================
# 3. DIAGNÓSTICO DE TIPOS DE DATOS Y VALORES FALTANTES (CALIDAD DE DATOS)
# ==============================================================================
print("\n=== 2. ESTRUCTURA, TIPOS DE DATOS Y NULOS ===")
# El método .info() entrega un resumen técnico: nombres de columnas, conteo de valores no nulos y tipo de dato[cite: 3].
df.info()

# Calculamos explícitamente la cantidad de valores nulos (NaN) por columna usando .isnull().sum()[cite: 5].
print("\nConteo de valores nulos por columna:")
print(df.isnull().sum())
print("-" * 80)

# ==============================================================================
# 4. LIMPIEZA Y PREPROCESAMIENTO DE VARIABLES NUMÉRICAS
# ==============================================================================
# En datasets reales de salarios (como el clásico SF Salaries), columnas monetarias como 'BasePay'
# pueden venir contaminadas con textos como 'Not Provided', haciendo que Pandas las lea como texto ('object').
columnas_salariales = ['BasePay', 'OvertimePay', 'OtherPay', 'Benefits', 'TotalPay', 'TotalPayBenefits']

for col in columnas_salariales:
    if col in df.columns:
        # pd.to_numeric() fuerza la conversión a número flotante (float).
        # El argumento errors='coerce' transforma cualquier texto no numérico en NaN (nulo válido)[cite: 7].
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Normalizamos los títulos de los cargos ('JobTitle') a mayúsculas y eliminamos espacios extra
# para evitar que "Chief of Police" y "CHIEF OF POLICE" se cuenten como cargos distintos.
if 'JobTitle' in df.columns:
    df['JobTitle_Clean'] = df['JobTitle'].astype(str).str.strip().str.upper()

# ==============================================================================
# 5. ESTADÍSTICA DESCRIPTIVA DE LOS SALARIOS
# ==============================================================================
print("\n=== 3. RESUMEN ESTADÍSTICO DE COMPENSACIONES ===")
# El método .describe() calcula métricas clave para variables numéricas:
# count (conteo), mean (promedio), std (desviación estándar), min (mínimo), cuartiles (25%, 50%, 75%) y max (máximo)[cite: 1, 3].
resumen_estadistico = df[columnas_salariales].describe().T # .T transpone la tabla para leerla mejor
print(resumen_estadistico[['count', 'mean', 'std', 'min', '50%', 'max']])

# Detalle específico sobre TotalPayBenefits (Compensación Total: Salario Base + Horas Extra + Beneficios)
col_objetivo = 'TotalPayBenefits'
sal_max = df[col_objetivo].max()
sal_min = df[col_objetivo].min()
sal_mean = df[col_objetivo].mean()
sal_median = df[col_objetivo].median()

print(f"\nAnálisis puntual sobre '{col_objetivo}':")
print(f" -> Salario Máximo registrado:   ${sal_max:,.2f}")
print(f" -> Salario Mínimo registrado:   ${sal_min:,.2f} (Nota: valores negativos suelen indicar ajustes contables)")
print(f" -> Salario Promedio (Media):    ${sal_mean:,.2f}")
print(f" -> Salario Mediano (Percentil 50): ${sal_median:,.2f}")
print("-" * 80)

# ==============================================================================
# 6. ANÁLISIS POR CARGO (AGRUPACIONES Y RANKINGS)
# ==============================================================================
print("\n=== 4. RANKING DE CARGOS (MEJORES Y PEORES SUELDOS) ===")

# Filtramos registros con compensación mayor a 0 para evitar distorsiones por registros inactivos o ajustes contables
df_valido = df[df[col_objetivo] > 0]

# Agrupamos por 'JobTitle_Clean' usando .groupby() y calculamos el promedio ('mean') y la frecuencia ('count')[cite: 2, 8].
ranking_cargos = df_valido.groupby('JobTitle_Clean')[col_objetivo].agg(
    Cantidad_Empleados='count',
    Salario_Promedio='mean',
    Salario_Maximo='max'
).reset_index()

# Para que el ranking sea estadísticamente representativo y no esté sesgado por un cargo único de una sola persona,
# filtramos cargos que tengan al menos 5 empleados registrados (puedes ajustar este umbral).
cargos_representativos = ranking_cargos[ranking_cargos['Cantidad_Empleados'] >= 5]

# Ordenamos de mayor a menor (.sort_values) para obtener el Top 10 mejores pagados
top_10_mejores = cargos_representativos.sort_values(by='Salario_Promedio', ascending=False).head(10)

# Ordenamos de menor a mayor para obtener el Top 10 con menores remuneraciones promedio
top_10_peores = cargos_representativos.sort_values(by='Salario_Promedio', ascending=True).head(10)

print("TOP 10 CARGOS CON MEJOR SALARIO PROMEDIO (Mínimo 5 empleados):")
print(top_10_mejores.to_string(index=False))

print("\nTOP 10 CARGOS CON MENOR SALARIO PROMEDIO (Mínimo 5 empleados):")
print(top_10_peores.to_string(index=False))

# ==============================================================================
# 7. EVOLUCIÓN TEMPORAL (SI EXISTE LA COLUMNA 'Year')
# ==============================================================================
if 'Year' in df.columns:
    print("\n=== 5. EVOLUCIÓN SALARIAL POR AÑO ===")
    evolucion_anual = df_valido.groupby('Year')[col_objetivo].agg(['count', 'mean', 'median'])
    print(evolucion_anual)
print("-" * 80)

# ==============================================================================
# 8. VISUALIZACIÓN GRÁFICA DEL EDA
# ==============================================================================
# Creamos una figura compuesta por 3 subgráficos (1 fila superior ancha y 2 inferiores)
fig = plt.figure(figsize=(15, 12))
fig.suptitle('Análisis Exploratorio de Datos (EDA) - Estructura Salarial', fontsize=16, fontweight='bold')

# --- GRÁFICO 1: Distribución de Salarios (Histograma + Curva de Densidad KDE) ---
ax1 = plt.subplot(2, 1, 1)
sns.histplot(df_valido[col_objetivo], bins=50, kde=True, color='#2b5c8f', ax=ax1)
# Trazamos líneas verticales para comparar la Media (sensible a valores extremos) vs Mediana (robusta)
ax1.axvline(sal_mean, color='red', linestyle='--', linewidth=2, label=f'Promedio: ${sal_mean:,.0f}')
ax1.axvline(sal_median, color='green', linestyle='-', linewidth=2, label=f'Mediana: ${sal_median:,.0f}')
ax1.set_title('Distribución de la Compensación Total (TotalPayBenefits)', fontsize=13)
ax1.set_xlabel('Compensación Total ($ USD)')
ax1.set_ylabel('Frecuencia (Cantidad de Empleados)')
ax1.legend()

# --- GRÁFICO 2: Top 10 Cargos Mejor Pagados ---
ax2 = plt.subplot(2, 2, 3)
sns.barplot(
    data=top_10_mejores,
    x='Salario_Promedio',
    y='JobTitle_Clean',
    palette='Blues_r',
    ax=ax2
)
ax2.set_title('Top 10 Cargos con Mayor Salario Promedio', fontsize=12)
ax2.set_xlabel('Salario Promedio ($ USD)')
ax2.set_ylabel('')

# --- GRÁFICO 3: Top 10 Cargos con Menor Salario Promedio ---
ax3 = plt.subplot(2, 2, 4)
sns.barplot(
    data=top_10_peores,
    x='Salario_Promedio',
    y='JobTitle_Clean',
    palette='Reds_r',
    ax=ax3
)
ax3.set_title('Top 10 Cargos con Menor Salario Promedio', fontsize=12)
ax3.set_xlabel('Salario Promedio ($ USD)')
ax3.set_ylabel('')

# Ajustamos automáticamente los márgenes para evitar superposición de textos
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('salarios.png')
plt.show()