from pathlib import Path

# ==========================================
# 1. RUTAS DINÁMICAS
# ==========================================
SRC_DIR = Path(__file__).resolve().parent
MODULE_DIR = SRC_DIR.parent                  # Carpeta 'analizar_Market'
DATA_DIR = MODULE_DIR / "data"
REPORTS_DIR = MODULE_DIR / "reports"

# ==========================================
# 2. ARCHIVOS EXACTOS DEL PROYECTO
# ==========================================
PROFILES_CSV_PATH = DATA_DIR / "profiles_38_52.csv"
RESPONSES_CSV_PATH = DATA_DIR / "responses_172_244.csv"
SESSIONS_CSV_PATH = DATA_DIR / "sessions_56_75.csv"
SQLITE_SEQ_CSV_PATH = DATA_DIR / "sqlite_sequence_all.csv"

# Archivo final consolidado y limpio
PROCESSED_DATA_PATH = DATA_DIR / "market_data_processed.csv"

# Configuración global y parámetros
ENCODING = "utf-8"
OUTLIER_PERCENTILE = 0.99