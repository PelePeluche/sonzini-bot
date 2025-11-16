# presenta_escrito_bot

Automatiza la presentación de un escrito en expedientes existentes (IdSAC) usando Selenium, una plantilla `.docx` parametrizable y archivos adjuntos.

## Objetivo
- Tomar filas de un Excel de entrada.
- Rellenar variables dentro de una plantilla Word (`{{variable}}`).
- Presentar el escrito en el sistema sobre el expediente indicado por `IdSAC`.
- Adjuntar el archivo indicado en la columna `Archivo`.
- Registrar el resultado por fila en el Excel.

## Entradas
- Excel por defecto: `tables/SONZINI CAUSAS PARA  PEDIDO DE ARCHIVO.xlsx` (configurado en `main.py`).
- Plantilla Word: `certificates/pedido archivo de causa.docx`.
- Carpeta de adjuntos (rígida hoy): `MARCOS TITLES 2024 (parte 2)` (ver `attachment_path` en `main.py`).
- Configuración de usuario: `config.py → users[<KEY>]`.

## Columnas mínimas del Excel
- `IdSAC` (obligatoria)
- `Archivo` (obligatoria)
- `Observación` (si no existe, el bot la crea)
- Variables opcionales: cualquier encabezado que coincida con `{{variable}}` de la plantilla.

## Flujo (alto nivel)
1. Verifica la existencia del `.docx` (`steps/verify_file.py`).
2. Carga el Excel (pandas) y garantiza la columna `Observación`.
3. Itera por fila:
   - Salta si `Observación == "Título rectificado"`.
   - Toma `IdSAC` y `Archivo`.
   - Detecta variables `{{...}}` en el `.docx` y reemplaza con valores de la fila.
   - Ejecuta steps Selenium:
     - `user_login` → `open_new_tab` → `navigate_and_select` → `select_document_type` (usa el texto del escrito) → `input_case_number(IdSAC)` → `upload_attachments(Archivo)` → `pre_submit` → `submit_case`.
   - Escribe en `Observación` el resultado ("Título rectificado" o "Error: ...").
   - Guarda el Excel tras cada iteración.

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

   A --> B
   B --> C
   C --> D
   D --> E
   E --> F
   F --> G
   G --> H
   H --> I
   I --> J
   J --> K
   K --> L
   L --> M
   M --> N
   N --> O
   O --> D
   D --> P
```

## Ejecución
- Ajustar `user_key` en `main.py` (por ejemplo `"FONSECA"` o `"SONZINI"`).
- Verificar rutas de `excel_path` y `docx_path` en el bloque `__main__`.
- Ejecutar: `python main.py`.

## Dependencias
- `selenium`, `pandas`, `openpyxl`, `python-docx` (y WebDriver instalable como ChromeDriver).

## Archivos/steps relevantes
- `main.py`: orquestación general del flujo.
- `steps/*.py`: implementación de cada step (login, navegación, selección de tipo, adjuntos, submit, etc.).
- `config.py`: credenciales/constantes.

## Recomendaciones
- Mover credenciales de `config.py` a variables de entorno (ej. `.env` + `python-dotenv`).
- Parametrizar la carpeta de adjuntos en `config.py` o `.env`.
- Agregar esperas explícitas, reintentos y logs con niveles (`INFO/ERROR`).
