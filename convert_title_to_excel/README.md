# convert_title_to_excel

Conjunto de scripts para convertir, limpiar y unificar fuentes de datos (títulos y planillas) a formatos Excel homogéneos que consumen los bots (`presenta_escrito_bot` y `crea_demanda_bot`).

## Objetivo
- Leer fuentes en distintos formatos/años.
- Normalizar encabezados, tipos y valores.
- Unir y filtrar tablas.
- Exportar planillas listas para automatización.

## Scripts principales
- `convert_title_to_excel.py`: conversión de títulos a Excel.
- `convert_title_to_excel_with_ai_fulltext.py`: variante con extracción avanzada de texto.
- `convert_planilla_to_excel.py`, `convert_planilla_to_excel_2021.py`, `convert_planilla_to_excel_2023.py`: conversión de planillas por año/formato.
- `merge_excel_planilla.py`, `merge_excel_titulo.py`: unificación de múltiples Excel homogéneos.
- `merge_tables.py`, `merge_tables_escaneados.py`, `merge_titles_planillas.py`: merges específicos de tablas y escaneados.
- `convert_older_title_to_excel.py`, `convert_older_title_to_excel_filtered.py`: compatibilidad con formatos antiguos.

## Entradas típicas
- Carpetas `titles/`, `planillas/`, `TITLES ARCHIVED/` y similares (PDF/Excel).
- Algunas rutas pueden estar definidas dentro de cada script.

## Salidas
- Archivos `.xlsx` listos para cargar en `tables/` y consumir por los otros bots.

## Diagrama de flujo
```mermaid
graph TD
  A[Inicio]
  B[Leer fuentes]
  C[Normalizar encabezados y tipos]
  D[Limpiar y transformar]
  E[Unir o filtrar]
  F[Validaciones]
  G[Exportar xlsx]
  H[Usar en bots]

  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
  F --> G
  G --> H
```

## Ejecución
- Ejecutar el script requerido, por ejemplo:
  - `python convert_title_to_excel.py`
  - `python merge_titles_planillas.py`
- Revisar rutas/constantes internas antes de ejecutar.

## Dependencias
- `pandas`, `openpyxl` (y otras que cada script pueda requerir).

## Recomendaciones
- Mantener convenciones de nombres de columnas para compatibilidad.
- Documentar en comentarios cualquier transformación de campos clave.
- Validar y registrar filas descartadas/erróneas para auditoría.
