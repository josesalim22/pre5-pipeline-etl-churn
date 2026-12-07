"""Etapa 2 del pipeline: limpieza y transformación."""
import re

import pandas as pd


def normalizar_nombres(df):
    """Pasa los nombres de columnas a snake_case: 'MonthlyCharges' -> 'monthly_charges'."""
    nuevos_nombres = []
    for columna in df.columns:
        nombre = columna.strip()
        nombre = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", nombre)  # inserta '_' antes de cada mayúscula interna
        nombre = nombre.replace(" ", "_").lower()
        nuevos_nombres.append(nombre)
    df = df.copy()
    df.columns = nuevos_nombres
    return df


def eliminar_duplicados(df):
    """Elimina filas repetidas y clientes repetidos (cada cliente debe aparecer una sola vez)."""
    filas_antes = len(df)
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset="customer_id", keep="first")
    print(f"  Duplicados eliminados: {filas_antes - len(df)}")
    return df


def tratar_nulos(df):
    """Convierte total_charges a número e imputa o elimina los nulos según el caso."""
    df = df.copy()
    # Los espacios en blanco no son números: con errors='coerce' se convierten en nulos
    df["total_charges"] = pd.to_numeric(df["total_charges"].str.strip(), errors="coerce")

    # Clientes con 0 meses de antigüedad todavía no fueron facturados: su total es 0
    nulos = df["total_charges"].isna()
    clientes_nuevos = nulos & (df["tenure"] == 0)
    df.loc[clientes_nuevos, "total_charges"] = 0.0
    print(f"  total_charges: {clientes_nuevos.sum()} nulos imputados con 0 (clientes con tenure = 0)")

    # Cualquier otro nulo no tiene una explicación de negocio: esas filas se eliminan
    filas_antes = len(df)
    df = df.dropna()
    print(f"  Filas eliminadas por otros nulos: {filas_antes - len(df)}")

    df["total_charges"] = df["total_charges"].astype("float32")
    return df


def transformar_datos(df):
    """Aplica todas las transformaciones en orden."""
    print("Transformación:")
    df = normalizar_nombres(df)
    df = eliminar_duplicados(df)
    df = tratar_nulos(df)
    return df