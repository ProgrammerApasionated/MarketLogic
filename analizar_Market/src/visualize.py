from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from .config import REPORTS_DIR


def plot_kpi_distribution(
    df: pd.DataFrame, column: str = None, save_fig: bool = True
):
    # Genera una gráfica de distribución para una columna numérica.
    if df is None or df.empty or not column or column not in df.columns:
        print("[VIS] No se pudo generar la gráfica de distribución (columna no válida).")
        return

    plt.figure(figsize=(8, 4))
    df[column].hist()
    plt.title(f"Distribución de {column}")
    plt.xlabel(column)
    plt.ylabel("Frecuencia")

    if save_fig:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        out_path = REPORTS_DIR / f"dist_{column}.png"
        plt.savefig(out_path, bbox_inches="tight")
        print(f"[VIS] Gráfico guardado en: {out_path.name}")
    plt.close()


def plot_correlation_heatmap(df: pd.DataFrame, save_fig: bool = True):
    # Dibuja un mapa de calor con las correlaciones de columnas numéricas.
    if df is None or df.empty:
        print("[VIS] No hay datos para generar el mapa de calor.")
        return

    numeric_df = df.select_dtypes(include=["number"])
    if numeric_df.empty or len(numeric_df.columns) < 2:
        print("[VIS] No hay suficientes columnas numéricas para correlación.")
        return

    plt.figure(figsize=(6, 5))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Matriz de Correlación", fontweight="bold")

    if save_fig:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        out_path = REPORTS_DIR / "correlation_heatmap.png"
        plt.savefig(out_path, bbox_inches="tight")
        print(f"[VIS] Gráfico guardado en: {out_path.name}")
    plt.close()