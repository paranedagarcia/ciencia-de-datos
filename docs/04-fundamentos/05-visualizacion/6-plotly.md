---
id: plotly
title: "Plotly"
sidebar_label: "📊 Plotly"
sidebar_position: 6
description: "Gráficos interactivos con Plotly"
slug: /plotly
hide_title: true
---

<center>
![](img/plotly-logo.png)
</center>

<PyEditor
  env="plotly"
  packages={['plotly', 'matplotlib', 'seaborn', 'numpy', 'pandas', 'scikit-learn']}
  setup
  code={`import matplotlib\nmatplotlib.use("Agg")\nimport matplotlib.pyplot as plt\nimport plotly.express as px\nimport plotly.graph_objects as go\nimport seaborn as sns\nimport pandas as pd\ndf_gapminder = px.data.gapminder()\ndf_iris = px.data.iris()\ndf_tips = px.data.tips()`}
/>

## **Interacción con Plotly**

:::info
[![](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/17b6VnLYSreRbyP-GJobmivyPX6JKIdS1?usp=sharing)

Información adicional:
- [Guía de usuario](https://docs.plotly.com/)
- [Cheat sheet](https://franzdiebold.github.io/plotly-express-cheat-sheet/Plotly_Express_cheat_sheet.pdf)
- [Cheat sheet Github](https://github.com/prateekralhan/Cheatsheets-for-AI/blob/master/Python%20Plotly%20Cheat%20Sheet.pdf)
:::


**Plotly** es una librería de visualización de datos de código abierto y de uso gratuito que permite crear **gráficos interactivos de alta calidad preparados para la web** directamente desde Python.

Cuando se genera un gráfico tradicional (como una imagen estática de Matplotlib), el resultado es equivalente a una fotografía impresa: puedes ver la tendencia general, pero no puedes acercarte a una zona específica ni consultar el valor exacto de un punto aislado.

**Plotly** transforma el gráfico en una **aplicación interactiva dentro del navegador**. Al pasar el cursor sobre cualquier barra o punto aparecen etiquetas flotantes con los datos exactos, puedes hacer *zoom* sobre un período de interés, desplazar la vista, ocultar o seleccionar series y descargar la gráfica como imagen o archivo web.

Desde el punto de vista técnico, Plotly es una **plataforma y librería de visualización basada en JavaScript** que ofrece una interfaz frontal (*frontend*) en Python. Su motor gráfico se apoya en **D3.js, HTML y CSS**, de modo que cualquier figura construida en Python se serializa internamente en una **estructura declarativa JSON** que el motor JavaScript interpreta y renderiza en el navegador. Aunque es muy popular en Python, también dispone de librerías científicas para **R, MATLAB, Julia, Perl y Arduino**.

En Python, Plotly se estructura principalmente en **dos niveles de API**:

1. **Plotly Express (`plotly.express` as `px`):** Es la interfaz de **alto nivel** inspirada en la *gramática de los gráficos* (*grammar of graphics*). Permite mapear columnas de un DataFrame a atributos visuales (ejes, color, tamaño o etiquetas flotantes) con una sintaxis muy concisa.

2. **Plotly Graph Objects (`plotly.graph_objects` as `go`):** Es la interfaz de **bajo nivel** orientada a objetos (`go.Figure()`, `go.Scatter()`, `go.Pie()`). Ofrece un control granular sobre cada trazo y sobre el diseño del lienzo mediante `fig.update_layout()`, siendo ideal cuando se requiere personalización avanzada.



### Características Principales

| Dimensión | Detalle Técnico |
| :--- | :--- |
| **Interactividad nativa** | Incluye *tooltips* dinámicos al pasar el cursor (*hover*), *zoom* de acercamiento/alejamiento, paneo (*panning*), selección de subconjuntos de datos y exportación directa a PNG. |
| **Amplio catálogo de gráficos** | Soporta gráficos de barras, líneas, dispersión (*scatter*), burbujas, histogramas, diagramas de caja (*boxplots*), gráficos circulares (*pie*) y mapas geográficos. |
| **Portabilidad web y notebooks** | Los gráficos se muestran de forma nativa en cuadernos **Jupyter**, **IPython** y **Databricks** (donde viene preinstalado), o pueden guardarse como archivos **HTML independientes** que conservan toda su interactividad. |
| **Ecosistema de aplicaciones** | Es la base de **Dash** (framework creado por el equipo de Plotly para construir dashboards mediante *callbacks*) y se integra de forma directa en **Streamlit** con `st.plotly_chart()` —e incluso de manera bidireccional capturando clics mediante `streamlit-plotly-events`—. |
| **Compatibilidad con Matplotlib** | Permite exportar o convertir figuras creadas originalmente con Matplotlib hacia versiones interactivas en Plotly. |
| **Limitaciones a considerar** | Puede consumir más recursos computacionales que las librerías estáticas y presenta una curva de aprendizaje mayor cuando se configuran personalizaciones avanzadas. |


### Casos de Uso Habituales

* **Dashboards interactivos de negocio y analítica:** Creación de tableros internos o externos (en **Dash** o **Streamlit**) que exigen alta interacción del usuario, como monitorear el volumen de ventas por hora consultando motores analíticos como ClickHouse.
* **Exploración multidimensional de datos (EDA):** Visualización simultánea de múltiples variables en un solo gráfico codificando posición (`x`, `y`), tamaño (`size`), color (`color`) y texto emergente (`hover_name`), útil por ejemplo para analizar datos distribuidos de **PySpark** convirtiéndolos previamente con `.toPandas()`.
* **Reportes y entregables autónomos:** Exportación de visualizaciones a archivos **HTML** compartibles para que tomadores de decisiones exploren los datos sin necesidad de tener Python instalado.



### Ejemplos prácticos en Python

#### A. Sintaxis rápida multidimensional con Plotly Express (`px`)
Este patrón (utilizado en entornos como Databricks tras convertir un DataFrame de Spark a Pandas) mapea cuatro variables simultáneamente y aplica escala logarítmica en el eje horizontal:

```python showLineNumbers
import plotly.express as px

# Conversión desde Spark DataFrame a Pandas (si se trabaja en PySpark)
df = viz_df.toPandas()

fig = px.scatter(
    df,
    x="fin_wt",
    y="quantity",
    size="unit_price",
    color="occupation",
    hover_name="country_code",
    log_x=True,
    size_max=60,
    title="Relación Multidimensional por Ocupación y País"
)
fig.show()
```

#### B. Control detallado de trazos y diseño con Graph Objects (`go`)
Cuando necesitas construir la figura paso a paso agregando trazos específicos y ajustando los títulos y ejes, se utiliza `plotly.graph_objects`:

```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas"

import pandas as pd
import plotly.graph_objects as go

def crear_serie_temporal(df, nombre_metrica):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["Day"],
            y=df["Value"],
            mode="lines+markers",
            name=nombre_metrica,
        )
    )
    fig.update_layout(
        title=nombre_metrica,
        xaxis_title="Día",
        yaxis_title=nombre_metrica,
        height=600
    )
    return fig


# Datos de ejemplo para que el gráfico pueda desplegarse sin variables externas
df_metricas = pd.DataFrame(
    {
        "Day": ["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04"],
        "Value": [120, 150, 135, 180],
    }
)

# Despliegue interactivo
fig = crear_serie_temporal(df_metricas, "Volumen de Ventas")
fig.show()
```



## **Ventajas**

Imagina que presentas los resultados de un análisis de datos a un equipo directivo:
* **Matplotlib** y **Seaborn** funcionan como una **fotografía de estudio en alta resolución**: son excelentes para analizar distribuciones estadísticas durante la exploración de datos o cuando necesitas controlar cada milímetro de una figura científica para imprimirla en un informe. Sin embargo, una vez generada la imagen, el lector no puede tocarla ni explorar los detalles ocultos.
* **Plotly** funciona como un **tablero interactivo en el navegador**: el usuario puede pasar el cursor sobre cualquier barra o punto para leer su valor exacto, hacer *zoom* sobre una región específica, seleccionar un subconjunto de datos y descargar la vista resultante.


### Ventajas técnicas

#### A. Interactividad Nativa sin Configuración Adicional
Matplotlib no es interactivo por defecto y exige configuraciones adicionales para habilitar interacción básica en cuadernos. Por el contrario, **Plotly** es una librería respaldada por un motor en **JavaScript** que genera visualizaciones dinámicas de forma predeterminada. Al integrarse en aplicaciones web como Streamlit (`st.plotly_chart()`), conserva automáticamente funciones clave para el usuario final:
* Inspección de valores exactos al desplazar el cursor sobre los elementos (*hover*).
* Acercamiento y alejamiento (*zoom in/out*).
* Selección interactiva de subconjuntos de puntos, barras o líneas.
* Descarga directa del gráfico en formato PNG desde la interfaz.

#### B. Portabilidad Web y Despliegue en Dashboards
Mientras que Matplotlib puede resultar lento en aplicaciones de datos muy grandes y carece de interactividad nativa para aplicaciones web, Plotly está diseñado específicamente para **gráficos y *dashboards* interactivos basados en web** que requieren participación del usuario. Además, sus visualizaciones pueden mostrarse directamente en cuadernos (como Jupyter, IPython o Databricks) o exportarse como **archivos HTML independientes** que mantienen toda la interactividad en cualquier navegador.

#### C. Estética Moderna y Menor Verbosidad frente a Matplotlib
* **Estética:** Las fuentes señalan que la interfaz y el estilo predeterminado de Matplotlib han envejecido y producen gráficos poco atractivos o de aspecto anticuado (*old-fashioned*). Aunque Seaborn soluciona gran parte de este problema aplicando estilos y paletas modernas sobre Matplotlib, Plotly destaca de fábrica por generar visualizaciones atractivas y de aspecto moderno.
* **Nivel de abstracción y uso con DataFrames:** Matplotlib tiene una API de bajo nivel que exige bastante código repetitivo (*boilerplate*) para gráficos complejos y no fue diseñada originalmente para DataFrames de Pandas, obligando a extraer columnas o series manualmente. En cambio, **`plotly.express`** ofrece una interfaz concisa capaz de mapear múltiples dimensiones de un DataFrame (`x`, `y`, `size`, `color`, `hover_name`) en una sola llamada —una ventaja en integración tabular que comparte con la API de alto nivel de Seaborn—.

#### D. Reutilización de Código Existente
Si ya cuentas con gráficos desarrollados en Matplotlib, Plotly permite exportar código de Matplotlib hacia una versión interactiva de Plotly.


### Tabla comparativa 

| Criterio | Matplotlib | Seaborn | Plotly |
| :--- | :--- | :--- | :--- |
| **Interactividad** | Muy limitada; no es interactiva por defecto. | Estática (construida sobre Matplotlib). | **Altamente interactiva y dinámica** de forma nativa. |
| **Formato de salida** | Imágenes estáticas / gráficos científicos. | Gráficos estadísticos clásicos. | **Gráficos web**, cuadernos y **HTML autónomos**. |
| **Estética por defecto** | Básica / aspecto anticuado. | Moderna y cuidada sobre Matplotlib. | **Atractiva y moderna** para presentaciones web. |
| **Integración con Pandas** | Baja de origen (requiere extraer Series). | **Alta** (diseñada para DataFrames). | **Alta** mediante `plotly.express`. |
| **Control y verbosidad** | Control fino elemento a elemento, pero verboso en gráficos complejos. | Sintaxis concisa para estadística clásica. | Sintaxis concisa en `express`; curva más pronunciada en ajustes avanzados. |
| **Uso ideal** | Publicaciones científicas y control milimétrico del lienzo. | **EDA rápido** y visualización estadística durante el desarrollo de modelos. | **Dashboards interactivos** y reportes web explorables. |

:::info
**Nota de equilibrio:** Plotly puede consumir **más recursos computacionales** y presentar una **curva de aprendizaje mayor** cuando se utilizan funciones avanzadas de personalización, por lo que Seaborn y Matplotlib siguen siendo la opción preferida para análisis exploratorio rápido y gráficos estadísticos estáticos.
:::

### Contraste en Python 
**(Seaborn/Matplotlib vs. Plotly Express)**

El siguiente contraste refleja la diferencia de flujo descrita en las fuentes: mientras **Matplotlib + Seaborn** requiere configurar figura, etiquetas y título explícitamente para obtener una vista estática, **Plotly Express** condensa múltiples variables y añade etiquetas flotantes interactivas (`hover_name`) en una sola instrucción:

```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas" title="Múltiples variables"
# Datos de ejemplo para ejecutar el contraste sin dependencias externas
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.DataFrame({
    "fin_wt": [120, 450, 980, 210, 1500, 320, 760, 1100, 180, 640],
    "quantity": [15, 28, 42, 19, 55, 24, 36, 48, 12, 31],
    "unit_price": [25, 40, 18, 55, 30, 45, 22, 35, 60, 28],
    "occupation": ["Analista", "Ingeniero", "Científico", "Analista", "Científico", "Ingeniero", "Analista", "Científico", "Ingeniero", "Analista"],
    "country_code": ["CL", "AR", "CL", "MX", "CO", "PE", "ES", "CL", "MX", "CO"],
})

# --- 1. Enfoque estático con Matplotlib + Seaborn (control explícito) ---
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.scatterplot(data=df, x="fin_wt", y="quantity", hue="occupation", ax=ax)
plt.xlabel("fin_wt")
plt.ylabel("quantity")
plt.title("Dispersión estática con Seaborn y Matplotlib")
plt.show()

# --- 2. Enfoque interactivo con Plotly Express (multidimensional y web) ---
fig = px.scatter(
    df,
    x="fin_wt",
    y="quantity",
    size="unit_price",       # Tercera dimensión visual
    color="occupation",      # Cuarta dimensión por color
    hover_name="country_code", # Etiqueta interactiva al pasar el cursor
    log_x=True,
    size_max=60,
    title="Dispersión interactiva con Plotly Express"
)
fig.show()  # Renderiza con zoom, selección y tooltips interactivos
```



## **Visualización con Plotly**

**Plotly** es una de las herramientas más potentes en Python para generar gráficos interactivos basados en la web, utilizando tecnologías como **D3.js, HTML y CSS**. A diferencia de las librerías estáticas, Plotly permite una comunicación de hallazgos más profunda al integrar herramientas de exploración directa en el navegador.

### Configuración Inicial
Para utilizar Plotly, es común importar su interfaz de alto nivel, `plotly.express`, que permite crear gráficos complejos con muy pocas líneas de código.


```python 
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Cargar datasets de ejemplo integrados
df_gapminder = px.data.gapminder()
df_iris = px.data.iris()
df_tips = px.data.tips()
```

### El Gráfico de Burbujas 
**(Estilo Hans Rosling)**

Este es uno de los usos más icónicos de Plotly. Permite visualizar tres dimensiones numéricas (ejes X, Y y tamaño de la burbuja) y una categórica (color).

*   **Capacidad Interactiva:** Al pasar el ratón por encima (**hover**), se revelan "detalles bajo demanda" como el nombre del país y valores exactos.


```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas"
import plotly.express as px

df_gapminder = px.data.gapminder()

# Visualización de PIB per cápita vs Esperanza de Vida (Año 2007)
# establece tamaño de la figura
px.defaults.width = 1200
px.defaults.height = 600

fig = px.scatter(df_gapminder.query("year==2007"), x="gdpPercap", y="lifeExp",
                 size="pop", color="continent",
                 hover_name="country", log_x=True, size_max=60,
                 title="PIB vs Esperanza de Vida (2007)")

fig.show()
```


### Series temporales

Plotly destaca en el manejo de **series temporales**, permitiendo al usuario realizar zoom en intervalos específicos para identificar tendencias o anomalías sin perder la resolución de los datos.


```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas" title="Series temporales"
import plotly.express as px

df_gapminder = px.data.gapminder()

# Ejemplo de evolución de acciones o valores en el tiempo
# establece tamaño de la figura
px.defaults.width = 1200
px.defaults.height = 600

fig = px.line(df_gapminder.query("country=='Chile'"), x='year', y='gdpPercap',
              title='Evolución del PIB en Chile',
              markers=True)

# Añadir un selector de rango interactivo (Range Slider)
fig.update_xaxes(rangeslider_visible=True)
fig.show()
```



### Matriz de Dispersión (Pair Plots)

Útil para explorar correlaciones multidimensionales. En la versión de Plotly, cada subgráfico es interactivo, permitiendo aislar especies o grupos mediante la leyenda.


```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas" title="Matriz de Dispersión (Pair Plots)"
import plotly.express as px

df_iris = px.data.iris()

# Comparación de múltiples variables del dataset Iris
# establece tamaño de la figura
px.defaults.width = 1200
px.defaults.height = 800

fig = px.scatter_matrix(df_iris,
    dimensions=["sepal_length", "sepal_width", "petal_length", "petal_width"],
    color="species", title="Matriz de Dispersión Interactiva - Iris")

fig.show()
```



### Conversión desde Matplotlib

Una característica fundamental es la capacidad de **Plotly** para tomar un objeto de figura de **Matplotlib** y convertirlo en una versión interactiva.


:::note[Compatibilidad con Matplotlib moderno]
La antigua utilidad `plotly.tools.mpl_to_plotly()` quedó obsoleta desde Matplotlib 3.3 (lanza `AttributeError: 'Spine' object has no attribute 'is_frame_like'`). En versiones actuales se transfieren los datos y etiquetas desde los ejes de Matplotlib (`ax.lines`) hacia `plotly.graph_objects.Figure` (o se crea el gráfico directamente en Plotly).
:::

```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas"
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

df_gapminder = px.data.gapminder()

# Crear un gráfico simple en Matplotlib basado en datos de ejemplo de gapminder
x = "gdpPercap"
y = "lifeExp"
mpl_fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(df_gapminder[x], df_gapminder[y], 'ro')
ax.set_xlabel(x)
ax.set_ylabel(y)

# Transferir los datos y etiquetas desde la figura de Matplotlib a una figura interactiva de Plotly
line = ax.lines[0]
plotly_fig = go.Figure(
    go.Scatter(
        x=line.get_xdata(),
        y=line.get_ydata(),
        mode='markers',
        marker=dict(color='red'),
        customdata=df_gapminder['country'],
        hovertemplate='<b>%{customdata}</b><br>GDP per Capita: %{x}<br>Life Expectancy: %{y}<extra></extra>',
    )
)
plotly_fig.update_layout(
    title='PIB per cápita vs Esperanza de Vida (desde Matplotlib)',
    xaxis_title=ax.get_xlabel(),
    yaxis_title=ax.get_ylabel(),
    height=600,
)
plt.close(mpl_fig)

plotly_fig.show()
```


### Funciones Interactivas

*   **Detalles bajo demanda:** Los tooltips (cuadros de información al pasar el ratón) evitan saturar el gráfico con etiquetas de texto innecesarias.

*   **Zoom y Panorámica:** Los controles integrados permiten explorar subsecciones de datos masivos sin recargar la página.

*   **Leyendas Activas:** Al hacer clic en un elemento de la leyenda, el usuario puede filtrar y ocultar/mostrar series de datos dinámicamente.

*   **Range Slider:** Ideal para datos cronológicos, facilitando la navegación en series temporales largas.


## **Comparación gráfica**

### Según el Destino del Gráfico

En Ciencia e Ingeniería de Datos no existe una única librería de visualización "mejor" en términos absolutos; la elección depende de **quién va a consumir el gráfico** y **qué nivel de interacción necesita**:

* **Matplotlib / Seaborn (La fotografía de laboratorio):** Son ideales cuando necesitas explorar distribuciones estadísticas rápidamente o diseñar gráficos científicos con control total de cada elemento. Su resultado es una imagen estática lista para informes o artículos, pero el usuario final no puede hacer *zoom* ni inspeccionar valores puntuales.

* **Plotly (El tablero interactivo corporativo):** Convierte los datos en gráficos web modernos y dinámicos por defecto, con *zoom*, etiquetas emergentes y selección de datos. Es la opción natural cuando construyes *dashboards* dirigidos a usuarios de negocio que requieren explorar los resultados.
* **Altair (La gramática declarativa concisa):** En lugar de programar cómo dibujar eje por eje, declaras qué columna va en qué canal visual (`x`, `y`, `color`) mediante una sintaxis muy compacta. Es excelente para prototipado rápido en la web con interactividad limpia.

* **Bokeh (El motor Python para datos masivos o en *streaming*):** Compite directamente con Plotly en interactividad web, pero está más enfocado en el ecosistema Python y destaca por su buen rendimiento cuando se grafican conjuntos de datos muy grandes o flujos en tiempo real (*streaming*).


### Comparativa técnica

| Criterio Técnico | Matplotlib / Seaborn | Plotly | Altair (Vega-Lite) | Bokeh |
| :--- | :--- | :--- | :--- | :--- |
| **Arquitectura y Motor** | Renderizado estático en Python; Seaborn se apoya sobre Matplotlib aplicando estilos y rutinas estadísticas de alto nivel. | Frontend en Python sobre **Plotly.js** (JavaScript). | API declarativa en Python basada en **Vega / Vega-Lite** (especificación JSON). | Frontend en Python que genera JSON interpretado por **Bokeh JS** sobre **HTML5 Canvas**. |
| **Interactividad** | **Muy limitada / nula** por defecto; orientada a gráficos estáticos. | **Altamente interactiva y dinámica** de fábrica. | **Buena interactividad** web activable de forma declarativa (`.interactive()`). | **Altamente interactiva** en navegadores modernos, con estética inspirada en D3.js. |
| **Estética y Diseño** | Matplotlib tiene un estilo por defecto algo anticuado; Seaborn corrige esto generando gráficos estadísticos atractivos. | **Atractiva, moderna y visualmente elaborada** por defecto. | Limpia, responsiva y amigable para la web. | Cercana a la estética de **D3.js** y personalizable a medida. |
| **Sintaxis y Curva de Aprendizaje** | Matplotlib ofrece control fino pero es **verboso** para gráficos complejos; Seaborn simplifica gráficos estadísticos. | Rápida en `plotly.express`; curva de aprendizaje más pronunciada en funciones avanzadas. | **Muy concisa** y declarativa; requiere familiaridad con JSON si se hacen ajustes complejos. | Enfocada en usuarios de Python; exige instanciar una figura (`figure`) y configurarla antes de renderizar. |
| **Rendimiento y Escala** | Puede **ralentizar aplicaciones muy grandes** en web. | Puede ser **intensivo en recursos computacionales**. | Ideal para prototipos rápidos y datos tabulares en navegador. | **Buen rendimiento** sobre conjuntos de datos muy grandes o en *streaming*. |
| **Integración en Dashboards (Streamlit / Frameworks)** | `st.pyplot(fig)` en Streamlit. | `st.plotly_chart()` en Streamlit (soporta *drill-down* con `streamlit-plotly-events`) y base de **Dash**. | `st.altair_chart()` en Streamlit. | `st.bokeh_chart()` en Streamlit y ecosistema propio de *dashboarding*. |



### Proyecto o Dashboard

1. **Análisis Exploratorio (EDA) y Publicaciones Científicas → Matplotlib / Seaborn**
   * **Cuándo elegirlo:** Cuando realizas análisis estadístico clásico durante el desarrollo de modelos o necesitas control milimétrico sobre cada elemento de una figura científica (por ejemplo, histogramas, gráficos de dispersión o *strip plots*).

2. **Dashboards Corporativos y Aplicaciones con Alta Interacción → Plotly**
   * **Cuándo elegirlo:** Cuando el proyecto exige tableros internos o externos (en **Dash** o **Streamlit**) con visualizaciones complejas, múltiples tipos de gráficos, apariencia moderna y participación activa del usuario (como eventos de *drill-down* al hacer clic).

3. **Prototipado Rápido y Visualizaciones Web Declarativas → Altair**
   * **Cuándo elegirlo:** Cuando necesitas levantar gráficos interactivos y responsivos para la web en pocas líneas de código, o realizar agregaciones rápidas directamente dentro de la definición del gráfico (como agrupar conteos en un gráfico de barras).

4. **Grandes Volúmenes de Datos, Mapas Interactivos o *Streaming* → Bokeh**
   * **Cuándo elegirlo:** Cuando trabajas en un entorno puramente Python, necesitas visualizaciones personalizadas en HTML5 Canvas o debes mantener buen rendimiento frente a datasets muy grandes o flujos de datos en tiempo real.


## **Ejemplos**

Para ilustrar la versatilidad de **Plotly** en distintos dominios, se presentan una serie de ejemplos prácticos en Python utilizando sus dos niveles de interfaz: **`plotly.express` (`px`)** para construcción rápida de alto nivel y **`plotly.graph_objects` (`go`)** para control detallado de trazos y diseño.


### Finanzas: Acciones bursátiles
**Evolución Comparativa de Acciones Bursátiles (`plotly.express`)**

En el ámbito financiero es habitual comparar el rendimiento relativo de varios activos a lo largo del tiempo. Para ello, el ejemplo de las fuentes utiliza el conjunto de datos bursátiles integrado **`px.data.stocks()`** (que incluye cotizaciones normalizadas de empresas como `GOOG`, `AAPL` y `AMZN`) junto con `px.line()`.

* **Valor de Plotly aquí:** Permite superponer múltiples series en un mismo lienzo y personalizar el formato de fecha dentro de la ventana emergente (*tooltip*) mediante el parámetro `hover_data`.

```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas" title="Evolución de Acciones Bursátiles"
import plotly.express as px

# 1. Carga del dataset financiero integrado en Plotly Express
df_stocks = px.data.stocks()
activos = ["GOOG", "AAPL", "AMZN"]

# 2. Gráfico de líneas interactivo con formato de fecha en el tooltip
fig_finanzas = px.line(
    df_stocks,
    x="date",
    y=activos,
    hover_data={"date": "|%Y %b %d"},  # Formato legible al pasar el cursor
    title="Evolución Relativa de Acciones Tecnológicas (GOOG, AAPL, AMZN)"
)

fig_finanzas.update_layout(
    xaxis_title="Fecha",
    yaxis_title="Valor Normalizado",
    legend_title="Activo",
    template="plotly_white"
)

fig_finanzas.show()
```



### Series de Tiempo
**Seguimiento de Métricas Operativas (`plotly.graph_objects`)**

Cuando se monitorean métricas de negocio o sensores en intervalos regulares (diarios, semanales o mensuales), una serie de tiempo ayuda a detectar tendencias, estacionalidad y valores atípicos. Siguiendo el patrón de **Plotly Graph Objects (`go`)** de las fuentes, se construye la figura de forma incremental añadiendo un trazo `go.Scatter` con `mode="lines+markers"` y configurando los ejes con `update_layout()`.

* **Valor de Plotly aquí:** Al renderizar la serie, el usuario obtiene de forma automática herramientas para hacer *zoom* sobre un rango específico de fechas, inspeccionar el valor exacto de cada punto y descargar la vista en PNG.

```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas" title="Series de Tiempo"
import numpy as np
import pandas as pd
import plotly.graph_objects as go

# 1. Generación de un índice temporal diario con pd.date_range
np.random.seed(42)
fechas = pd.date_range(start="2024-01-01", periods=45, freq="D")
ventas_diarias = 115_000 + np.cumsum(np.random.normal(loc=250, scale=2200, size=len(fechas)))

df_serie = pd.DataFrame({"Day": fechas, "Value": ventas_diarias})

# 2. Construcción incremental con Graph Objects (línea + marcadores)
fig_tiempo = go.Figure()
fig_tiempo.add_trace(
    go.Scatter(
        x=df_serie["Day"],
        y=df_serie["Value"],
        mode="lines+markers",
        name="Ventas Totales",
        line=dict(color="#0072b2", width=2.2),
        marker=dict(size=5)
    )
)

# 3. Configuración explícita de títulos y ejes
fig_tiempo.update_layout(
    title="Serie Temporal: Evolución Diaria de Ventas",
    xaxis_title="Día",
    yaxis_title="Ventas Totales ($)",
    template="plotly_white",
    hovermode="x unified"
)

fig_tiempo.show()
```



### Salud: Diabetes
**Relación Clínica y Dispersión en Diabetes (`plotly.express` + `go.Box`)**

Se destaca el uso de gráficos de dispersión (*scatter*) para analizar la relación entre variables clínicas como la edad y la presión arterial, así como el estudio de factores como el índice de masa corporal (IMC) y la presión sanguínea en el **Diabetes Dataset** de `scikit-learn`. 

* **Valor de Plotly:** En un mismo gráfico interactivo podemos codificar la edad (`x`), la presión arterial (`y`), el IMC mediante el color o tamaño y el riesgo clínico en el *hover*, además de acompañar el análisis con cajas estadísticas que muestren media y desviación estándar (`boxmean="sd"`).

```python run env="plotly" packages="plotly,matplotlib,seaborn,numpy,pandas,scikit-learn" title="Dispersion de diabetes"
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.datasets import load_diabetes

# 1. Carga del dataset clínico de diabetes en unidades reales
diabetes = load_diabetes(scaled=False, as_frame=True)
df_salud = diabetes.data.copy()
df_salud["progresion"] = diabetes.target
df_salud["riesgo"] = pd.cut(
    df_salud["progresion"],
    bins=[-float("inf"), 180, float("inf")],  # Punto de corte en 180 (cubre todo el rango sin NaN)
    labels=["Moderado/Bajo", "Riesgo Alto"]
)

# 2. Gráfico de dispersión multidimensional: Edad vs. Presión Arterial
fig_salud = px.scatter(
    df_salud,
    x="age",
    y="bp",
    color="riesgo",
    size="bmi", # tamaño de la marca (diametro)
    hover_data=["s5", "progresion"],
    color_discrete_map={"Moderado/Bajo": "#0072b2", "Riesgo Alto": "#d55e00"},
    title="Salud: Relación entre Edad, Presión Arterial e IMC según Riesgo de Progresión"
)
# diametro de las marcas
fig_salud.update_traces(marker=dict(size=12, opacity=0.7))  # Diámetro fijo de 8 px para todos los puntos

fig_salud.update_layout(
    xaxis_title="Edad (años)",
    yaxis_title="Presión Arterial Media (mmHg)",
    legend_title="Nivel de Riesgo",
    template="plotly_white",
    legend=dict(
        title="<b>Nivel de Riesgo</b>:",
        orientation="h",        # leyenda en horizontal
        yanchor="bottom",
        y=1.02,                 # Justo encima del área de trazado
        xanchor="center",
        x=0.5,                  # Centrada (usa x=0 y xanchor="left" para alinearla a la izquierda)
        itemsizing="constant")
)
fig_salud.show()

# 3. Complemento con go.Box mostrando media y desviación estándar (boxmean="sd")
fig_box = go.Figure()
for grupo, color in [("Moderado/Bajo", "#0072b2"), ("Riesgo Alto", "#d55e00")]:
    fig_box.add_trace(
        go.Box(
            y=df_salud.loc[df_salud["riesgo"] == grupo, "bmi"],
            name=grupo,
            boxmean="sd",  # Muestra media, mediana y desviación estándar
            marker_color=color
        )
    )

fig_box.update_layout(
    title="Distribución del IMC por Grupo de Riesgo Clínico",
    yaxis_title="Índice de Masa Corporal (IMC)",
    template="plotly_white"
)
fig_box.show()
```



#### Resumen Comparativo

| Dominio | API de Plotly | Función / Trazo Principal | Ventaja Clave |
| :--- | :--- | :--- | :--- |
| **Finanzas** | `plotly.express` | `px.line()` con `hover_data` | Mapeo directo de múltiples activos desde un DataFrame. |
| **Series de Tiempo** | `plotly.graph_objects` | `go.Figure()` + `go.Scatter()` | Control granular de marcadores, líneas y ejes temporales. |
| **Salud** | `px` y `go` | `px.scatter()` + `go.Box(boxmean="sd")` | Codificación multidimensional (edad, presión, IMC) y estadística interactiva. |

🎛️ ¿Quieres que unamos estos tres tipos de gráficos dentro de un **dashboard interactivo en Streamlit** usando pestañas (`st.tabs`) y filtros en el panel lateral (`st.sidebar`)?