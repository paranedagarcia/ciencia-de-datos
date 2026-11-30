import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# ==============================================================================
# 1. CONFIGURACIÓN DE LA PÁGINA Y ESTILO VISUAL (FONDO BLANCO Y PLANO)
# ==============================================================================
st.set_page_config(
    page_title="Simulador Clínico de Regresión | Red Neuronal Elastic Net",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.facecolor"] = "white"
plt.rcParams["axes.edgecolor"] = "#333333"

SEED = 42


# ==============================================================================
# 2. DEFINICIÓN DEL MODELO Y REGULARIZACIÓN ELASTIC NET (PYTORCH)
# ==============================================================================
class RedRegresionMLP(nn.Module):
    def __init__(self, n_features: int = 10):
        super().__init__()
        self.red = nn.Sequential(
            nn.Linear(n_features, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1)  # Salida lineal continua para regresión
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.red(x)


def calcular_penalizacion_elastic_net(
    modelo: nn.Module, lambda_reg: float = 0.45, l1_ratio: float = 0.5
) -> torch.Tensor:
    """Calcula la penalización Elastic Net excluyendo los sesgos (bias)."""
    l1_norm = torch.tensor(0.0)
    l2_norm = torch.tensor(0.0)
    for nombre, param in modelo.named_parameters():
        if "bias" not in nombre:
            l1_norm = l1_norm + param.abs().sum()
            l2_norm = l2_norm + (param ** 2).sum()
    return lambda_reg * (l1_ratio * l1_norm + 0.5 * (1.0 - l1_ratio) * l2_norm)


def _entrenar_instancia(
    X_train_t: torch.Tensor,
    y_train_t: torch.Tensor,
    lambda_reg: float,
    l1_ratio: float,
    epochs: int = 320,
    lr: float = 0.008,
) -> nn.Module:
    torch.manual_seed(SEED)
    modelo = RedRegresionMLP(n_features=X_train_t.shape[1])
    criterio = nn.MSELoss()
    optimizador = torch.optim.Adam(modelo.parameters(), lr=lr)
    loader = DataLoader(TensorDataset(X_train_t, y_train_t), batch_size=32, shuffle=True)

    for _ in range(epochs):
        modelo.train()
        for xb, yb in loader:
            optimizador.zero_grad()
            pred = modelo(xb)
            loss_mse = criterio(pred, yb)
            if lambda_reg > 0:
                loss = loss_mse + calcular_penalizacion_elastic_net(modelo, lambda_reg, l1_ratio)
            else:
                loss = loss_mse
            loss.backward()
            optimizador.step()

            if lambda_reg > 0 and l1_ratio > 0:
                with torch.no_grad():
                    for nombre, param in modelo.named_parameters():
                        if "bias" not in nombre:
                            param[param.abs() < 1e-3] = 0.0

    modelo.eval()
    return modelo


@st.cache_resource(show_spinner="Entrenando red neuronal regularizada sobre cohorte clínica real...")
def cargar_y_entrenar_modelos():
    """Carga el dataset real de diabetes, ajusta el escalador y entrena los modelos en caché."""
    np.random.seed(SEED)
    torch.manual_seed(SEED)

    diabetes_raw = load_diabetes(scaled=False)
    feature_names = list(diabetes_raw.feature_names)
    df = pd.DataFrame(diabetes_raw.data, columns=feature_names)
    y = diabetes_raw.target.astype(float)
    df["progresion_1_anio"] = y

    y_cuartiles = pd.qcut(y, q=4, labels=False)
    X_train, X_test, y_train, y_test = train_test_split(
        df[feature_names].values, y, test_size=0.20, random_state=SEED, stratify=y_cuartiles
    )

    scaler = StandardScaler()
    X_train_std = scaler.fit_transform(X_train)
    X_test_std = scaler.transform(X_test)

    X_train_t = torch.tensor(X_train_std, dtype=torch.float32)
    y_train_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
    X_test_t = torch.tensor(X_test_std, dtype=torch.float32)

    modelo_enet = _entrenar_instancia(X_train_t, y_train_t, lambda_reg=0.45, l1_ratio=0.50)
    modelo_base = _entrenar_instancia(X_train_t, y_train_t, lambda_reg=0.0, l1_ratio=0.0)

    with torch.no_grad():
        pred_test_enet = modelo_enet(X_test_t).numpy().ravel()
        pred_test_base = modelo_base(X_test_t).numpy().ravel()

    metricas = {
        "rmse_enet": float(np.sqrt(mean_squared_error(y_test, pred_test_enet))),
        "mae_enet": float(mean_absolute_error(y_test, pred_test_enet)),
        "r2_enet": float(r2_score(y_test, pred_test_enet)),
        "rmse_base": float(np.sqrt(mean_squared_error(y_test, pred_test_base))),
        "r2_base": float(r2_score(y_test, pred_test_base)),
    }

    return df, feature_names, scaler, modelo_enet, modelo_base, metricas


# ==============================================================================
# 3. INICIALIZACIÓN DE DATOS, MODELOS Y ESTADO DE SESIÓN (PRESETS CLÍNICOS)
# ==============================================================================
df_cohorte, feature_names, scaler, modelo_enet, modelo_base, metricas = cargar_y_entrenar_modelos()
y_cohorte = df_cohorte["progresion_1_anio"].values
q25, q50, q75 = np.percentile(y_cohorte, [25, 50, 75])

PERFILES_PRESET = {
    "Personalizado": None,
    "Paciente A — Bajo Riesgo": {
        "age": 34, "sex": 1, "bmi": 21.5, "bp": 78.0,
        "s1": 160.0, "s2": 92.0, "s3": 62.0, "s4": 2.6, "s5": 4.10, "s6": 80.0
    },
    "Paciente B — Riesgo Moderado": {
        "age": 50, "sex": 2, "bmi": 26.8, "bp": 95.0,
        "s1": 192.0, "s2": 118.0, "s3": 48.0, "s4": 4.0, "s5": 4.68, "s6": 92.0
    },
    "Paciente C — Alto Riesgo": {
        "age": 62, "sex": 2, "bmi": 34.2, "bp": 116.0,
        "s1": 235.0, "s2": 148.0, "s3": 34.0, "s4": 6.9, "s5": 5.65, "s6": 114.0
    },
}

DEFAULTS = PERFILES_PRESET["Paciente B — Riesgo Moderado"]
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


def aplicar_preset():
    seleccion = st.session_state["preset_selector"]
    valores = PERFILES_PRESET.get(seleccion)
    if valores is not None:
        for k, v in valores.items():
            st.session_state[k] = v


# ==============================================================================
# 4. ENCABEZADO ACADÉMICO Y CONTEXTO DEL MODELO
# ==============================================================================
st.title("🩺 Simulador Interactivo de Predicción Clínica")
st.markdown(
    "Evaluación en tiempo real de la **progresión de la diabetes a 1 año** mediante una "
    "**Red Neuronal Multicapa (MLP 10 → 64 → 32 → 1)** entrenada con **Regularización Elastic Net** "
    "sobre el *Diabetes Progression Dataset* ($N = 442$ pacientes reales)."
)

with st.expander("📘 Fundamento Matemático y Desempeño del Modelo en Prueba", expanded=False):
    col_m1, col_m2 = st.columns([1.4, 1])
    with col_m1:
        st.markdown(
            r"""
            La red neuronal minimiza la función de pérdida compuesta:
            $$\mathcal{L}_{\text{total}}(\theta) = \frac{1}{N}\sum_{i=1}^{N}(y_i - \hat{y}_i)^2 + \lambda \left[ r \sum_{W \in \mathcal{P}} |W| + \frac{1-r}{2}\sum_{W \in \mathcal{P}} W^2 \right]$$
            * **Penalización L1 ($r=0.5$):** Anula conexiones irrelevantes (*sparsity*).
            * **Penalización L2 ($1-r=0.5$):** Estabiliza pesos ante biomarcadores lipídicos colineales (`s1`–`s4`).
            * **Preprocesamiento:** Los datos ingresados se estandarizan con `StandardScaler` ajustado exclusivamente en entrenamiento.
            """
        )
    with col_m2:
        st.metric("RMSE Elastic Net (Test)", f"{metricas['rmse_enet']:.2f} uds", f"{metricas['rmse_enet'] - metricas['rmse_base']:.2f} vs Red Base", delta_color="inverse")
        st.metric("Coeficiente R² (Test)", f"{metricas['r2_enet']:.3f}", f"+{metricas['r2_enet'] - metricas['r2_base']:.3f} vs Red Base")

st.divider()


# ==============================================================================
# 5. PANEL INTERACTIVO LATERAL (10 VARIABLES FISIOLÓGICAS)
# ==============================================================================
with st.sidebar:
    st.header("🎛️ Panel Fisiológico del Paciente")
    st.selectbox(
        "Cargar perfil clínico de referencia:",
        options=list(PERFILES_PRESET.keys()),
        index=2,
        key="preset_selector",
        on_change=aplicar_preset,
        help="Selecciona un caso tipo para precargar sus indicadores o ajusta manualmente cada deslizador."
    )

    st.subheader("1. Datos Demográficos y Antropometría")
    age = st.slider("Edad (age) [años]", min_value=19, max_value=79, step=1, key="age")
    sex = st.selectbox(
        "Sexo biológico (sex)",
        options=[1, 2],
        format_func=lambda x: "1 — Femenino" if x == 1 else "2 — Masculino",
        key="sex"
    )
    bmi = st.slider("Índice de Masa Corporal (bmi) [kg/m²]", min_value=18.0, max_value=42.2, step=0.1, key="bmi")
    bp = st.slider("Presión Arterial Media (bp) [mmHg]", min_value=62.0, max_value=133.0, step=0.5, key="bp")

    st.subheader("2. Perfil Lipídico Sérico")
    s1 = st.slider("Colesterol Total (s1 / tc) [mg/dL]", min_value=97.0, max_value=301.0, step=1.0, key="s1")
    s2 = st.slider("Colesterol LDL (s2 / ldl) [mg/dL]", min_value=41.0, max_value=243.0, step=1.0, key="s2")
    s3 = st.slider("Colesterol HDL (s3 / hdl) [mg/dL]", min_value=22.0, max_value=99.0, step=1.0, key="s3")
    s4 = st.slider("Relación Colesterol / HDL (s4 / tch)", min_value=2.0, max_value=9.1, step=0.1, key="s4")

    st.subheader("3. Triglicéridos y Glucosa")
    s5 = st.slider("Log Triglicéridos (s5 / ltg)", min_value=3.26, max_value=6.11, step=0.01, key="s5")
    s6 = st.slider("Glucosa en Sangre (s6 / glu) [mg/dL]", min_value=58.0, max_value=124.0, step=1.0, key="s6")


# ==============================================================================
# 6. INFERENCIA EN TIEMPO REAL Y CÁLCULO DE PERCENTILES
# ==============================================================================
entrada_df = pd.DataFrame([{
    "age": age, "sex": sex, "bmi": bmi, "bp": bp,
    "s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6
}])

entrada_std = scaler.transform(entrada_df.values)
tensor_entrada = torch.tensor(entrada_std, dtype=torch.float32)

with torch.no_grad():
    pred_enet = float(modelo_enet(tensor_entrada).item())
    pred_base = float(modelo_base(tensor_entrada).item())

percentil_cohorte = float(np.mean(y_cohorte <= pred_enet) * 100.0)
delta_mediana = pred_enet - q50

if pred_enet < q25:
    cuartil_str = "Cuartil 1 (Q1)"
    riesgo_str = "Riesgo Bajo — Progresión Lenta"
    color_paciente = "#2ca02c"
elif pred_enet < q50:
    cuartil_str = "Cuartil 2 (Q2)"
    riesgo_str = "Riesgo Moderado-Bajo"
    color_paciente = "#1b365d"
elif pred_enet < q75:
    cuartil_str = "Cuartil 3 (Q3)"
    riesgo_str = "Riesgo Moderado-Alto"
    color_paciente = "#e67e22"
else:
    cuartil_str = "Cuartil 4 (Q4)"
    riesgo_str = "Riesgo Alto — Progresión Acelerada"
    color_paciente = "#d9534f"


# ==============================================================================
# 7. VISUALIZACIÓN DE INDICADORES KPI Y GRÁFICOS DE REFERENCIA
# ==============================================================================
k1, k2, k3, k4 = st.columns(4)
k1.metric(
    label="Predicción Elastic Net (1 año)",
    value=f"{pred_enet:.1f} uds",
    delta=f"{delta_mediana:+.1f} vs Mediana ({q50:.0f})",
    delta_color="inverse"
)
k2.metric(
    label="Ubicación en la Cohorte",
    value=cuartil_str,
    delta=f"Percentil {percentil_cohorte:.1f}%"
)
k3.metric(
    label="Categoría Clínica Orientativa",
    value=riesgo_str.split("—")[0].strip()
)
k4.metric(
    label="Predicción Red Base (Sin Reg.)",
    value=f"{pred_base:.1f} uds",
    delta=f"{pred_enet - pred_base:+.1f} diferencia Elastic Net",
    delta_color="off"
)

col_izq, col_der = st.columns([1.45, 1])

# --- Gráfico 1: Ubicación del Paciente en el Histograma y Cuartiles Históricos ---
with col_izq:
    st.subheader("📊 Ubicación respecto a los Cuartiles de la Cohorte Histórica")
    fig1, ax1 = plt.subplots(figsize=(9.5, 4.6), facecolor="white")

    n_bins, bins, patches = ax1.hist(
        y_cohorte, bins=24, color="#dce6f1", edgecolor="#8ea9db", alpha=0.9, label="Cohorte Histórica (N=442)"
    )

    # Sombreado suave por zonas de cuartiles
    ax1.axvspan(y_cohorte.min(), q25, color="#2ca02c", alpha=0.07, label="Q1: Bajo (< P25)")
    ax1.axvspan(q25, q75, color="#f0ad4e", alpha=0.07, label="Q2–Q3: Intermedio (P25–P75)")
    ax1.axvspan(q75, y_cohorte.max(), color="#d9534f", alpha=0.07, label="Q4: Alto (> P75)")

    # Líneas de referencia de cuartiles
    ax1.axvline(q25, color="#2ca02c", linestyle=":", linewidth=1.6, label=f"Q1 / P25 = {q25:.0f}")
    ax1.axvline(q50, color="#555555", linestyle="-.", linewidth=1.6, label=f"Mediana / P50 = {q50:.0f}")
    ax1.axvline(q75, color="#d9534f", linestyle=":", linewidth=1.6, label=f"Q3 / P75 = {q75:.0f}")

    # Posición del paciente evaluado
    ax1.axvline(pred_enet, color=color_paciente, linewidth=3.2, label=f"Paciente Elastic Net ({pred_enet:.1f})")
    ax1.axvline(pred_base, color="#7f7f7f", linestyle="--", linewidth=1.8, label=f"Paciente Red Base ({pred_base:.1f})")

    ax1.set_title("Distribución de Progresión Clínica y Posición del Paciente Evaluado", fontsize=11.5, fontweight="bold")
    ax1.set_xlabel("Índice Cuantitativo de Progresión de la Enfermedad (1 año)")
    ax1.set_ylabel("Frecuencia de Pacientes")
    ax1.grid(True, axis="y", linestyle=":", alpha=0.5, color="#cccccc")
    ax1.legend(loc="upper right", fontsize=8, frameon=True, facecolor="white", ncol=2)
    plt.tight_layout()
    st.pyplot(fig1)

# --- Gráfico 2: Perfil Estandarizado (Z-Score) del Paciente frente a la Media ---
with col_der:
    st.subheader("🧬 Perfil Fisiológico Estandarizado (Z-Score)")
    fig2, ax2 = plt.subplots(figsize=(6.5, 4.6), facecolor="white")

    z_scores = entrada_std.ravel()
    etiquetas_legibles = [
        "age (Edad)", "sex (Sexo)", "bmi (IMC)", "bp (Presión)",
        "s1 (Col. Total)", "s2 (LDL)", "s3 (HDL)", "s4 (Col/HDL)",
        "s5 (Triglic.)", "s6 (Glucosa)"
    ]
    colores_barras = ["#d9534f" if z > 0.75 else ("#2ca02c" if z < -0.75 else "#1b365d") for z in z_scores]

    y_pos = np.arange(len(etiquetas_legibles))
    ax2.barh(y_pos, z_scores, color=colores_barras, height=0.62, alpha=0.88)
    ax2.axvline(0.0, color="#333333", linewidth=1.2)
    ax2.axvline(1.0, color="#999999", linestyle=":", linewidth=1.0)
    ax2.axvline(-1.0, color="#999999", linestyle=":", linewidth=1.0)

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(etiquetas_legibles, fontsize=9)
    ax2.invert_yaxis()
    ax2.set_xlim(-3.2, 3.2)
    ax2.set_xlabel("Desviaciones Estándar respecto a la Cohorte (Z-Score)")
    ax2.set_title("Desviación por Biomarcador frente a la Media", fontsize=11, fontweight="bold")
    ax2.grid(True, axis="x", linestyle=":", alpha=0.5, color="#cccccc")
    plt.tight_layout()
    st.pyplot(fig2)

# Tabla de resumen del vector ingresado
with st.expander("📋 Ver Vector de Entrada Crudo vs. Estandarizado"):
    comparacion_df = pd.DataFrame({
        "Variable": feature_names,
        "Valor Ingresado": np.round(entrada_df.values.ravel(), 2),
        "Media Cohorte": np.round(scaler.mean_, 2),
        "Desv. Estándar": np.round(scaler.scale_, 2),
        "Z-Score (Entrada Red)": np.round(entrada_std.ravel(), 3),
    })
    st.dataframe(comparacion_df, use_container_width=True, hide_index=True)
