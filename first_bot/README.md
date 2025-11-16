# first_bot

Variante/versión inicial de `presenta_escrito_bot`. Implementa el mismo flujo general: presentar un escrito sobre expedientes existentes (IdSAC) con una plantilla `.docx` y adjuntos.

## Objetivo
- Leer filas de un Excel.
- Rellenar variables `{{variable}}` en una plantilla Word.
- Presentar el escrito en el sistema sobre el `IdSAC` de la fila.
- Adjuntar el archivo de la columna `Archivo`.
- Registrar el resultado en el Excel.

## Entradas (por defecto en `main.py`)
- Excel: `tables/SONZINI CAUSAS PARA  PEDIDO DE ARCHIVO.xlsx`
- Plantilla: `certificates/pedido archivo de causa.docx`
- Carpeta de adjuntos: `MARCOS TITLES 2024 (parte 2)` (ruta rígida hoy en `attachment_path`)
- Usuario: `user_key = "SONZINI"`

## Columnas mínimas del Excel
- `IdSAC` (obligatoria)
- `Archivo` (obligatoria)
- `Observación` (si falta, el bot la crea)
- Variables adicionales que coincidan con `{{...}}` de la plantilla.

## Flujo (alto nivel)
1. Verifica `.docx` (verify_file).
2. Carga Excel y garantiza `Observación`.
3. Por fila: valida `IdSAC` y `Archivo`, reemplaza variables en `.docx`, y ejecuta steps Selenium:
   - `user_login` → `open_new_tab` → `navigate_and_select` → `select_document_type` → `input_case_number` → `upload_attachments` → `pre_submit` → `submit_case`.
4. Actualiza `Observación` por fila y guarda el Excel.

## Diagrama de flujo
```mermaid
graph TD
   A[Inicio]
   B[Verificar docx]
   C[Cargar Excel]
   D[Procesar fila]
   E[Preparar texto del escrito]
   F[Login]
   G[Abrir nueva pestana]
   H[Navegar y seleccionar]
   I[Seleccionar tipo de documento]
   J[Ingresar IdSAC]
   K[Subir adjuntos]
   L[Pre submit]
   M[Submit]
   N[Actualizar Excel]
   O[Siguiente fila]
   P[Fin]

   A --> B --> C --> D --> E --> F --> G --> H --> I --> J --> K --> L --> M --> N --> O
   O --> D
   D --> P
```

## Ejecución
- Revisar rutas en `__main__` de `main.py`.
- Ejecutar: `python main.py`.

## Dependencias
- `selenium`, `pandas`, `openpyxl`, `python-docx` + WebDriver (ChromeDriver recomendado).

## Recomendaciones
- Parametrizar carpeta de adjuntos y credenciales (variables de entorno / `.env`).
- Añadir esperas explícitas, reintentos y logging estructurado.
