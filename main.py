"""Ejecuta el pipeline ETL completo: extracción -> transformación -> carga."""
from pathlib import Path

from src.carga import cargar_datos
from src.extraccion import extraer_datos
from src.transformacion import transformar_datos

RUTA_ENTRADA = Path("data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv")
RUTA_SALIDA = Path("data/processed/telco_churn_limpio.parquet")


def ejecutar_pipeline():
    print("Extracción:")
    df = extraer_datos(RUTA_ENTRADA)

    df = transformar_datos(df)

    print("Carga:")
    cargar_datos(df, RUTA_SALIDA)
    print("Pipeline ejecutado correctamente.")


if __name__ == "__main__":
    ejecutar_pipeline()