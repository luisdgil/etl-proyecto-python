import pandas as pd
import sqlite3
import os

def load():
    # Ruta al CSV transformado
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_path, 'data', 'ventas_transformadas.csv')

    # Leer CSV
    df = pd.read_csv(csv_path)

    # Conectar a SQLite (archivo ventas.db en la raíz del proyecto)
    db_path = os.path.join(base_path, 'ventas.db')
    conn = sqlite3.connect(db_path)

    # Cargar datos en la tabla 'ventas'
    df.to_sql('ventas', conn, if_exists='replace', index=False)

    print(f'Datos cargados correctamente en {db_path}')
    conn.close()

if __name__ == '__main__':
    load()
