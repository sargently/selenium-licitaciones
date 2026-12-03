# Control de Licitaciones — Pruebas Automatizadas con Selenium (Python)

Tarea 4 · Actividad individual · Gabriela Ramírez (matrícula 20250993) · ITLA

Aplicación propia (Flask + SQLite) para llevar el control de **licitaciones de compras gubernamentales** con reglas de República Dominicana, automatizada con **Selenium WebDriver (Python + pytest)**. No se usa Selenium IDE.

## Reglas de negocio que se prueban
- **RNC** de 9 u 11 dígitos · **NCF** con formato `B01` + 8 dígitos
- **ITBIS 18 %** y total calculados automáticamente (redondeo half-up)
- Monto entre 0.01 y 999,999,999.99 · fecha límite no anterior a hoy · código único
- **Flujo de estados ordenado:** En evaluación → Adjudicada → Facturada → Pagada (Anulada desde cualquier estado salvo Pagada)
- Login y protección de rutas

## Estructura
```
app/                   App Flask (login + CRUD + validaciones)
tests/pages/           Page Object Model (login, listado, formulario)
tests/data/*.csv       Datos de prueba externos (RNC, NCF, ITBIS)
tests/test_hu0*.py     Pruebas por historia: camino feliz, negativa y límites
reports/reporte.html   Reporte HTML autocontenido con capturas incrustadas
reports/screenshots/   Capturas automáticas de cada escenario (PASS_/FAIL_)
docs/PLAN_DE_PRUEBAS.md      Plan de pruebas (formato Anexo 01 del curso)
docs/CASOS_DE_PRUEBA.md      Matriz CP001… con resultado real (generada)
docs/historias_usuario*.     Historias con criterios de aceptación y rechazo
.github/workflows/tests.yml  CI: corre las pruebas en cada push y publica el reporte
```

## Cómo ejecutar
```bash
python -m venv venv && venv\Scripts\activate      # Windows  (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
pytest                                  # headless; genera reports/reporte.html y las capturas
python tools/generar_casos.py           # actualiza docs/CASOS_DE_PRUEBA.md con los resultados
set HEADED=1 && pytest                  # (Windows) navegador visible, ideal para grabar el video
```
Requiere Google Chrome; Selenium Manager descarga el chromedriver correcto automáticamente. No hace falta levantar la app: cada prueba arranca su propio servidor con base de datos limpia. Credenciales de la app: `admin` / `Admin123*`.

## Cobertura: 48 casos
| Historia | Camino feliz | Negativa | Límites |
|---|---|---|---|
| HU-01 Login | ✅ | clave incorrecta | vacíos, 500 caracteres |
| HU-02 Registrar | ✅ + ITBIS (4 casos) | vacíos, código duplicado, NCF inválido (6 clases) | RNC 8/9/10/11/12 dígitos, monto, fecha límite (ayer/hoy/mañana), institución 50 vs 51 |
| HU-03 Buscar | ✅ por texto y por RNC | sin resultados | vacío, caracteres especiales / SQL |
| HU-04 Editar | ✅ + flujo completo de estados | saltos de estado, institución vacía | monto máximo, anular |
| HU-05 Eliminar | ✅ | acceso sin sesión | último registro y cierre de sesión |

## Historias de usuario
Gestionadas en Jira (tablero Control de Facturas, clave KAN); copia en `docs/historias_usuario_jira.csv` (importable) y `docs/historias_usuario.md`.
