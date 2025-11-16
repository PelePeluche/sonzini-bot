import pandas as pd
import numpy as np

def merge_titles_output():
    """
    Merge entre titles.xlsx y output_2021.xlsx
    Matchea por:
    1. Repartición (titles) <-> Tasa (output_2021) con equivalencias
    2. Orden (titles) <-> N° de Orden (output_2021)
    """
    
    # Cargar las tablas
    print("Cargando archivos Excel...")
    df_titles = pd.read_excel('titles.xlsx')
    df_output = pd.read_excel('output_2021.xlsx')
    
    print(f"Filas en titles.xlsx: {len(df_titles)}")
    print(f"Filas en output_2021.xlsx: {len(df_output)}")
    
    # Diccionario de equivalencias Repartición <-> Tasa
    equivalencias = {
        'Inmueble': 'INM',
        'Automotor': 'AUT', 
        'Comercio e Industria': 'CI',
        'CI': 'CI',
        'INM': 'INM',
        'AUT': 'AUT'
    }
    
    # Crear columna auxiliar en titles para hacer el match
    df_titles['Tasa_equiv'] = df_titles['Repartición'].map(equivalencias)
    
    # Mostrar valores únicos para debug
    print("\n=== Valores únicos en Repartición (titles) ===")
    print(df_titles['Repartición'].value_counts())
    print("\n=== Valores únicos en Tasa (output_2021) ===")
    print(df_output['Tasa'].value_counts())
    
    # Limpiar y estandarizar los campos de orden
    df_titles['Orden_clean'] = df_titles['Orden'].astype(str).str.strip()
    df_output['Orden_clean'] = df_output['N° de Orden'].astype(str).str.strip()
    
    print("\n=== Ejemplos de Orden en titles ===")
    print(df_titles['Orden_clean'].head(10).tolist())
    print("\n=== Ejemplos de N° de Orden en output_2021 ===")
    print(df_output['Orden_clean'].head(10).tolist())
    
    # Hacer el merge por ambos campos
    df_merged = pd.merge(
        df_titles,
        df_output,
        left_on=['Tasa_equiv', 'Orden_clean'],
        right_on=['Tasa', 'Orden_clean'],
        how='inner',  # Solo filas que matchean en ambas tablas
        suffixes=('_titles', '_output')
    )
    
    print(f"\n=== Resultado del merge ===")
    print(f"Filas que matchearon: {len(df_merged)}")
    
    if len(df_merged) > 0:
        # Seleccionar columnas relevantes para el resultado final
        columnas_finales = [
            # De titles
            'Archivo', 'Nombre o Razón Social', 'CUIT', 'Repartición', 'Orden', 
            'Año', 'Identificador', 'Domicilio', 'Matrícula', 'Monto total', 'Tipo de Persona',
            # De output_2021
            'PDF', 'Nro de fila', 'N° Expediente', 'Actor y Demandado', 'Monto Demanda', 'Aporte'
        ]
        
        # Filtrar solo las columnas que existen
        columnas_existentes = [col for col in columnas_finales if col in df_merged.columns]
        df_final = df_merged[columnas_existentes]
        
        # Guardar resultado
        output_file = 'merged_titles_output_2021.xlsx'
        df_final.to_excel(output_file, index=False)
        print(f"Archivo guardado: {output_file}")
        
        # Mostrar primeras filas del resultado
        print("\n=== Primeras 3 filas del resultado ===")
        print(df_final.head(3))
        
        # Estadísticas
        print(f"\n=== Estadísticas ===")
        print(f"Total de columnas en resultado: {len(df_final.columns)}")
        print(f"Columnas: {df_final.columns.tolist()}")
        
    else:
        print("❌ No se encontraron matches entre las tablas.")
        print("Verificar:")
        print("1. Que las equivalencias Repartición <-> Tasa sean correctas")
        print("2. Que los formatos de Orden sean compatibles")
        
        # Debug: mostrar algunos valores para comparar
        print("\n=== Debug: Primeros valores para comparar ===")
        print("Titles - Repartición + Orden:")
        for i in range(min(5, len(df_titles))):
            print(f"  {df_titles.iloc[i]['Repartición']} + {df_titles.iloc[i]['Orden_clean']}")
        
        print("Output - Tasa + N° de Orden:")
        for i in range(min(5, len(df_output))):
            print(f"  {df_output.iloc[i]['Tasa']} + {df_output.iloc[i]['Orden_clean']}")

if __name__ == "__main__":
    merge_titles_output()
