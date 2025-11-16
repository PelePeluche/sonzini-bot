import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font
from pathlib import Path
import re

# ---------------- 1. Carga de las planillas ----------------
file_1 = Path("TF ENERO  PARA CARGAR SONZINI RAMIRO.xlsx")   # planilla 1
file_2 = Path("Iniciar demanda - Escaneos TF 12-2-2025.xlsx")                    # planilla 2

tabla_1 = pd.read_excel(file_1, sheet_name=0)   # usa la primera hoja
tabla_2 = pd.read_excel(file_2, sheet_name=0)

# --------------- 2. Preparar la clave de merge -------------
tabla_1["Causa"] = tabla_1["Causa"].astype(str).str.strip()

tabla_2["Causa"] = (
    tabla_2["Archivo"]
    .astype(str)
    .str.replace(r"\.pdf$", "", regex=True)      # quita “.pdf”
    .str.strip()
)

# --------------- 3. Unir (solo coincidencias) --------------
merged_table = pd.merge(
    tabla_1,
    tabla_2,
    on="Causa",
    how="inner",               # << SOLO filas que matchean
    suffixes=("_p1", "_p2")
)

# Limpieza opcional de “Domicilio”
if "Domicilio" in merged_table.columns:
    merged_table["Domicilio"] = merged_table["Domicilio"].apply(
        lambda x: re.sub(r"N[*”?:]", "N°", x) if isinstance(x, str) else x
    )

# --------------- 4. Guardar y formatear --------------------
output_path = "tables_merged_2.xlsx"
merged_table.to_excel(output_path, index=False)

# --- Formato básico con openpyxl ---
wb = load_workbook(output_path)
ws = wb.active

# Encabezados en negrita
for cell in ws[1]:
    cell.font = Font(bold=True)

# Ajuste automático del ancho de columnas
for column in ws.columns:
    max_len = max(len(str(cell.value)) if cell.value is not None else 0
                  for cell in column)
    ws.column_dimensions[column[0].column_letter].width = max_len + 2

wb.save(output_path)

print(f"Archivo guardado como «{output_path}» con sólo las filas coincidentes y formato básico.")
