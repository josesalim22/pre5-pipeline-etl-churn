# Pipeline ETL de ingesta y limpieza — Telco Customer Churn

Pipeline modular en Python que extrae el dataset Telco Customer Churn (CSV),
lo limpia y lo guarda en formato Parquet, listo para la etapa de Machine Learning.

## Estructura
- main.py: orquesta el pipeline (extracción -> transformación -> carga)
- src/extraccion.py: lectura del CSV con tipos de datos optimizados y validación de esquema
- src/transformacion.py: normalización de nombres, duplicados y nulos
- src/carga.py: exportación a Parquet
- data/processed/: resultado del pipeline

## Instalación
1. Clonar el repositorio
2. Crear y activar un entorno virtual:
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
3. Instalar dependencias:
   python -m pip install -r requirements.txt
4. Descargar el dataset de Kaggle
   (https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
   y guardar WA_Fn-UseC_-Telco-Customer-Churn.csv en data/raw/
   (crear la carpeta si no existe). El dataset original no se incluye en el repositorio.

## Ejecución
Desde la carpeta raíz del proyecto:
   python main.py

## Etapas del pipeline
Es un pipeline ETL: los datos se transforman antes de cargarse en el destino.

### 1. Extracción
- Valida que el archivo exista y tenga las 21 columnas esperadas (protección ante cambios de esquema).
- Lee el CSV con tipos optimizados: category para textos repetitivos, int8/int16 para enteros
  pequeños y float32 para montos. customerID queda como string porque es único por cliente.
- Resultado: la memoria baja de 1,86 MB a 0,37 MB.

### 2. Transformación
- Nombres de columnas a snake_case (MonthlyCharges -> monthly_charges).
- Duplicados: se eliminan filas idénticas y clientes repetidos por customer_id.
  Se verificó: el dataset no tenía duplicados.
- Nulos: total_charges trae 11 valores vacíos. Corresponden a clientes con tenure = 0,
  que todavía no fueron facturados, por lo que se imputan con 0. Cualquier otro nulo se elimina.

### 3. Carga
Se exporta a data/processed/telco_churn_limpio.parquet.
Parquet es más eficiente que CSV para Machine Learning porque:
- conserva los tipos de datos (las categorías y los enteros optimizados no se pierden),
- es columnar: permite leer solo las columnas que usa el modelo,
- está comprimido: el CSV pesa 955 KB y el Parquet 186 KB.

El pipeline es idempotente: ejecutarlo varias veces con el mismo CSV produce el mismo resultado.