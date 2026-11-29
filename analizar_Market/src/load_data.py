import pandas as pd
from pathlib import Path
from .config import PROCESSED_DATA_PATH, ENCODING


def load_raw_data(filepath: Path) -> pd.DataFrame:
    # Carga cualquier dataset CSV especificado en el parámetro filepath.
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"No se encontró el archivo de datos en: {filepath}")
    
    df = pd.read_csv(filepath, encoding=ENCODING)
    print(f"[LOAD] Cargados {len(df)} registros desde {filepath.name}")
    return df


def save_clean_data(df: pd.DataFrame, output_path: Path = PROCESSED_DATA_PATH) -> None:
    # Guarda el DataFrame procesado en el directorio configurado.
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding=ENCODING)
    print(f"[SAVE] Datos procesados guardados en: {output_path.name}")