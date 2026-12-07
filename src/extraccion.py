"""Etapa 1 del pipeline: extracción del dataset con tipos de datos optimizados."""
import sys
from pathlib import Path

import pandas as pd

# Tipo de dato elegido para cada columna, pensando en ahorrar memoria (ver README)
TIPOS = {
    "customerID": "string",       # único por cliente: 'category' no ahorraría nada
    "gender": "category",
    "SeniorCitizen": "int8",      # solo 0 o 1
    "Partner": "category",
    "Dependents": "category",
    "tenure": "int16",            # meses: de 0 a 72
    "PhoneService": "category",
    "MultipleLines": "category",
    "InternetService": "category",
    "OnlineSecurity": "category",
    "OnlineBackup": "category",
    "DeviceProtection": "category",
    "TechSupport": "category",
    "StreamingTV": "category",
    "StreamingMovies": "category",
    "Contract": "category",
    "PaperlessBilling": "category",
    "PaymentMethod": "category",
    "MonthlyCharges": "float32",
    "TotalCharges": "string",     # trae espacios en blanco: se convierte en la transformación
    "Churn": "category",
}


def memoria_mb(df):
    """Memoria real que ocupa un DataFrame, en MB."""
    return df.memory_usage(deep=True).sum() / 1024**2


def extraer_datos(ruta_csv):
    """Lee el CSV aplicando los tipos optimizados. Detiene el pipeline si el archivo o el esquema no son los esperados."""
    ruta_csv = Path(ruta_csv)
    if not ruta_csv.exists():
        print(f"Error: no se encontró {ruta_csv}. Descarga el dataset (ver README).")
        sys.exit(1)

    # Validación de esquema: leemos solo los encabezados y comprobamos que estén todas las columnas
    columnas = pd.read_csv(ruta_csv, nrows=0).columns
    faltantes = set(TIPOS) - set(columnas)
    if faltantes:
        print(f"Error: al archivo le faltan columnas esperadas: {sorted(faltantes)}")
        sys.exit(1)

    df = pd.read_csv(ruta_csv, dtype=TIPOS)

    # Solo para documentar la mejora: la misma lectura sin indicar tipos
    df_sin_optimizar = pd.read_csv(ruta_csv)
    print(f"  {len(df)} filas leídas de {ruta_csv.name}")
    print(f"  Memoria: {memoria_mb(df_sin_optimizar):.2f} MB sin optimizar -> {memoria_mb(df):.2f} MB con tipos optimizados")
    return df