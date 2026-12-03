# Plan de Pruebas de Software — Control de Licitaciones

Formato basado en el Anexo 01 (Plan de Pruebas) y en el esquema de especificación de la prueba del material de clase.

## Hoja resumen de modificaciones
| Versión | Fecha | Punto | Cambios | Preparado por | Aprobado por |
|---|---|---|---|---|---|
| 1.0 | 2026-12-02 | Todos | Versión inicial | Gabriela Ramírez (20250993) | Docente de la asignatura |

## 1. Introducción
| Proyecto | Tipo de proyecto |
|---|---|
| Control de Licitaciones (app web Flask + SQLite) | Proyecto de desarrollo de software académico (ITLA) |

**Equipo:** Jefe de equipo, arquitecta del producto e ingeniera de pruebas: Gabriela Ramírez (actividad individual).

### 1.1 Objetivos del plan de pruebas
- Verificar que el sistema implementa correctamente cada función (verificación: ¿construimos el producto correctamente?).
- Validar que cumple las expectativas del usuario administrativo que gestiona procesos de compras gubernamentales (validación: ¿construimos el producto correcto?).
- Descubrir errores mediante casos de camino feliz, negativos y de valores límite, y dejar evidencia (reporte HTML y capturas automáticas).

## 2. Alcance de las pruebas
### Lista de requisitos de prueba
| Num_Req | Nom_Corto | Descripción | Estado | Prioridad | Nivel de riesgo | Tipo |
|---|---|---|---|---|---|---|
| 1 | REQ_LOGIN | Solo el usuario autorizado accede; las rutas están protegidas | Aprobado | Alto | Crítico | Funcional |
| 2 | REQ_REGISTRAR | Registrar licitación con código único, institución (≤50), RNC (9 u 11 dígitos), NCF (B01 + 8 dígitos), monto (0.01 a 999999999.99) y fecha límite ≥ hoy | Aprobado | Alto | Crítico | Funcional |
| 3 | REQ_ITBIS | ITBIS 18 % y total calculados automáticamente (redondeo half-up a 2 decimales) | Aprobado | Alto | Crítico | Funcional |
| 4 | REQ_BUSCAR | Listar y buscar por código, institución o RNC; la búsqueda no debe ser vulnerable a inyección | Aprobado | Medio | Significativo | Funcional |
| 5 | REQ_ESTADOS | Flujo ordenado En evaluación → Adjudicada → Facturada → Pagada; Anulada desde cualquier estado salvo Pagada | Aprobado | Alto | Crítico | Funcional |
| 6 | REQ_EDITAR | Editar los datos respetando las mismas validaciones del registro | Aprobado | Medio | Significativo | Funcional |
| 7 | REQ_ELIMINAR | Eliminar licitaciones sin afectar a las demás; cierre de sesión seguro | Aprobado | Medio | Ordinario | Funcional |

### 2.1 Cuadro resumen de las pruebas
| | |
|---|---|
| Módulos a probar | Autenticación, Registro de licitaciones, Búsqueda, Edición y estados, Eliminación/Sesión |
| Objetivos | Una historia de usuario por módulo, con camino feliz, prueba negativa y prueba de límites |
| Orden de ejecución | HU-01 → HU-02 → HU-03 → HU-04 → HU-05 |
| Responsable | Gabriela Ramírez |

### 2.2 Casos de prueba incluidos
| Módulo | Casos |
|---|---|
| HU-01 Inicio de sesión | 5 |
| HU-02 Registrar licitación (RNC, NCF, ITBIS, monto, fecha, institución) | 29 |
| HU-03 Listar y buscar | 4 |
| HU-04 Editar y flujo de estados | 7 |
| HU-05 Eliminar y cerrar sesión | 3 |
| **Total (todos funcionales, caja negra)** | **48** |

El detalle por caso (CP001…CP048) con su resultado real está en [`CASOS_DE_PRUEBA.md`](CASOS_DE_PRUEBA.md), generado automáticamente.

## 3. Entorno y configuración de las pruebas
- **Servidor:** la propia aplicación Flask, levantada por cada prueba en un puerto libre de `127.0.0.1` (aislamiento total entre casos).
- **Cliente de prueba:** Google Chrome (headless por defecto), Selenium 4, Python 3.10+, pytest y pytest-html.
- **Base de datos:** SQLite temporal creada y destruida por cada caso (siempre arranca vacía).

### 3.1 Criterios de inicio
- Aceptación del plan de pruebas y de los casos (este documento y las historias en Jira).
- Aplicación construida y arrancando sin errores (prueba de humo: HU-01 camino feliz).
- Entorno disponible (Chrome y dependencias instaladas con `pip install -r requirements.txt`).

### 3.2 Bases de datos de pruebas
SQLite temporal por caso (archivo `.db` en el directorio temporal del sistema). Los datos de entrada están fuera del código, en `tests/data/*.csv` (RNC, NCF e ITBIS).

### 3.3 Criterios de aprobación / rechazo
- **Aprobación:** el 100 % de los casos pasa sin incidencias (alta criticidad: cálculo de impuestos, validación fiscal y control de acceso).
- **Error grave:** cálculo de ITBIS incorrecto, dato mal guardado, acceso sin sesión, caída de la aplicación.
- **Error medio:** mensaje de validación incorrecto o ausente, filtro de búsqueda que devuelve resultados erróneos.
- **Error leve:** problemas de presentación o de texto que no afectan la función.
- **Suspensión:** si falla la prueba de humo (login) se suspende la ejecución hasta corregirla.

## 4. Estrategia de pruebas
Siguiendo el modelo en espiral del material, esta suite corresponde al nivel de **prueba de validación**: pruebas de **caja negra** de extremo a extremo, sobre la interfaz, contra los criterios de aceptación de las historias de usuario.

| Técnica | Dónde se aplica |
|---|---|
| Partición de equivalencia | Formato de NCF y RNC (clases válidas e inválidas) |
| Análisis de valores límite (debajo, en y encima) | RNC 8/9/10/11/12 dígitos; monto 0 / 0.01 / máximo / máximo+1; institución 50 vs 51; fecha límite ayer / hoy / mañana |
| Pruebas negativas | Campos vacíos, duplicados, saltos de estado, acceso sin sesión, entradas con SQL |
| Prueba de humo | Login (HU-01) |
| Prueba de regresión | La suite completa se reejecuta automáticamente en cada `push` (GitHub Actions) |

**Pruebas no cubiertas (fuera de alcance):** pruebas de unidad de caja blanca (camino básico, complejidad ciclomática), rendimiento, resistencia y seguridad avanzada. Se mencionan como trabajo futuro; la lógica de cálculo (ITBIS) y de transiciones está verificada de forma indirecta mediante la interfaz.

### 4.1 Escenarios de las pruebas
- **GUI / entrada de datos:** casos válidos e inválidos y valores límite en los formularios.
- **Operación / funcional:** flujo completo login → registrar → buscar → editar → cambiar estados → eliminar → cerrar sesión.

### 4.2 Orden de ejecución
1. Configuración del entorno (`pip install -r requirements.txt`).
2. Prueba de humo (HU-01).
3. HU-02 a HU-05 en orden.
4. Generación del reporte HTML, capturas y matriz de casos (`python tools/generar_casos.py`).

### 4.3 Equipo de pruebas y responsabilidades
| Nombre | Responsabilidad |
|---|---|
| Gabriela Ramírez | Jefe de proyecto, arquitecta, analista funcional y testeadora: genera el plan, ejecuta las pruebas y evalúa los criterios de cierre |

## 5. Trazabilidad
| Historia (Jira) | Requisitos | Archivo de pruebas |
|---|---|---|
| HU-01 (KAN-1) | REQ_LOGIN | `test_hu01_login.py` |
| HU-02 (KAN-2) | REQ_REGISTRAR, REQ_ITBIS | `test_hu02_registrar.py` |
| HU-03 (KAN-3) | REQ_BUSCAR | `test_hu03_buscar.py` |
| HU-04 (KAN-4) | REQ_EDITAR, REQ_ESTADOS | `test_hu04_editar.py` |
| HU-05 (KAN-5) | REQ_ELIMINAR, REQ_LOGIN | `test_hu05_eliminar.py` |

## 6. Riesgos y planes de respuesta
| Riesgo | Plan de respuesta |
|---|---|
| Versión de Chrome distinta a la del driver | Selenium Manager descarga el driver correcto automáticamente |
| Pruebas inestables por tiempos de carga | Esperas explícitas tras cada acción (`click_y_esperar`) y aislamiento por caso |
| Fecha del sistema cambia el resultado (fecha límite) | Las fechas se calculan siempre relativas a hoy |
| Cambios que rompan funciones previas | Regresión automática en cada push |

## 7. Cierre del ciclo de pruebas
Al terminar se generan el reporte HTML (`reports/reporte.html`), las capturas por escenario, la matriz de casos con resultados reales y las estadísticas de aprobación. Lecciones aprendidas: separar los datos de prueba del código y usar Page Object Model reduce el mantenimiento cuando cambia la interfaz.
