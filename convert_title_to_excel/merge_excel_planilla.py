import pandas as pd

def merge_excels():
    # Ajusta estos nombres a los reales
    archivo_falta = "BASE DE DATOS 2020 SONZINI.xlsx"   # el principal
    archivo_planillas = "output_2021.xlsx"  
    archivo_salida = "resultado_merged_2021.xlsx"

    # 1. Leemos ambos DataFrame
    df_falta = pd.read_excel(archivo_falta)
    df_planillas = pd.read_excel(archivo_planillas)

    # Limpiamos espacios en los nombres de columnas
    df_falta.columns = df_falta.columns.str.strip()
    df_planillas.columns = df_planillas.columns.str.strip()

    # Mostramos columnas para debug si hay error
    try:
        df_merged = df_falta.merge(
            df_planillas,
            how="left",
            left_on="Nº Expediente",
            right_on="N° Expediente"
        )
    except KeyError as e:
        print("Columnas en df_falta:", df_falta.columns.tolist())
        print("Columnas en df_planillas:", df_planillas.columns.tolist())
        raise
    # 3. Opcional: Elegir y reordenar las columnas finales
    #    Asumamos que en df_falta tienes Repartición, Orden, Año, CARATULA, etc.
    #    y de df_planillas te interesan Planilla/PDF, Tasa, etc.
    #    Ajusta a tus verdaderos encabezados.
    columnas_finales = [
        "Repartición", 
        "Orden",
        "Año",
        "expedienteSAC",
        "CARATULA",
        "Planilla/PDF"
    ]
    # Exportamos todas las columnas tal como quedan después del merge
    print("Columnas después del merge:", df_merged.columns.tolist())
    print("Primeras filas después del merge:")
    print(df_merged.head(10).to_string(index=False))
    print(f"\nCantidad de filas en el resultado: {len(df_merged)}")
    df_merged.to_excel(archivo_salida, index=False)
    print(f"Merge completado. Guardado en: {archivo_salida}")

if __name__ == "__main__":
    merge_excels()
