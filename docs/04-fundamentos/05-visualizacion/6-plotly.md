---
id: plotly
title: "Plotly"
sidebar_label: "📊 Plotly"
sidebar_position: 6
description: "Gráficos interactivos con Plotly"
slug: /plotly
---

<center>
![](img/plotly-logo.png)
</center>

<PyEditor
  env="plotly"
  packages={['plotly', 'matplotlib', 'numpy', 'pandas']}
  setup
  code={`import matplotlib\nmatplotlib.use("Agg")\nimport matplotlib.pyplot as plt\nimport plotly.express as px\nimport plotly.graph_objects as go\nimport plotly.graph_objects as go\nimport pandas as pd\ndf_gapminder = px.data.gapminder()\ndf_iris = px.data.iris()\ndf_tips = px.data.tips()`}
/>

:::info
[![](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/17b6VnLYSreRbyP-GJobmivyPX6JKIdS1?usp=sharing)

Información adicional:
- [Guía de usuario](https://docs.plotly.com/)
- [Cheat sheet](https://franzdiebold.github.io/plotly-express-cheat-sheet/Plotly_Express_cheat_sheet.pdf)
- [Cheat sheet Github](https://github.com/prateekralhan/Cheatsheets-for-AI/blob/master/Python%20Plotly%20Cheat%20Sheet.pdf)
:::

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


```python run env="plotly" packages="plotly,matplotlib,numpy,pandas"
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


```python run env="plotly" packages="plotly,matplotlib,numpy,pandas" title="Series temporales"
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


```python run env="plotly" packages="plotly,matplotlib,numpy,pandas" title="Matriz de Dispersión (Pair Plots)"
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

```python run env="plotly" packages="plotly,matplotlib,numpy,pandas"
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
