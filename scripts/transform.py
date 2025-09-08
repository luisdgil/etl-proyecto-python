import pandas as pd
import os

def transform():
    # Ruta al CSV
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_path, 'data', 'ventas.csv')

    # Leer CSV
    df = pd.read_csv(csv_path, encoding='utf-8')

    # Crear columna total_venta
    df['total_venta'] = df['cantidad'] * df['precio']

    # Limpiar nombres de productos (ejemplo simple)
    df['producto'] = df['producto'].str.title()

    print('Datos transformados:')
    print(df.head())

    # Guardar CSV transformado opcionalmente
    df.to_csv(os.path.join(base_path, 'data', 'ventas_transformadas.csv'), index=False)
    return df

if __name__ == '__main__':
    transform()
