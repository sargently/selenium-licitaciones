# Casos de prueba ejecutados (generado automáticamente)

Fecha de ejecución: 2026-12-02 · Ingeniero de prueba: Gabriela Ramírez · Herramienta: Selenium WebDriver + pytest

**Resumen:** 48 de 48 casos pasaron (100%).

| Cód. | Historia | Prioridad | Tipo de prueba | Caso (script) | Resultado real | Tiempo (s) |
|---|---|---|---|---|---|---|
| CP001 | HU-01 Inicio de sesión | Alta | Camino feliz | `test_hu01_login_camino_feliz` | Pasó | 1.8 |
| CP002 | HU-01 Inicio de sesión | Alta | Límites | `test_hu01_login_limites[500_caracteres]` | Pasó | 2.4 |
| CP003 | HU-01 Inicio de sesión | Alta | Límites | `test_hu01_login_limites[ambos_vacios]` | Pasó | 1.7 |
| CP004 | HU-01 Inicio de sesión | Alta | Límites | `test_hu01_login_limites[clave_vacia]` | Pasó | 1.2 |
| CP005 | HU-01 Inicio de sesión | Alta | Negativa | `test_hu01_login_negativo_clave_incorrecta` | Pasó | 1.2 |
| CP006 | HU-02 Registrar licitación | Alta | Camino feliz | `test_hu02_registrar_camino_feliz` | Pasó | 1.7 |
| CP007 | HU-02 Registrar licitación | Alta | Camino feliz | `test_hu02_registrar_itbis_calculado[minimo_-_itbis_redondea_a]` | Pasó | 2.3 |
| CP008 | HU-02 Registrar licitación | Alta | Camino feliz | `test_hu02_registrar_itbis_calculado[monto_maximo]` | Pasó | 2.3 |
| CP009 | HU-02 Registrar licitación | Alta | Camino feliz | `test_hu02_registrar_itbis_calculado[monto_redondo]` | Pasó | 2.2 |
| CP010 | HU-02 Registrar licitación | Alta | Camino feliz | `test_hu02_registrar_itbis_calculado[redondeo_half-up_(1.809_-]` | Pasó | 1.9 |
| CP011 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_fecha_limite[ayer_rechazada]` | Pasó | 2.3 |
| CP012 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_fecha_limite[hoy_ok]` | Pasó | 1.8 |
| CP013 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_fecha_limite[manana_ok]` | Pasó | 2.4 |
| CP014 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_institucion_50_y_51` | Pasó | 3.4 |
| CP015 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_monto[cero]` | Pasó | 2.4 |
| CP016 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_monto[excede_maximo]` | Pasó | 2.4 |
| CP017 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_monto[maximo]` | Pasó | 1.7 |
| CP018 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_monto[minimo_0.01]` | Pasó | 1.8 |
| CP019 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_monto[negativo]` | Pasó | 2.3 |
| CP020 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_monto[texto]` | Pasó | 2.3 |
| CP021 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_rnc[10_digitos_(entre_limites)]` | Pasó | 2.4 |
| CP022 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_rnc[11_digitos_(limite_superior)]` | Pasó | 2.4 |
| CP023 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_rnc[12_digitos_(limite_superior_+_]` | Pasó | 1.7 |
| CP024 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_rnc[8_digitos_(limite_inferior_-_1]` | Pasó | 2.2 |
| CP025 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_rnc[9_digitos_(limite_inferior)]` | Pasó | 1.8 |
| CP026 | HU-02 Registrar licitación | Alta | Límites | `test_hu02_registrar_limites_rnc[contiene_una_letra]` | Pasó | 2.3 |
| CP027 | HU-02 Registrar licitación | Alta | Negativa / Equivalencia | `test_hu02_registrar_ncf_formato[9_digitos]` | Pasó | 2.3 |
| CP028 | HU-02 Registrar licitación | Alta | Negativa / Equivalencia | `test_hu02_registrar_ncf_formato[formato_correcto]` | Pasó | 2.2 |
| CP029 | HU-02 Registrar licitación | Alta | Negativa / Equivalencia | `test_hu02_registrar_ncf_formato[letras_en_lugar_de_digitos]` | Pasó | 2.3 |
| CP030 | HU-02 Registrar licitación | Alta | Negativa / Equivalencia | `test_hu02_registrar_ncf_formato[minuscula_se_normaliza_a_mayus]` | Pasó | 2.3 |
| CP031 | HU-02 Registrar licitación | Alta | Negativa / Equivalencia | `test_hu02_registrar_ncf_formato[solo_7_digitos]` | Pasó | 2.4 |
| CP032 | HU-02 Registrar licitación | Alta | Negativa / Equivalencia | `test_hu02_registrar_ncf_formato[tipo_de_comprobante_distinto_d]` | Pasó | 1.9 |
| CP033 | HU-02 Registrar licitación | Alta | Negativa | `test_hu02_registrar_negativo_campos_vacios` | Pasó | 1.4 |
| CP034 | HU-02 Registrar licitación | Alta | Negativa | `test_hu02_registrar_negativo_codigo_duplicado` | Pasó | 3.4 |
| CP035 | HU-03 Listar y buscar | Media | Camino feliz | `test_hu03_buscar_camino_feliz` | Pasó | 3.9 |
| CP036 | HU-03 Listar y buscar | Media | Límites | `test_hu03_buscar_limites_vacio_y_caracteres_especiales` | Pasó | 7.9 |
| CP037 | HU-03 Listar y buscar | Media | Negativa | `test_hu03_buscar_negativo_sin_resultados` | Pasó | 6.9 |
| CP038 | HU-03 Listar y buscar | Media | Camino feliz | `test_hu03_buscar_por_rnc` | Pasó | 3.5 |
| CP039 | HU-04 Editar y flujo de estados | Alta | Camino feliz | `test_hu04_editar_camino_feliz_avanza_estado` | Pasó | 2.6 |
| CP040 | HU-04 Editar y flujo de estados | Alta | Camino feliz | `test_hu04_editar_flujo_completo_hasta_pagada` | Pasó | 3.4 |
| CP041 | HU-04 Editar y flujo de estados | Alta | Límites | `test_hu04_editar_limites_anular_desde_cualquier_estado_salvo_pagada` | Pasó | 3.0 |
| CP042 | HU-04 Editar y flujo de estados | Alta | Límites | `test_hu04_editar_limites_monto_maximo_y_excedido` | Pasó | 3.5 |
| CP043 | HU-04 Editar y flujo de estados | Alta | Negativa | `test_hu04_editar_negativo_institucion_vacia` | Pasó | 2.0 |
| CP044 | HU-04 Editar y flujo de estados | Alta | Negativa | `test_hu04_editar_negativo_salto_de_estado[salta_a_facturada]` | Pasó | 2.5 |
| CP045 | HU-04 Editar y flujo de estados | Alta | Negativa | `test_hu04_editar_negativo_salto_de_estado[salta_a_pagada]` | Pasó | 3.2 |
| CP046 | HU-05 Eliminar y cerrar sesión | Media | Camino feliz | `test_hu05_eliminar_camino_feliz` | Pasó | 5.4 |
| CP047 | HU-05 Eliminar y cerrar sesión | Media | Límites | `test_hu05_eliminar_limites_ultimo_registro_y_cierre_de_sesion` | Pasó | 8.0 |
| CP048 | HU-05 Eliminar y cerrar sesión | Media | Negativa | `test_hu05_eliminar_negativo_sin_sesion_no_accede` | Pasó | 0.9 |

Cada caso tiene su captura automática en `reports/screenshots/` (prefijo PASS_ / FAIL_) y está incrustada en `reports/reporte.html`.