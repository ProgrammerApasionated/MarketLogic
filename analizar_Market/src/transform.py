import pandas as pd
from .config import OUTLIER_PERCENTILE


def apply_feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    # Aplica transformaciones de datos y crea columnas calculadas.
    if df is None or df.empty:
        return df

    df_transformed = df.copy()

    # Si existen columnas temporales, las convierte a datetime
    for col in df_transformed.columns:
        if "time" in col.lower() or "date" in col.lower() or "created" in col.lower():
            df_transformed[col] = pd.to_datetime(df_transformed[col], errors="coerce")

    return df_transformed


def remove_outliers(df: pd.DataFrame, column: str) -> pd.DataFrame:
    # Elimina valores atípicos de una columna numérica.
    if df is None or column not in df.columns:
        return df

    cutoff = df[column].quantile(OUTLIER_PERCENTILE)
    return df[df[column] <= cutoff]