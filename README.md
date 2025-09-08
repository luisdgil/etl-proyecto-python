# Proyecto con Python y SQLite

## Descripción
Pipeline ETL que extrae datos de un CSV (`ventas.csv`), transforma los datos (agrega columna `total_venta` y limpia nombres de productos) y los carga en una base de datos SQLite (`ventas.db`).

## Estructura del proyecto

etl-proyecto-ejemplo/
├─ data/
│ ├─ ventas.csv
│ └─ ventas_transformadas.csv
├─ scripts/
│ ├─ extract.py
│ ├─ transform.py
│ └─ load.py
├─ venv/
├─ ventas.db
└─ README.md

## Requisitos
- Python ≥ 3.8
- Librerías: pandas, sqlalchemy

## Cómo ejecutar
1. Activar entorno virtual:
```powershell
.\venv\Scripts\Activate.ps1

