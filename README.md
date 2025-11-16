# sonzini-bot

Este repositorio automatiza tareas en el sistema (vía Selenium) usando datos de Excel y plantillas Word. Consta de cuatro componentes principales:

- `presenta_escrito_bot`: Presenta un escrito en un expediente existente (IdSAC), parametrizando una plantilla `.docx` y adjuntando archivos.
- `first_bot`: Variante/versión inicial de `presenta_escrito_bot` (misma lógica general).
- `crea_demanda_bot`: Inicia una nueva presentación/demanda desde cero y registra el número de presentación.
- `convert_title_to_excel`: Conjuntos de scripts para convertir/normalizar fuentes (títulos/planillas) a Excel que consumen los bots.

## Requisitos
- Python 3.x
- Dependencias típicas: `selenium`, `pandas`, `openpyxl`, `python-docx`.
- WebDriver compatible (por ejemplo, ChromeDriver) accesible desde `PATH` o configurado en `steps/driver_setup.py`.

## Estructura de datos
- `tables/`: planillas de entrada/salida (Excel).
- `certificates/`: plantillas `.docx` para los escritos.
- `titles/`, `planillas/`, `entregados/`, `TITLES ARCHIVED/`: fuentes y archivos adjuntos (PDF/Excel).

## Seguridad y configuración
- `config.py` en cada módulo contiene credenciales y parámetros. Recomendado migrar secretos a variables de entorno (por ejemplo usando `python-dotenv`) y parametrizar rutas (carpetas de adjuntos/planillas) para evitar valores hardcodeados.

## Documentación por módulo
- Ver los README dentro de:
  - `presenta_escrito_bot/`
  - `first_bot/`
  - `crea_demanda_bot/`
  - `convert_title_to_excel/`
