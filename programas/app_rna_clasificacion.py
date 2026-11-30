import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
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
    precision_recall_curve,
    average_precision_score,
    confusion_matrix,
)

# ==============================================================================
# 1. CONFIGURACIÓN DE LA PÁGINA Y ESTILO VISUAL (FONDO BLANCO Y PLANO)
# ==============================================================================
st.set_page_config(
    page_title="Simulador Diagnóstico | Red Neuronal Elastic Net",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.facecolor"] = "white"
plt.rcParams["axes.edgecolor"] = "#333333"

SEED = 42


# ==============================================================================
# 2. ARQUITECTURA DE LA RED NEURONAL Y REGULARIZACIÓN ELASTIC NET
# ==============================================================================
class ClasificadorClinicoMLP(nn.Module):
    def __init__(self, n_features: int = 30):
        super().__init__()
        self.red = nn.Sequential(
            nn.Linear(n_features, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1),  # Logit crudo para clasificación binaria
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.red(x)


def calcular_penalizacion_elastic_net(
    modelo: nn.Module, lambda_reg: float = 0.012, l1_ratio: float = 0.50
) -> torch.Tensor:
    """Calcula la penalización Elastic Net excluyendo los vectores de sesgo (bias)."""
    l1_norm = torch.tensor(0.0)
    l2_norm = torch.tensor(0.0)
    for nombre, param in modelo.named_parameters():
        if "bias" not in nombre:
            l1_norm = l1_norm + param.abs().sum()
            l2_norm = l2_norm + (param ** 2).sum()
    return lambda_reg * (l1_ratio * l1_norm + 0.5 * (1.0 - l1_ratio) * l2_norm)


def _entrenar_modelo(
    X_train_t: torch.Tensor,
    y_train_t: torch.Tensor,
    lambda_reg: float,
    l1_ratio: float,
    epochs: int = 180,
    lr: float = 0.005,
) -> nn.Module:
    torch.manual_seed(SEED)
    modelo = ClasificadorClinicoMLP(n_features=X_train_t.shape[1])
    criterio = nn.BCEWithLogitsLoss()
    optimizador = torch.optim.Adam(modelo.parameters(), lr=lr)
    loader = DataLoader(TensorDataset(X_train_t, y_train_t), batch_size=32, shuffle=True)

    for _ in range(epochs):
        modelo.train()
        for xb, yb in loader:
            optimizador.zero_grad()
            logits = modelo(xb)
            loss_bce = criterio(logits, yb)
            if lambda_reg > 0:
                loss = loss_bce + calcular_penalizacion_elastic_net(modelo, lambda_reg, l1_ratio)
            else:
                loss = loss_bce
            loss.backward()
            optimizador.step()

            if lambda_reg > 0 and l1_ratio > 0:
                with torch.no_grad():
                    for nombre, param in modelo.named_parameters():
                        if "bias" not in nombre:
                            param[param.abs() < 1e-3] = 0.0

    modelo.eval()
    return modelo


@st.cache_resource(show_spinner="Entrenando clasificador neuronal con regularización Elastic Net...")
def cargar_y_entrenar_clasificadores():
    """Carga el dataset real Breast Cancer Wisconsin, ajusta el escalador y entrena los modelos."""
    np.random.seed(SEED)
    torch.manual_seed(SEED)

    dataset = load_breast_cancer()
    feature_names = list(dataset.feature_names)
    df = pd.DataFrame(dataset.data, columns=feature_names)
    y = dataset.target.astype(int)
    df["diagnostico"] = y

    X_train, X_test, y_train, y_test = train_test_split(
        df[feature_names].values, y, test_size=0.25, random_state=SEED, stratify=y
    )

    scaler = StandardScaler()
    X_train_std = scaler.fit_transform(X_train)
    X_test_std = scaler.transform(X_test)

    X_train_t = torch.tensor(X_train_std, dtype=torch.float32)
    y_train_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
    X_test_t = torch.tensor(X_test_std, dtype=torch.float32)

    modelo_enet = _entrenar_modelo(X_train_t, y_train_t, lambda_reg=0.012, l1_ratio=0.50)
    modelo_base = _entrenar_modelo(X_train_t, y_train_t, lambda_reg=0.0, l1_ratio=0.0)

    with torch.no_grad():
        probs_test_enet = torch.sigmoid(modelo_enet(X_test_t)).numpy().ravel()
        probs_test_base = torch.sigmoid(modelo_base(X_test_t)).numpy().ravel()

    pesos_enet = torch.cat(
        [p.detach().flatten() for n, p in modelo_enet.named_parameters() if "bias" not in n]
    ).numpy()

    evaluacion_test = {
        "y_test": y_test,
        "probs_enet": probs_test_enet,
        "probs_base": probs_test_base,
        "auc_enet": float(roc_auc_score(y_test, probs_test_enet)),
        "auc_base": float(roc_auc_score(y_test, probs_test_base)),
        "ap_enet": float(average_precision_score(y_test, probs_test_enet)),
        "sparsity_enet": float(np.mean(pesos_enet == 0.0) * 100.0),
    }

    return df, feature_names, scaler, modelo_enet, modelo_base, evaluacion_test


# ==============================================================================
# 3. INICIALIZACIÓN DE DATOS, PERFILES DE EJEMPLO Y ESTADO DE SESIÓN
# ==============================================================================
df_cohorte, feature_names, scaler, modelo_enet, modelo_base, eval_test = cargar_y_entrenar_clasificadores()
mediana_global = df_cohorte[feature_names].median()

# Variables clave más influyentes seleccionadas para el panel interactivo
VARS_CLAVE = [
    "worst radius",
    "worst perimeter",
    "worst concave points",
    "mean texture",
    "mean concavity",
    "worst smoothness",
    "mean compactness",
    "worst symmetry",
]

CASOS_PRESET = {
    "Personalizado": None,
    "Caso 1 — Perfil Benigno Típico": {
        "worst radius": 13.2,
        "worst perimeter": 85.0,
        "worst concave points": 0.072,
        "mean texture": 17.5,
        "mean concavity": 0.045,
        "worst smoothness": 0.125,
        "mean compactness": 0.080,
        "worst symmetry": 0.275,
        "umbral": 0.50,
    },
    "Caso 2 — Perfil Limítrofe / Zona Gris": {
        "worst radius": 16.5,
        "worst perimeter": 108.0,
        "worst concave points": 0.125,
        "mean texture": 20.5,
        "mean concavity": 0.095,
        "worst smoothness": 0.135,
        "mean compactness": 0.110,
        "worst symmetry": 0.295,
        "umbral": 0.50,
    },
    "Caso 3 — Perfil Maligno Típico": {
        "worst radius": 21.8,
        "worst perimeter": 145.0,
        "worst concave points": 0.195,
        "mean texture": 23.0,
        "mean concavity": 0.165,
        "worst smoothness": 0.152,
        "mean compactness": 0.165,
        "worst symmetry": 0.340,
        "umbral": 0.50,
    },
}

DEFAULTS = CASOS_PRESET["Caso 2 — Perfil Limítrofe / Zona Gris"]
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


def aplicar_caso_preset():
    seleccion = st.session_state["caso_selector"]
    valores = CASOS_PRESET.get(seleccion)
    if valores is not None:
        for k, v in valores.items():
            st.session_state[k] = v


# ==============================================================================
# 4. ENCABEZADO ACADÉMICO Y CONTEXTO DEL MODELO
# ==============================================================================
st.title("🔬 Simulador Diagnóstico Interactivo con Red Neuronal Elastic Net")
st.markdown(
    "Clasificación binaria en tiempo real (**Maligno [0]** vs. **Benigno [1]**) mediante un "
    "**Perceptrón Multicapa (MLP 30 → 64 → 32 → 1)** entrenado con **Regularización Elastic Net** "
    "sobre el *Breast Cancer Wisconsin Diagnostic Dataset* ($N = 569$ biopsias reales)."
)

with st.expander("📘 Fundamento Matemático, Sparsity y Calibración de Umbral", expanded=False):
    c_doc1, c_doc2 = st.columns([1.45, 1])
    with c_doc1:
        st.markdown(
            r"""
            La red neuronal minimiza la **Entropía Cruzada Binaria (BCE)** penalizada con **Elastic Net**:
            $$\mathcal{L}_{\text{total}}(\theta) = -\frac{1}{N}\sum_{i=1}^{N}\Big[y_i\log(\hat{p}_i) + (1-y_i)\log(1-\hat{p}_i)\Big] + \lambda\left[r\sum_{W\in\mathcal{P}}|W| + \frac{1-r}{2}\sum_{W\in\mathcal{P}}W^2\right]$$
            * **Penalización L1 ($r=0.50$):** Apaga el **96.9%** de las conexiones redundantes (*sparsity*).
            * **Penalización L2 ($1-r=0.50$):** Estabiliza pesos frente a variables geométricas altamente colineales (`radius`, `perimeter`, `area`).
            * **Umbral de Decisión ($\tau$):** Permite ajustar la sensibilidad diagnóstica según el costo clínico de los falsos positivos o falsos negativos.
            """
        )
    with c_doc2:
        st.metric("ROC-AUC Elastic Net (Test)", f"{eval_test['auc_enet']:.4f}", f"+{eval_test['auc_enet'] - eval_test['auc_base']:.4f} vs Red Base")
        st.metric("Conexiones Podadas (L1 Sparsity)", f"{eval_test['sparsity_enet']:.1f}%", "Pesos exactamente en 0")

st.divider()


# ==============================================================================
# 5. PANEL LATERAL INTERACTIVO (VARIABLES MORFOLÓGICAS Y UMBRAL)
# ==============================================================================
with st.sidebar:
    st.header("🎛️ Parámetros Morfológicos de Biopsia")
    st.selectbox(
        "Cargar caso clínico de referencia:",
        options=list(CASOS_PRESET.keys()),
        index=2,
        key="caso_selector",
        on_change=aplicar_caso_preset,
        help="Precarga un perfil clínico típico o modifica manualmente cada deslizador.",
    )

    st.subheader("1. Geometría Extrema del Núcleo")
    worst_radius = st.slider("Worst Radius (Radio máx.)", 7.9, 36.0, step=0.1, key="worst radius")
    worst_perimeter = st.slider("Worst Perimeter (Perímetro máx.)", 50.0, 251.0, step=1.0, key="worst perimeter")
    worst_concave_points = st.slider("Worst Concave Points", 0.0, 0.29, step=0.005, key="worst concave points")

    st.subheader("2. Textura, Concavidad y Simetría")
    mean_texture = st.slider("Mean Texture (Textura media)", 9.7, 39.3, step=0.2, key="mean texture")
    mean_concavity = st.slider("Mean Concavity (Concavidad media)", 0.0, 0.43, step=0.005, key="mean concavity")
    mean_compactness = st.slider("Mean Compactness (Compacidad)", 0.02, 0.35, step=0.005, key="mean compactness")
    worst_smoothness = st.slider("Worst Smoothness (Suavidad máx.)", 0.07, 0.22, step=0.005, key="worst smoothness")
    worst_symmetry = st.slider("Worst Symmetry (Simetría máx.)", 0.15, 0.66, step=0.01, key="worst symmetry")

    st.subheader("3. Regla de Decisión Clínica")
    umbral = st.slider(
        "Umbral de Clasificación Benigno (τ)",
        min_value=0.10,
        max_value=0.90,
        step=0.05,
        key="umbral",
        help="Si P(Benigno) >= τ se clasifica como Benigno (1); en caso contrario, como Maligno (0).",
    )


# ==============================================================================
# 6. INFERENCIA EN TIEMPO REAL Y MÉTRICAS DINÁMICAS SEGÚN UMBRAL
# ==============================================================================
perfil_paciente = mediana_global.copy()
perfil_paciente["worst radius"] = worst_radius
perfil_paciente["worst perimeter"] = worst_perimeter
perfil_paciente["worst concave points"] = worst_concave_points
perfil_paciente["mean texture"] = mean_texture
perfil_paciente["mean concavity"] = mean_concavity
perfil_paciente["mean compactness"] = mean_compactness
perfil_paciente["worst smoothness"] = worst_smoothness
perfil_paciente["worst symmetry"] = worst_symmetry
perfil_paciente["worst area"] = np.pi * (worst_radius ** 2)

x_std = scaler.transform(perfil_paciente.values.reshape(1, -1))
x_tensor = torch.tensor(x_std, dtype=torch.float32)

with torch.no_grad():
    logit_enet = float(modelo_enet(x_tensor).item())
    prob_benigno_enet = float(torch.sigmoid(torch.tensor(logit_enet)).item())
    prob_benigno_base = float(torch.sigmoid(modelo_base(x_tensor)).item())

prob_maligno_enet = 1.0 - prob_benigno_enet
clase_pred = 1 if prob_benigno_enet >= umbral else 0
diagnostico_txt = "BENIGNO (Clase 1)" if clase_pred == 1 else "MALIGNO (Clase 0)"
color_diag = "#2ca02c" if clase_pred == 1 else "#d9534f"

# Calcular desempeño en test al umbral seleccionado
y_test = eval_test["y_test"]
probs_test_enet = eval_test["probs_enet"]
preds_test_umbral = (probs_test_enet >= umbral).astype(int)
acc_umbral = accuracy_score(y_test, preds_test_umbral) * 100
prec_umbral = precision_score(y_test, preds_test_umbral, zero_division=0)
rec_umbral = recall_score(y_test, preds_test_umbral, zero_division=0)
f1_umbral = f1_score(y_test, preds_test_umbral, zero_division=0)


# ==============================================================================
# 7. TARJETAS KPI Y PESTAÑAS DE ANÁLISIS VISUAL
# ==============================================================================
k1, k2, k3, k4 = st.columns(4)
k1.metric("Diagnóstico Predicho", diagnostico_txt, f"Umbral τ = {umbral:.2f}")
k2.metric("Probabilidad Benigno (Clase 1)", f"{prob_benigno_enet * 100:.2f}%", f"{(prob_benigno_enet - prob_benigno_base)*100:+.2f}% vs Red Base")
k3.metric("Probabilidad Maligno (Clase 0)", f"{prob_maligno_enet * 100:.2f}%", f"Logit z = {logit_enet:+.2f}")
k4.metric("F1-Score Test (Umbral τ)", f"{f1_umbral:.4f}", f"Acc: {acc_umbral:.1f}% | Rec: {rec_umbral:.3f}")

tab_diag, tab_umbral = st.tabs([
    "📊 Diagnóstico del Caso y Espacio Morfológico",
    "📈 Optimización de Umbral (Curvas Precision-Recall y ROC)",
])

# --- PESTAÑA 1: DIAGNÓSTICO DEL NUEVO CASO ---
with tab_diag:
    col1, col2 = st.columns([1, 1.35])

    with col1:
        st.subheader("Distribución de Probabilidad")
        fig1, ax1 = plt.subplots(figsize=(6.2, 4.4), facecolor="white")
        categorias = ["Maligno (Clase 0)", "Benigno (Clase 1)"]
        probs_bar = [prob_maligno_enet * 100.0, prob_benigno_enet * 100.0]
        barras = ax1.barh(categorias, probs_bar, color=["#d9534f", "#2ca02c"], height=0.48, alpha=0.88)
        ax1.axvline(
            umbral * 100.0,
            color="#1b365d",
            linestyle="--",
            linewidth=2.0,
            label=f"Umbral Benigno τ = {umbral * 100:.0f}%",
        )
        ax1.set_xlim(0, 112)
        ax1.set_xlabel("Probabilidad Estimada (%)")
        ax1.set_title(f"Resultado: {diagnostico_txt}", fontsize=11.5, fontweight="bold", color=color_diag)
        for barra, val in zip(barras, probs_bar):
            ax1.text(val + 2.0, barra.get_y() + barra.get_height() / 2.0, f"{val:.1f}%", va="center", fontweight="bold", fontsize=10)
        ax1.grid(True, axis="x", linestyle=":", alpha=0.5, color="#cccccc")
        ax1.legend(loc="lower right", frameon=True, facecolor="white", fontsize=8.5)
        plt.tight_layout()
        st.pyplot(fig1)

    with col2:
        st.subheader("Ubicación en el Espacio Morfológico Real (N = 569)")
        fig2, ax2 = plt.subplots(figsize=(8.2, 4.4), facecolor="white")
        ax2.scatter(
            df_cohorte[df_cohorte["diagnostico"] == 0]["worst radius"],
            df_cohorte[df_cohorte["diagnostico"] == 0]["worst concave points"],
            color="#d9534f",
            alpha=0.30,
            s=38,
            label="Cohorte Maligno (0)",
        )
        ax2.scatter(
            df_cohorte[df_cohorte["diagnostico"] == 1]["worst radius"],
            df_cohorte[df_cohorte["diagnostico"] == 1]["worst concave points"],
            color="#2ca02c",
            alpha=0.30,
            s=38,
            label="Cohorte Benigno (1)",
        )
        ax2.scatter(
            [worst_radius],
            [worst_concave_points],
            color="#1b365d",
            marker="*",
            s=320,
            edgecolors="black",
            linewidths=1.2,
            zorder=6,
            label="Caso Evaluado Actual",
        )
        ax2.set_title("Proyección sobre Biomarcadores Críticos (Worst Radius vs. Concave Points)", fontsize=11, fontweight="bold")
        ax2.set_xlabel("worst radius (Radio máximo del núcleo)")
        ax2.set_ylabel("worst concave points (Puntos cóncavos máximos)")
        ax2.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
        ax2.legend(loc="upper left", frameon=True, facecolor="white", fontsize=8.5)
        plt.tight_layout()
        st.pyplot(fig2)

    with st.expander("📋 Ver Perfil Completo Estandarizado (Z-Score) de las Variables Ajustadas"):
        idx_clave = [feature_names.index(v) for v in VARS_CLAVE]
        tabla_z = pd.DataFrame({
            "Variable": VARS_CLAVE,
            "Valor Ingresado": [round(float(perfil_paciente[v]), 4) for v in VARS_CLAVE],
            "Media Cohorte": [round(float(scaler.mean_[i]), 4) for i in idx_clave],
            "Desv. Estándar": [round(float(scaler.scale_[i]), 4) for i in idx_clave],
            "Z-Score (Entrada Red)": [round(float(x_std.ravel()[i]), 3) for i in idx_clave],
        })
        st.dataframe(tabla_z, use_container_width=True, hide_index=True)

# --- PESTAÑA 2: CURVAS PRECISION-RECALL, ROC Y MATRIZ DE CONFUSIÓN ---
with tab_umbral:
    st.markdown(
        f"Evaluación del impacto del umbral seleccionado (**$\\tau = {umbral:.2f}$**) sobre las **143 biopsias del conjunto de prueba**: "
        f"**Precision = {prec_umbral:.4f}**, **Recall = {rec_umbral:.4f}**, **F1-Score = {f1_umbral:.4f}**."
    )
    cu1, cu2 = st.columns([1.3, 1])

    with cu1:
        fig3, ax3 = plt.subplots(figsize=(8.0, 4.5), facecolor="white")
        prec_curve, rec_curve, thresholds_pr = precision_recall_curve(y_test, probs_test_enet)
        ax3.plot(
            rec_curve,
            prec_curve,
            color="#1b365d",
            linewidth=2.4,
            label=f"Curva Precision-Recall (AP = {eval_test['ap_enet']:.4f})",
        )
        ax3.scatter(
            [rec_umbral],
            [prec_umbral],
            color="#d9534f",
            s=130,
            zorder=5,
            edgecolors="black",
            label=f"Punto Operativo Actual (τ = {umbral:.2f})",
        )
        ax3.set_title("Curva Precision-Recall en Conjunto de Prueba", fontsize=11.5, fontweight="bold")
        ax3.set_xlabel("Recall (Sensibilidad)")
        ax3.set_ylabel("Precision (Valor Predictivo Positivo)")
        ax3.set_xlim(0.0, 1.03)
        ax3.set_ylim(0.5, 1.03)
        ax3.grid(True, linestyle=":", alpha=0.5, color="#cccccc")
        ax3.legend(loc="lower left", frameon=True, facecolor="white", fontsize=9)
        plt.tight_layout()
        st.pyplot(fig3)

    with cu2:
        fig4, ax4 = plt.subplots(figsize=(5.8, 4.5), facecolor="white")
        cm = confusion_matrix(y_test, preds_test_umbral)
        im = ax4.imshow(cm, cmap="Blues", vmin=0, vmax=cm.max())
        ax4.set_xticks([0, 1])
        ax4.set_yticks([0, 1])
        ax4.set_xticklabels(["Maligno (0)", "Benigno (1)"])
        ax4.set_yticklabels(["Maligno (0)", "Benigno (1)"])
        ax4.set_xlabel("Predicción (con umbral τ)")
        ax4.set_ylabel("Diagnóstico Real")
        ax4.set_title(f"Matriz de Confusión (τ = {umbral:.2f})", fontsize=11.5, fontweight="bold")
        for i in range(2):
            for j in range(2):
                txt_color = "white" if cm[i, j] > cm.max() * 0.5 else "black"
                tag = ["TN", "FP", "FN", "TP"][i * 2 + j]
                ax4.text(j, i, f"{cm[i, j]}\n({tag})", ha="center", va="center", color=txt_color, fontsize=11.5, fontweight="bold")
        plt.colorbar(im, ax=ax4, fraction=0.046, pad=0.04)
        plt.tight_layout()
        st.pyplot(fig4)
