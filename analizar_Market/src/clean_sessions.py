from pathlib import Path

# ==========================================
# 1. GESTIÓN DINÁMICA DE RUTAS
# ==========================================
# Path(__file__) es config.py -> .parent es src/ -> .parent.parent es la raíz del proyecto
SRC_DIR = Path(__file__).resolve().parent
MODULE_DIR = SRC_DIR.parent                  # Carpeta 'analizar_Market'
PROJECT_ROOT = MODULE_DIR.parent            # Raíz del repositorio

# Carpetas de E/S
DATA_DIR = MODULE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
REPORTS_DIR = MODULE_DIR / "reports"
DATABASE_DIR = PROJECT_ROOT / "database"

# ==========================================
# 2. ARCHIVOS DE ENTRADA Y SALIDA (RUTAS EXACTAS)
# ==========================================
# Nombres reales de tus datasets (cámbialos por los nombres exactos de tus CSV/JSON)
MARKET_DATA_RAW = RAW_DATA_DIR / "market_survey_results.csv"  # O el nombre de tu CSV original
PROFILES_JSON = DATABASE_DIR / "profiles.json"
QUESTIONS_JSON = DATABASE_DIR / "questions.json"
RECOMMENDATIONS_JSON = DATABASE_DIR / "recommendations.json"
SQLITE_DB_PATH = DATABASE_DIR / "db.sqlite"

# Archivo procesado resultante
MARKET_DATA_CLEAN = PROCESSED_DATA_DIR / "market_data_clean.csv"

# ==========================================
# 3. PARÁMETROS Y CONSTANTES DE NEGOCIO
# ==========================================
ENCODING = "utf-8"

# Columnas clave para análisis
KEY_COLUMNS = {
    "id": "user_id",
    "category": "market_segment",
    "score": "satisfaction_score",
    "timestamp": "created_at"
}

# Filtros por defecto
MIN_RESPONDENT_AGE = 18
DEFAULT_TOP_N = 5
import pandas as pd


def clean_session_records(df: pd.DataFrame) -> pd.DataFrame:
    """Limpia el DataFrame de sesiones eliminando duplicados e inconsistencias."""
    if df is None or df.empty:
        return df

    df_clean = df.copy()

    # Eliminar duplicados priorizando la columna clave si existe
    if "session_id" in df_clean.columns:
        df_clean = df_clean.drop_duplicates(subset=["session_id"])
    else:
        df_clean = df_clean.drop_duplicates()

    print(f"[CLEAN] Registros tras limpieza de sesiones: {len(df_clean)}")
    return df_clean