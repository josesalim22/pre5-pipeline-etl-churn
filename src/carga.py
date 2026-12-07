"""Etapa 3 del pipeline: carga del resultado en formato Parquet."""
from pathlib import Path


def cargar_datos(df, ruta_salida):
    """Guarda el DataFrame limpio en Parquet."""
    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(ruta_salida, index=False)
    tamano_kb = ruta_salida.stat().st_size / 1024
    print(f"  {len(df)} filas guardadas en {ruta_salida} ({tamano_kb:.0f} KB)")