# Historias de usuario - Control de Licitaciones

## HU-01 - Como usuario administrador quiero iniciar sesión para acceder al sistema de licitaciones
**Aceptación**
- Con usuario admin y clave correcta el sistema redirige a /licitaciones y muestra el listado.
- Se muestra el encabezado Licitaciones y el botón Salir.

**Rechazo**
- Con clave o usuario incorrectos permanece en /login y muestra: Usuario o contraseña incorrectos.
- Con campos vacíos o de 500 caracteres no se concede acceso.
- Sin sesión, /licitaciones redirige a /login.

**Pruebas:** `tests/test_hu01_login.py`

## HU-02 - Como usuario quiero registrar una licitación con RNC, NCF y monto para llevar el control fiscal del proceso
**Aceptación**
- Con código único, institución (máx. 50), RNC de 9 u 11 dígitos, NCF B01 más 8 dígitos, monto entre 0.01 y 999999999.99 y fecha límite desde hoy, se registra con el mensaje: Licitación registrada correctamente.
- El ITBIS (18 %) y el total se calculan automáticamente con redondeo half-up a 2 decimales.
- La licitación nace en estado En evaluación.

**Rechazo**
- Campos vacíos muestran errores de obligatoriedad y no se guarda.
- Código duplicado muestra: Ya existe una licitación con ese código.
- RNC con 8, 10 o 12 dígitos, o con letras, es rechazado.
- NCF con formato distinto de B01 más 8 dígitos es rechazado.
- Monto 0, negativo, mayor al máximo o no numérico es rechazado.
- Fecha límite anterior a hoy es rechazada.
- Institución de 51 caracteres es rechazada.

**Pruebas:** `tests/test_hu02_registrar.py`

## HU-03 - Como usuario quiero listar y buscar licitaciones por código, institución o RNC para encontrarlas rápido
**Aceptación**
- Buscar por código, institución o RNC muestra solo las coincidencias.
- Una búsqueda vacía lista todas las licitaciones.

**Rechazo**
- Una búsqueda sin coincidencias muestra: No hay licitaciones para mostrar.
- Texto con caracteres especiales o SQL no rompe el sistema ni borra datos.

**Pruebas:** `tests/test_hu03_buscar.py`

## HU-04 - Como usuario quiero editar una licitación y avanzar su estado respetando el flujo para mantener el proceso ordenado
**Aceptación**
- Al modificar datos y avanzar al siguiente estado, la lista refleja los cambios con el mensaje: Licitación actualizada correctamente.
- El flujo En evaluación, Adjudicada, Facturada y Pagada se completa paso a paso.
- Un monto de 999999999.99 (límite máximo) es aceptado al editar.
- Se puede anular desde cualquier estado salvo Pagada.

**Rechazo**
- Saltar etapas (por ejemplo En evaluación a Pagada) muestra: Transición de estado no permitida.
- Una licitación Anulada no puede reactivarse.
- Institución vacía es rechazada.
- Monto 1000000000 es rechazado con: El monto excede el máximo permitido.

**Pruebas:** `tests/test_hu04_editar.py`

## HU-05 - Como usuario quiero eliminar licitaciones y cerrar sesión de forma segura
**Aceptación**
- Al eliminar una licitación desaparece de la lista con el mensaje: Licitación eliminada correctamente.
- Eliminar el último registro deja la tabla vacía con: No hay licitaciones para mostrar.
- Salir cierra la sesión y vuelve a /login.

**Rechazo**
- Sin iniciar sesión no se puede acceder a /licitaciones ni a /licitaciones/nueva.
- Eliminar una licitación no afecta a las demás.

**Pruebas:** `tests/test_hu05_eliminar.py`
