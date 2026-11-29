import pandas as pd


def calculate_kpis(df: pd.DataFrame) -> dict:
    # Calcula indicadores clave de rendimiento (KPIs) sobre el DataFrame unificado.
    if df is None or df.empty:
        return {"total_registros": 0}

    kpis = {
        "total_registros_unificados": len(df),
        "total_columnas": len(df.columns),
    }

    # Si existe la columna 'score' (proveniente de profiles_38_52.csv)
    if "score" in df.columns:
        kpis["score_promedio"] = round(df["score"].mean(), 2)
        kpis["score_maximo"] = df["score"].max()
        kpis["score_minimo"] = df["score"].min()
    else:
        # Respaldo dinámico si no encuentra 'score'
        num_cols = df.select_dtypes(include=["number"]).columns.tolist()
        if len(num_cols) > 0:
            col_target = num_cols[0]
            kpis[f"promedio_{col_target}"] = round(df[col_target].mean(), 2)

    return kpis


def get_top_performing_regions(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    # Devuelve un resumen de perfiles ordenado por puntuación.
    if df is None or df.empty:
        return pd.DataFrame()

    group_col = None
    for candidate in ["perfil_id", "state", "session_id"]:
        if candidate in df.columns:
            group_col = candidate
            break

    if group_col and "score" in df.columns:
        return (
            df.groupby(group_col)["score"]
            .mean()
            .reset_index()
            .sort_values(by="score", ascending=False)
            .head(top_n)
        )

    return df.head(top_n)