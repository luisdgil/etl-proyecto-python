import pandas as pd

def extract():
    # Cargar archivo CSV de ejemplo
    df = pd.read_csv(r'.\data\ventas.csv' , encoding= 'utf-8')
    print('Datos extraídos:')
    print(df.head())
    return df

if __name__ == '__main__':
    extract()