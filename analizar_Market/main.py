import sys
from pathlib import Path

# Añadir la raíz al sys.path
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from src import (
    load_raw_data,
    save_clean_data,
    clean_session_records,
    apply_feature_engineering,
    calculate_kpis,
    get_top_performing_regions,
    plot_kpi_distribution,
    plot_correlation_heatmap,
)
from src.config import (
    PROFILES_CSV_PATH,
    RESPONSES_CSV_PATH,
    SESSIONS_CSV_PATH,
    PROCESSED_DATA_PATH,
)


def run_pipeline():
    print("=" * 60)
    print("INICIANDO PIPELINE DE ANÁLISIS DE MERCADO")
    print("=" * 60)

    # 1. Carga de datos
    print("\n[1/5] Cargando archivos CSV...")
    df_profiles = load_raw_data(PROFILES_CSV_PATH)
    df_responses = load_raw_data(RESPONSES_CSV_PATH)
    df_sessions = load_raw_data(SESSIONS_CSV_PATH)

    # 2. Limpieza e Integración adaptada a tus columnas reales
    print("\n[2/5] Limpiando datos y cruzando tablas por session_id...")
    df_sessions_clean = clean_session_records(df_sessions)

    df_sessions_renamed = df_sessions_clean.rename(
        columns={"id": "session_id", "created_at": "session_created_at"}
    )
    df_profiles_renamed = df_profiles.rename(
        columns={"created_at": "profile_created_at"}
    )
    df_responses_renamed = df_responses.rename(
        columns={"created_at": "response_created_at"}
    )

    df_merged = df_sessions_renamed.merge(
        df_profiles_renamed, on="session_id", how="inner"
    ).merge(df_responses_renamed, on="session_id", how="left")

    print(
        f"[MERGE] Tabla unificada: {len(df_merged)} filas x {len(df_merged.columns)} columnas."
    )

    # 3. Transformación
    print("\n[3/5] Aplicando transformaciones de negocio...")
    df_transformed = apply_feature_engineering(df_merged)
    save_clean_data(df_transformed, output_path=PROCESSED_DATA_PATH)

    # 4. Análisis
    print("\n[4/5] Calculando KPIs...")
    kpis = calculate_kpis(df_transformed)
    for key, val in kpis.items():
        print(f"  • {key}: {val}")

    # 5. Reportes visuales
    print("\n[5/5] Generando visualizaciones...")
    num_cols = df_transformed.select_dtypes(include=["number"]).columns
    if len(num_cols) > 0:
        plot_kpi_distribution(df_transformed, column=num_cols[0], save_fig=True)
    plot_correlation_heatmap(df_transformed, save_fig=True)

    print("\n" + "=" * 60)
    print(" PIPELINE COMPLETADO CON ÉXITO")
    print("=" * 60)


if __name__ == "__main__":
    run_pipeline()