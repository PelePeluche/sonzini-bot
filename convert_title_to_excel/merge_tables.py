import pandas as pd

def merge_specific_fields(file1_path, file2_path, key_column, output_path):
    # Load the tables
    table1 = pd.read_excel(file1_path)
    table2 = pd.read_excel(file2_path)

    # Select specific columns from each table
    table1_selected = table1.drop(columns=["Presentación", "IdSAC", "IdReference"], errors="ignore")
    table2_selected = table2[[key_column, "Presentación", "IdSAC", "IdReference"]]

    # Merge the tables based on the key column
    merged_table = pd.merge(table1_selected, table2_selected, on=key_column, how="outer")

    # Save the merged table
    merged_table.to_excel(output_path, index=False)

    return merged_table

# Example usage
if __name__ == "__main__":
    file1_path = "crea_demanda_bot/tables/titles copy.xlsx"
    file2_path = "crea_demanda_bot/tables/Sonzini - Iniciar demanda con IdSAC - 2024 copy.xlsx"
    key_column = "Archivo"
    output_path = "Merged_Tables_Specific_Fields.xlsx"

    merged_table = merge_specific_fields(file1_path, file2_path, key_column, output_path)
    print(f"Merged table saved to {output_path}")
